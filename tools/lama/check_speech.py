"""Check that a clip says exactly the scripted Arabic line, and that the lips move with the voice.

usage: python3 check_speech.py clip.mp4 "السطر المكتوب" [--audio voice.wav]

Prints the Whisper transcript, a word-by-word match against the script, speech start/end,
and a lip-sync score. Exit code 0 = PASS, 1 = FAIL. A clip that fails must be regenerated
(or re-voiced), never published.

PASS needs all of:
  - every scripted word heard (fuzzy >= 0.85 after normalising spelling), whole line >= 0.88;
  - lip sync: best correlation between mouth opening and voice loudness >= 0.30 at a lag
    within +-120 ms, mouth closed in most silent frames (< 40% open), face found in > 65% of frames.
  OR every ب/م word shows a full lip closure at zero offset (bilabial anchors; the corr is fooled by a
  parted-lip smile). Then LOOK at the clip yourself (frames at each word) — the numbers are a gate, not the judge.
Setup (once per session): pip install --break-system-packages faster-whisper mediapipe opencv-python-headless
and download https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
to /tmp/face_landmarker.task
"""
import sys, re, subprocess, numpy as np

NUMS = {'31': 'واحد وثلاثين', '٣١': 'واحد وثلاثين', '20': 'عشرين', '٢٠': 'عشرين', '10': 'عشره', '15': 'خمسطعش', '30': 'ثلاثين', '1': 'واحد', '2': 'اثنين', '3': 'ثلاث',
        '4': 'اربعه', '5': 'خمسه', '6': 'سته', '7': 'سبعه', '٧': 'سبعه', '8': 'ثمانيه', '9': 'تسعه', '24': 'اربعه وعشرين', '٢٤': 'اربعه وعشرين'}  # 31 Dec: large-v3 writes «7» for سبعة (7-m chair line)

def norm(t):
    t = ' '.join(NUMS.get(w, w) for w in re.sub(r'([0-9\u0660-\u0669]+)', r' \1 ', t).split())  # Whisper writes numbers as digits
    t = re.sub(r'[\u064B-\u0652\u0640]', '', t)            # diacritics, tatweel
    t = re.sub('[إأآا]', 'ا', t).replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي')
    t = re.sub(r'[^\u0621-\u064A0-9\u0660-\u0669 ]', ' ', t)
    # dialect spelling of a final long a / ha (برّا = بره, تبونه = تبونا) counts as the same
    return [re.sub('[اه]$', 'ه', w) for w in t.split()]

def transcribe(path):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'])
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    try:
        from faster_whisper import WhisperModel
        m = WhisperModel('medium', device='cpu', compute_type='int8')
        segs, _ = m.transcribe(audio, language='ar', word_timestamps=True, vad_filter=True)
        return [w for s in segs for w in (s.words or [])]
    except Exception as e:   # 1 Jan 2027: HuggingFace 429 -> same job with openai-whisper (weights from azureedge)
        print('faster-whisper unavailable (%s); using openai-whisper medium' % str(e)[:60])
        import whisper, types
        r = whisper.load_model('medium', device='cpu').transcribe(audio, language='ar', word_timestamps=True, fp16=False)
        return [types.SimpleNamespace(word=w['word'], start=w['start'], end=w['end'], probability=w['probability'])
                for s in r['segments'] for w in s['words']]

def word_match(script, heard):
    """Fuzzy, order-aware: every scripted word must appear (ratio >= 0.85) in the heard text,
    joined words count (ونصنّعه لك = ونصنعلك), and the whole line must match >= 0.88."""
    from difflib import SequenceMatcher as SM
    s, h = norm(script), norm(' '.join(w.word for w in heard))
    hj = ''.join(h); sj = ''.join(s)
    total = SM(None, sj, hj).ratio()
    weak = []
    for w in s:
        L = len(w); best = 0
        for n in (L - 1, L, L + 1):
            for i in range(0, max(1, len(hj) - n + 1)):
                best = max(best, SM(None, w, hj[i:i + n]).ratio())
        if best < 0.85: weak.append((w, round(best, 2)))
    return total >= 0.88 and not weak, weak, round(total, 2)

GAP = {}

