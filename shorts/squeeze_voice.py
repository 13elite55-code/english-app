import sys, wave, numpy as np
src, dst, maxsil, tempo = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
with wave.open(src) as w: sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
win = int(sr * .02); n = len(x) // win
rms = np.array([np.sqrt((x[i*win:(i+1)*win]**2).mean()) for i in range(n)])
quiet = rms < 300
out = []; run = 0
for i in range(n):
    run = run + 1 if quiet[i] else 0
    if run * .02 <= maxsil: out.append(x[i*win:(i+1)*win])
y = np.concatenate(out).astype(np.int16)
with wave.open(dst, 'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes())
