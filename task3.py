"""Task 3: total pollutant load from hourly river-monitoring data."""
from trapezoid import trapezoid_ordinates
import matplotlib.pyplot as plt
import matplotlib

matplotlib.use("Agg")                # save to file; works without a display


# Table 1: concentration (mg/L) at t = 0, 1, ..., 24 h
C = [12, 14, 15, 17, 20, 23, 27, 30, 32, 31, 29, 26, 24,
     22, 21, 23, 25, 28, 30, 29, 26, 22, 18, 15, 14]
t = list(range(len(C)))
h = 1.0                              # one reading per hour

load, bracket = trapezoid_ordinates(C, h)
strips = [(C[i] + C[i + 1]) / 2 *
          h for i in range(len(C) - 1)]   # area per hour

print("\n\nTASK 3 - Pollutant load")
print(f"  Ordinates : {len(C)}   Strips : {len(strips)}   h = {h:g} h")
print(f"  Bracket   : {bracket}")
print(f"  Total     : {load:.1f} mg*h/L")
print(f"  Mean conc.: {load / 24:.2f} mg/L over 24 h\n")

print("  Top 5 contributing hours")
print(f"  {'Interval':>10} | {'Area (mg*h/L)':>13} | {'Share':>6}")
print("  " + "-" * 36)
for i in sorted(range(len(strips)), key=strips.__getitem__, reverse=True)[:5]:
    print(
        f"  {i:>4} - {i + 1:<3} | {strips[i]:>13.1f} | {100 * strips[i] / load:>5.1f}%")

peak = sum(strips[5:11])             # t = 5..11 (morning peak)
eve = sum(strips[16:20])             # t = 16..20 (evening peak)
print(f"\n  t = 5-11 h  : {peak:.1f}  ({100 * peak / load:.1f}% of total)")
print(f"  t = 16-20 h : {eve:.1f}  ({100 * eve / load:.1f}% of total)")

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(t, C, "o-", color="tab:blue", label="Concentration")
ax.fill_between(t, C, alpha=0.2, color="tab:blue",
                label=f"Load = {load:.0f} mg·h/L")
ax.set(xlabel="Time (h)", ylabel="Concentration (mg/L)", xlim=(0, 24), ylim=0,
       title="Pollutant concentration at river monitoring station")
ax.set_xticks(range(0, 25, 2))
ax.grid(alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("pollutant_curve.png", dpi=150)
print("\n  Plot saved to pollutant_curve.png")
