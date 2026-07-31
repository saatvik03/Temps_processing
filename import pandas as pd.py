import pandas as pd
import matplotlib.pyplot as plt

# Read data
df = pd.read_csv("temps.csv")

# Remove first column (Set)
temps = df.iloc[:, 1:]

# Average temperature at each time point
avg = temps.mean(axis=0)

# Overall average temperature (all 50 readings)
overall_avg = temps.values.mean()

# Time axis
times = [12, 24, 36, 48, 60, 72, 84, 96, 108, 120]

plt.figure(figsize=(8, 5))

# Average heating curve
plt.plot(
    times,
    avg,
    marker='o',
    linewidth=2,
    label='Average Temperature'
)

# Overall average line
plt.axhline(
    y=overall_avg,
    color='red',
    linestyle='--',
    linewidth=2,
    label=f'Overall Average ({overall_avg:.2f}°C)'
)

plt.grid(True)
plt.xlabel("Stress Time (seconds)")
plt.ylabel("Average CPU Temperature (°C)")
plt.title("Average RP2040 Temperature During 2-Minute Stress Test")

plt.legend()

plt.tight_layout()
plt.show()