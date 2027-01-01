"""Fallback for words.py when HuggingFace rate-limits the faster-whisper downloads (429, seen 31 Dec and 1 Jan 2027).
Same models (whisper large-v3-turbo and large-v3) through the openai-whisper package; weights from
openaipublic.azureedge.net into ~/.cache/whisper. usage: python3 words_oa.py a.mp4 b.mp4 ..."""
import sys, subprocess, numpy as np, whisper
for mn in ('large-v3-turbo', 'large-v3'):
    m = whisper.load_model(mn, device='cpu')
    for f in sys.argv[1:]:
        a = np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-']), np.int16).astype(np.float32)/32768
        r = m.transcribe(a, language='ar', word_timestamps=True, condition_on_previous_text=False, fp16=False)
        print(mn, f, ' '.join(f"{w['word'].strip()}[{w['start']:.2f}-{w['end']:.2f} {w['probability']:.2f}]" for s in r['segments'] for w in s['words']))
    del m
