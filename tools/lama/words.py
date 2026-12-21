"""Word check on whisper large-v3-turbo and large-v3 (runbook 3). usage: python3 words.py a.mp4 b.mp4 ...
Audio is decoded with ffmpeg: faster-whisper's own decoder broke with the PyAV version of 21 Dec 2026 ('metadata_errors')."""
import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
for mn in ('large-v3-turbo', 'large-v3'):
    m = WhisperModel(mn, device='cpu', compute_type='int8')
    for f in sys.argv[1:]:
        a = np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-']), np.int16).astype(np.float32)/32768
        s, _ = m.transcribe(a, language='ar', word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
        print(mn, f, ' '.join(f"{w.word.strip()}[{w.start:.2f}-{w.end:.2f} {w.probability:.2f}]" for x in s for w in x.words))
    del m
