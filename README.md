<img width="640" height="480" alt="python_plot" src="https://github.com/user-attachments/assets/811af315-07a5-4bd0-a82e-a34a8b77e128" />
<img width="959" height="502" alt="ltspice_plot" src="https://github.com/user-attachments/assets/dd518044-8491-4702-a584-c572b722d2ae" />
# RC Low-Pass Filter: Simulation and Analysis

Frequency response of a first-order RC low-pass filter, simulated in LTspice and compared with theory plotted in Python.

## Circuit
- R = 1 kΩ, C = 100 nF
- Theoretical cutoff: fc = 1 / (2πRC) ≈ 1592 Hz

## Results
### LTspice simulation
![LTspice plot](ltspice_plot.png)

### Python (theory)
![Python plot](python_plot.png)

## How to run
```
pip install numpy matplotlib
python rc_filter.py
```
Open `rc_filter.asc` in LTspice and click Run.

## What I learned
- The gain is about -3 dB and the phase about -45° at the cutoff frequency.
- Above cutoff, the gain falls at about 20 dB per decade.
