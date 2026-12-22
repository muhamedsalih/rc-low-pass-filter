import numpy as np
import matplotlib.pyplot as plt

R, C = 1e3, 100e-9
fc = 1 / (2 * np.pi * R * C)

f = np.logspace(1, 5, 500)
gain = 20 * np.log10(1 / np.sqrt(1 + (f / fc) ** 2))

plt.semilogx(f, gain)
plt.axvline(fc, linestyle="--", label=f"Cutoff = {fc:.0f} Hz")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Gain (dB)")
plt.title("RC Low-Pass Filter Response")
plt.grid(True, which="both")
plt.legend()
plt.savefig("python_plot.png")
plt.show()