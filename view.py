import json, sys, numpy as np, matplotlib.pyplot as plt
base = sys.argv[1].removesuffix(".bin")
m = json.load(open(base + ".json"))
v = np.fromfile(base + ".bin", "<i2") * m["scale"] + m["offset"]
t = m["t0"] + np.arange(v.size) * m["dt"]
fig, (a, b) = plt.subplots(2, 1, layout="constrained")
a.plot(t, v, lw=0.6); a.set(xlabel="s", ylabel="V")
b.specgram(v - v.mean(), NFFT=2048, noverlap=1024, Fs=1 / m["dt"], xextent=(t[0], t[-1]))
b.set(xlabel="s", ylabel="Hz")
plt.show()