def bilabial_anchors(words):
    """[(word, min gap at 0 offset, min gap at +0.417 s, closed?)] for words starting with ب/م."""
    g, fps = GAP.get('g'), GAP.get('fps')
    if g is None: return []
    t = np.arange(len(g)) / fps; med = np.nanmedian(g); out = []
    for w in words:
        s = re.sub(r'[^ء-ي]', '', w.word); core = re.sub('^(و|ال|لل)', '', s)
        if core[:1] not in ('ب', 'م'): continue
        mins = []
        for sh in (0.0, 0.417):
            win = (t >= w.start + sh - 0.15) & (t <= w.start + sh + 0.20)
            mins.append(float(np.nanmin(g[win])) if win.any() else 9.0)
        out.append((s, mins[0], mins[1], mins[0] < 0.3 * med))
    return out

def lipsync(video, audio=None):
    import cv2, mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    opts = vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/face_landmarker.task'),
                                        running_mode=vision.RunningMode.VIDEO, num_faces=1)
    lm = vision.FaceLandmarker.create_from_options(opts)
    cap = cv2.VideoCapture(video); fps = cap.get(cv2.CAP_PROP_FPS) or 24; vals = []; i = 0
    while True:
        ok, fr = cap.read()
        if not ok: break
        r = lm.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)), int(i * 1000 / fps)); i += 1
        if not r.face_landmarks: vals.append(np.nan); continue
        p = r.face_landmarks[0]; vals.append(abs(p[13].y - p[14].y) / (abs(p[10].y - p[152].y) + 1e-9))
    lm.close(); m = np.array(vals); GAP['g'] = m; GAP['fps'] = fps
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', audio or video, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'])
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; hop = 16000 / fps
    e = np.array([np.sqrt(np.mean(a[int(k*hop):int((k+1)*hop)]**2) + 1e-9) for k in range(len(m))])
    mm = np.nan_to_num(m, nan=np.nanmean(m)); z = lambda x: (x - x.mean()) / (x.std() + 1e-9)
    mz, ez = z(mm), z(e); best = (-1, 0)
    for L in range(-int(fps * .2), int(fps * .2) + 1):
        c = np.corrcoef(mz[L:], ez[:len(ez)-L])[0, 1] if L >= 0 else np.corrcoef(mz[:L], ez[-L:])[0, 1]
        best = max(best, (c, L))
    silent = e < (np.percentile(e, 20) * 3)
    open_thr = np.nanpercentile(m, 30) + 0.5 * (np.nanpercentile(m, 90) - np.nanpercentile(m, 30))
    open_in_silence = float(np.nanmean(m[silent] > open_thr)) if silent.any() else 0.0
    return best[0], best[1] * 1000 / fps, open_in_silence, int(np.isnan(m).sum()), len(m)

if __name__ == '__main__':
    clip, script = sys.argv[1], sys.argv[2]
    audio = sys.argv[sys.argv.index('--audio') + 1] if '--audio' in sys.argv else None
    words = transcribe(audio or clip)
    print('heard :', ' '.join(w.word.strip() for w in words))
    print('script:', script)
    ok_w, weak, total = word_match(script, words)
    if words: print(f'speech {words[0].start:.2f}s -> {words[-1].end:.2f}s')
    print('line match', total, ' weak words:', weak)
    corr, lag, open_sil, nofaces, total_frames = lipsync(clip, audio)
    ok_l = corr >= 0.30 and abs(lag) <= 120 and open_sil < 0.40 and nofaces < 0.35 * total_frames
    print(f'lipsync corr={corr:+.2f} lag={lag:+.0f}ms mouth-open-in-silence={open_sil:.0%} frames-without-face={nofaces}')
    # Bilabial anchors (added 15 Dec 2026): the corr above is fooled when Lama talks through a parted-lip smile
    # (it read in-sync clips as +417 ms off). Every word starting with ب or م (after و/ال/لل) forces a full lip
    # closure: it must show (gap < 0.3 x median gap) within -0.15..+0.20 s of Whisper's word start, at zero offset.
    anchors = bilabial_anchors(words)
    if anchors:
        print('anchors:', ' ; '.join(f"{w} gap@0={g0:.3f} gap@+0.42s={g4:.3f} {'closed' if c else 'OPEN'}" for w, g0, g4, c in anchors))
    ok_a = bool(anchors) and all(a[3] for a in anchors) and nofaces < 0.35 * total_frames
    if not ok_l and ok_a:
        print('lips ok by bilabial anchors (corr is unreliable on this clip) - still LOOK at the frames')
    ok_l = ok_l or ok_a
    ok = ok_w and ok_l
    print('PASS' if ok else 'FAIL', '(words ok)' if ok_w else '(WORDS WRONG)', '(lips ok)' if ok_l else '(LIPSYNC WRONG)')
    sys.exit(0 if ok else 1)
