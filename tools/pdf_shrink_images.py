import pikepdf, io, sys
from PIL import Image
src, dst, maxw, q = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
pdf = pikepdf.open(src)
seen = set(); n = 0; before = after = 0
for page in pdf.pages:
    for name, xo in page.images.items():
        if xo.objgen in seen: continue
        seen.add(xo.objgen)
        if xo.get('/Filter') != pikepdf.Name.DCTDecode or '/SMask' in xo: continue
        raw = xo.read_raw_bytes(); before += len(raw)
        im = Image.open(io.BytesIO(raw)); assert im.mode == 'RGB', im.mode
        if im.width > maxw:
            im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True, progressive=False, subsampling=0 if q >= 90 else 2)
        data = b.getvalue()
        if len(data) >= len(raw): after += len(raw); continue
        xo.write(data, filter=pikepdf.Name.DCTDecode)
        xo.Width = im.width; xo.Height = im.height
        after += len(data); n += 1
pdf.save(dst, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
print(dst, 'images changed', n, 'bytes', before, '->', after)
