"""Eye/lip state per frame for picking Lama cut frames (added 28 Dec 2026, RUNBOOK 0f/3b).
Works on full-body takes too: give a crop around her head and the frame is upscaled before mediapipe.

usage: python3 cutcheck.py clip.mp4 t0 t1 [crop w:h:x:y]
prints t, frame, eye (mean lid gap / face height), lip (inner lip gap / face height; < 0.02 = closed).
BLINK = eye below 60% of the clip's median eye value (the absolute value depends on face size and angle).
Needs /tmp/face_landmarker.task (see check_speech.py)."""
import sys, subprocess, numpy as np, cv2, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
clip, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
crop = sys.argv[4] if len(sys.argv) > 4 else None
fps = 24.0
vf = (f'crop={crop},' if crop else '') + 'scale=720:-2:flags=lanczos'
out = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', clip]).decode().strip()
a, b = out.split('/'); fps = float(a) / float(b)
w = 720; probe = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(t0), '-i', clip, '-frames:v', '1', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
h = len(probe) // (w * 3)
raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', clip, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
n = len(raw) // (w * h * 3)
lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/face_landmarker.task'), num_faces=1))
rows = []
for i in range(n):
    fr = np.frombuffer(raw, np.uint8, w * h * 3, i * w * h * 3).reshape(h, w, 3)
    r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(fr)))
    t = t0 + i / fps
    if not r.face_landmarks: rows.append((t, None, None)); continue
    p = r.face_landmarks[0]; d = lambda u, v: np.hypot(p[u].x - p[v].x, (p[u].y - p[v].y) * h / w)
    fh = d(10, 152); eye = (d(159, 145) + d(386, 374)) / 2 / fh; lip = d(13, 14) / fh
    rows.append((t, eye, lip))
med = np.median([e for _, e, _ in rows if e is not None])
for t, eye, lip in rows:
    if eye is None: print(f'{t:6.3f} f{int(round(t*fps)):4d}  no face'); continue
    print(f'{t:6.3f} f{int(round(t*fps)):4d}  eye {eye:.3f}  lip {lip:.3f}' + ('  BLINK' if eye < 0.6 * med else '') + ('  closed' if lip < 0.02 else ''))
