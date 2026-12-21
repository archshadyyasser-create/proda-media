"""Packs the detector into one offline page. Needs: npm i @mediapipe/tasks-vision@0.10.21 and the model file.
python3 build.py <node_modules/@mediapipe/tasks-vision> <efficientdet_lite0.tflite> <out.html>"""
import base64, gzip, sys, pathlib
lib, model, out = map(pathlib.Path, sys.argv[1:4])
here = pathlib.Path(__file__).parent
parts = {'p-lib': lib/'vision_bundle.mjs', 'p-js': lib/'wasm/vision_wasm_internal.js',
         'p-wasm': lib/'wasm/vision_wasm_internal.wasm', 'p-model': model}
tags = ''.join(f'<script type="text/plain" id="{k}">{base64.b64encode(gzip.compress(p.read_bytes(), 9, mtime=0)).decode()}</script>\n' for k, p in parts.items())
html = (here/'index.html').read_text()
mark = '<script type="module">'
assert html.count(mark) == 1
out.write_text(html.replace(mark, tags + mark))
print(out, round(out.stat().st_size/1e6, 1), 'MB')
