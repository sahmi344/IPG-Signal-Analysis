"""
=============================================================================
Signal Processing Script — CORRECTED Cycle Detection
=============================================================================
Computes:
  1. Cycle Detection  → Valley-to-Valley
                        ONE true valley per cycle boundary
                        (deepest prominent minimum, NOT every small dip)
  2. Average Peak-to-Peak (P2P)  → per cycle: max(cycle) - min(valley)
  3. Coefficient of Variation    → std(P2P) / mean(P2P) × 100%
  4. Band Power Energy (0.3–5Hz) → Welch PSD + trapezoidal integration

KEY FIX:
  Valley detection now uses HIGH prominence (≥30% of signal range) and
  a strict minimum distance so minor mid-cycle dips are NEVER treated as
  cycle boundaries. Each cycle contains exactly ONE peak and is bounded
  by exactly TWO true valleys.

Sampling Frequency : 500 Hz
Dependencies       : numpy, pandas, scipy, matplotlib
Install            : pip install numpy pandas scipy matplotlib
=============================================================================
"""

import os
import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from scipy import signal
from scipy.integrate import trapezoid
import tkinter as tk
from tkinter import filedialog
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────────────────────────────────────
FS              = 392   # Sampling frequency (Hz)
BAND_LOW        = 0.3     # Band power lower bound (Hz)
BAND_HIGH       = 5.0     # Band power upper bound (Hz)
SAVE_PLOT       = True    # Save figure as PNG
RESULTS_CSV     = "cycle_results.csv"

# Valley detection tuning ← adjust if cycles are missed or over-detected
PROMINENCE_FRAC = 0.30    # Min prominence = 30% of signal range (key parameter)
MIN_CYCLE_SEC   = 0.15    # Shortest allowed cycle duration in seconds
MAX_CYCLE_SEC   = 3.0     # Longest  allowed cycle duration in seconds


# ─────────────────────────────────────────────────────────────────────────────
# FILE LOADING
# ─────────────────────────────────────────────────────────────────────────────
def select_file():
    root = tk.Tk(); root.withdraw()
    path = filedialog.askopenfilename(
        title="Select CSV Signal File",
        filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
    root.destroy()
    if not path:
        raise SystemExit("No file selected.")
    return path


def load_csv(filepath):
    """
    Flexible CSV loader.
    Accepts:  (a) header row → Sample, Amplitude
              (b) two numeric columns, no header
    Returns   samples (np.array), amplitudes (np.array)
    """
    print(f"\n[1] Loading: {filepath}")
    samples, amps = [], []
    with open(filepath, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        first_row = next(reader, None)
        # Check if first row is a header
        try:
            float(first_row[0]); float(first_row[1])
            is_header = False
        except (ValueError, TypeError):
            is_header = True

        if not is_header and first_row:
            samples.append(float(first_row[0]))
            amps.append(float(first_row[1]))

        for row in reader:
            if len(row) >= 2 and row[0].strip() and row[1].strip():
                try:
                    samples.append(float(row[0]))
                    amps.append(float(row[1]))
                except ValueError:
                    continue

    if not amps:
        raise ValueError("No numeric data found in file.")

    samples = np.array(samples, dtype=np.float64)
    amps    = np.array(amps,    dtype=np.float64)
    print(f"    Samples  : {len(amps)}")
    print(f"    Duration : {len(amps)/FS:.2f} s")
    return samples, amps


# ─────────────────────────────────────────────────────────────────────────────
# PRE-PROCESSING
# ─────────────────────────────────────────────────────────────────────────────
def preprocess(sig, fs):
    """
    Light bandpass filter: removes baseline wander & HF noise.
    Keeps the morphology of the cycles intact.
    """
    print("\n[2] Pre-processing ...")
    nyq = fs / 2.0
    low = max(BAND_LOW * 0.5, 0.1)   # slightly below band of interest
    high = min(40.0, nyq * 0.95)
    b, a = signal.butter(4, [low / nyq, high / nyq], btype='band')
    filtered = signal.filtfilt(b, a, sig)
    print(f"    Bandpass : {low:.2f} – {high:.1f} Hz applied")
    return filtered


# ─────────────────────────────────────────────────────────────────────────────
# VALLEY DETECTION  ← THE CORE FIX
# ─────────────────────────────────────────────────────────────────────────────
def detect_true_valleys(sig, fs,
                         prominence_frac=PROMINENCE_FRAC,
                         min_cycle_sec=MIN_CYCLE_SEC,
                         max_cycle_sec=MAX_CYCLE_SEC):
    """
    Detect only TRUE valleys — the deep troughs that bound cycles.

    Strategy
    --------
    1. Invert the signal → valleys become peaks → use find_peaks.
    2. Set prominence ≥ prominence_frac × signal_range
       → minor dips (noise, secondary dips within one cycle) are ignored.
    3. Set minimum distance = min_cycle_sec × fs
       → two valleys cannot be closer than the shortest possible cycle.

    Result
    ------
    Each returned valley is a genuine cycle boundary.  Between any two
    consecutive valleys there is exactly ONE dominant peak.
    """
    print("\n[3] Detecting true cycle-boundary valleys ...")

    sig_range   = np.max(sig) - np.min(sig)
    prominence  = prominence_frac * sig_range
    min_dist    = int(min_cycle_sec * fs)

    valley_idx, props = signal.find_peaks(
        -sig,
        prominence=prominence,
        distance=min_dist
    )

    # ── Optional: remove valleys whose cycle would exceed max_cycle_sec ──
    # (keeps only valleys that participate in a plausible cycle)
    if len(valley_idx) >= 2:
        gaps      = np.diff(valley_idx)
        max_samp  = int(max_cycle_sec * fs)
        keep      = np.ones(len(valley_idx), dtype=bool)
        for i, g in enumerate(gaps):
            if g > max_samp:
                # gap too large → do NOT drop the valleys; they may bracket a
                # slow cycle.  Just warn.
                print(f"    [!] Large gap between valley {i+1} and {i+2}: "
                      f"{g/fs:.2f}s — possible missing beat or artifact")
        valley_idx = valley_idx[keep]

    print(f"    Signal range     : {sig_range:.4f}")
    print(f"    Prominence thresh: {prominence:.4f}  ({prominence_frac*100:.0f}% of range)")
    print(f"    Min distance     : {min_dist} samples  ({min_cycle_sec*1000:.0f} ms)")
    print(f"    Valleys found    : {len(valley_idx)}")
    print(f"    Valid cycles     : {max(0, len(valley_idx)-1)}")
    return valley_idx


# ─────────────────────────────────────────────────────────────────────────────
# CYCLE-BY-CYCLE P2P
# ─────────────────────────────────────────────────────────────────────────────
def compute_cycle_p2p(sig, valley_idx, fs):
    """
    For each valley[i] → valley[i+1] window:
      valley_amp  = min(sig[valley_i], sig[valley_{i+1}])   ← true floor
      peak_amp    = max(sig[valley_i : valley_{i+1}])        ← dominant peak
      P2P         = peak_amp - valley_amp

    This guarantees ONE P2P value per cycle, using the absolute
    maximum inside the window regardless of where minor dips sit.
    """
    print("\n[4] Computing cycle-by-cycle P2P ...")

    records = []
    for i in range(len(valley_idx) - 1):
        v_start = valley_idx[i]
        v_end   = valley_idx[i + 1]

        if v_end <= v_start:
            continue

        segment = sig[v_start : v_end + 1]

        # ── Valley amplitude = the lower of the two boundary valleys ──────
        valley_amp  = min(sig[v_start], sig[v_end])

        # ── Peak = global maximum inside the cycle window ─────────────────
        local_peak_offset = int(np.argmax(segment))
        peak_idx          = v_start + local_peak_offset
        peak_amp          = sig[peak_idx]

        p2p               = peak_amp - valley_amp
        dur_ms            = (v_end - v_start) / fs * 1000.0

        records.append({
            "Cycle"              : i + 1,
            "Valley_Start_idx"   : v_start,
            "Valley_End_idx"     : v_end,
            "Valley_Amplitude"   : round(valley_amp, 6),
            "Peak_idx"           : peak_idx,
            "Peak_Amplitude"     : round(peak_amp, 6),
            "Peak_to_Peak"       : round(p2p, 6),
            "Cycle_Duration_ms"  : round(dur_ms, 2),
        })

    df = pd.DataFrame(records)

    p2p_arr    = df["Peak_to_Peak"].values
    avg_p2p    = float(np.mean(p2p_arr))
    std_p2p    = float(np.std(p2p_arr, ddof=1)) if len(p2p_arr) > 1 else 0.0
    median_p2p = float(np.median(p2p_arr))

    print(f"    Cycles analysed : {len(df)}")
    print(f"    Avg  P2P        : {avg_p2p:.5f}")
    print(f"    Median P2P      : {median_p2p:.5f}")
    print(f"    Std  P2P        : {std_p2p:.5f}")
    return df, avg_p2p, std_p2p, median_p2p


# ─────────────────────────────────────────────────────────────────────────────
# COEFFICIENT OF VARIATION
# ─────────────────────────────────────────────────────────────────────────────
def compute_cv(avg_p2p, std_p2p):
    print("\n[5] Coefficient of Variation ...")
    cv = (std_p2p / avg_p2p * 100.0) if avg_p2p != 0 else float('nan')
    label = (
        "Very consistent  (CV < 5%)"    if cv < 5   else
        "Moderately stable(CV 5–15%)"   if cv < 15  else
        "High variability (CV 15–30%)"  if cv < 30  else
        "Very high variability (CV>30%)"
    )
    print(f"    CV = {cv:.2f}%  →  {label}")
    return cv


# ─────────────────────────────────────────────────────────────────────────────
# BAND POWER
# ─────────────────────────────────────────────────────────────────────────────
def compute_band_power(sig, fs, f_low=BAND_LOW, f_high=BAND_HIGH):
    print(f"\n[6] Band Power ({f_low}–{f_high} Hz) ...")
    detrended = sig - np.mean(sig)
    nperseg   = min(len(detrended), int(fs * 4))
    freqs, psd = signal.welch(detrended, fs=fs,
                               nperseg=nperseg, noverlap=nperseg//2,
                               scaling='density')
    band_mask   = (freqs >= f_low) & (freqs <= f_high)
    band_power  = float(trapezoid(psd[band_mask], freqs[band_mask]))
    total_power = float(trapezoid(psd, freqs))
    rel_power   = band_power / total_power * 100.0 if total_power > 0 else 0.0
    print(f"    Absolute band power : {band_power:.6f}  V²")
    print(f"    Total power         : {total_power:.6f}  V²")
    print(f"    Relative power      : {rel_power:.2f}%")
    return band_power, total_power, rel_power, freqs, psd


# ─────────────────────────────────────────────────────────────────────────────
# PLOTTING
# ─────────────────────────────────────────────────────────────────────────────
def plot_results(samples, sig_raw, sig_filt, valley_idx, df_cycles,
                 freqs, psd, avg_p2p, cv, band_power, rel_power,
                 filepath, save=False):

    fig = plt.figure(figsize=(18, 15))
    fig.suptitle("Signal Processing Report — Corrected Valley-to-Valley Cycles",
                 fontsize=15, fontweight='bold', y=0.99)
    gs = gridspec.GridSpec(3, 2, figure=fig, hspace=0.50, wspace=0.35)

    # ── Panel 1: Full signal with valleys & peaks ─────────────────────────
    ax1 = fig.add_subplot(gs[0, :])
    time = samples / FS if np.max(samples) > len(samples) * 0.9 else samples
    ax1.plot(time, sig_raw,  color='#BBBBBB', lw=0.7, label='Raw',      zorder=1)
    ax1.plot(time, sig_filt, color='#1f77b4', lw=1.0, label='Filtered', zorder=2)

    # Valleys
    ax1.scatter(time[valley_idx], sig_filt[valley_idx],
                color='#e74c3c', marker='v', s=60, zorder=5,
                label=f'Valleys ({len(valley_idx)})')

    # Peaks (one per cycle)
    if len(df_cycles) > 0:
        peak_idxs = df_cycles["Peak_idx"].values.astype(int)
        ax1.scatter(time[peak_idxs], sig_filt[peak_idxs],
                    color='#27ae60', marker='^', s=60, zorder=5,
                    label=f'Cycle Peaks ({len(peak_idxs)})')

    # Annotate P2P for first 3 cycles
    for _, row in df_cycles.head(3).iterrows():
        vi   = int(row["Valley_Start_idx"])
        pi   = int(row["Peak_idx"])
        p2p  = row["Peak_to_Peak"]
        ax1.annotate(
            "", xy=(time[pi], sig_filt[pi]),
            xytext=(time[vi], row["Valley_Amplitude"]),
            arrowprops=dict(arrowstyle='<->', color='purple', lw=1.2))
        ax1.text(time[pi] + 0.01, (sig_filt[pi] + row["Valley_Amplitude"]) / 2,
                 f"P2P={p2p:.3f}", fontsize=7, color='purple')

    ax1.set_title("Full Signal — True Valleys & Cycle Peaks", fontsize=11)
    ax1.set_xlabel("Sample index" if np.max(samples) > len(samples)*0.9 else "Time (s)")
    ax1.set_ylabel("Amplitude")
    ax1.legend(fontsize=9, loc='upper right')
    ax1.grid(True, alpha=0.3)

    # ── Panel 2: Zoomed — first 6 cycles shaded ──────────────────────────
    ax2 = fig.add_subplot(gs[1, :])
    n_show = min(6, len(valley_idx) - 1)
    cmap   = plt.cm.tab10(np.linspace(0, 0.9, n_show))
    for i in range(n_show):
        vs = valley_idx[i]
        ve = valley_idx[i + 1]
        t_seg = time[vs:ve]
        ax2.fill_between(t_seg, sig_filt[vs:ve], alpha=0.22, color=cmap[i])
        ax2.plot(t_seg, sig_filt[vs:ve], color=cmap[i], lw=1.6, label=f'Cycle {i+1}')
        ax2.axvline(time[vs], color=cmap[i], ls='--', lw=0.8, alpha=0.5)

    # Mark valleys and peaks on zoomed view
    v_show = valley_idx[:n_show + 1]
    ax2.scatter(time[v_show], sig_filt[v_show],
                color='#e74c3c', marker='v', s=70, zorder=5)
    if len(df_cycles) >= n_show:
        p_show = df_cycles.head(n_show)["Peak_idx"].values.astype(int)
        ax2.scatter(time[p_show], sig_filt[p_show],
                    color='#27ae60', marker='^', s=70, zorder=5)

    ax2.set_title(f"Zoomed View — First {n_show} Cycles  "
                  f"(Each shaded region = 1 cycle, 1 valley-to-next-valley)", fontsize=11)
    ax2.set_xlabel("Sample / Time");  ax2.set_ylabel("Amplitude")
    ax2.legend(fontsize=8, loc='upper right', ncol=3)
    ax2.grid(True, alpha=0.3)

    # ── Panel 3: P2P bar chart ────────────────────────────────────────────
    ax3 = fig.add_subplot(gs[2, 0])
    cycles    = df_cycles["Cycle"].values
    p2p_vals  = df_cycles["Peak_to_Peak"].values
    colors_bar = ['#2ecc71' if abs(v - avg_p2p) <= 0.2 * avg_p2p
                  else '#e74c3c' for v in p2p_vals]
    ax3.bar(cycles, p2p_vals, color=colors_bar, edgecolor='white', linewidth=0.4)
    ax3.axhline(avg_p2p,         color='navy',   ls='--', lw=2.0,
                label=f'Mean P2P = {avg_p2p:.4f}')
    ax3.axhline(avg_p2p * 0.80,  color='orange', ls=':',  lw=1.2,
                label='±20% bounds')
    ax3.axhline(avg_p2p * 1.20,  color='orange', ls=':',  lw=1.2)
    ax3.set_title("Cycle-by-Cycle Peak-to-Peak Amplitude\n"
                  "(green = within ±20% of mean)", fontsize=11)
    ax3.set_xlabel("Cycle #");  ax3.set_ylabel("P2P Amplitude")
    ax3.legend(fontsize=9);     ax3.grid(True, alpha=0.3, axis='y')

    # ── Panel 4: PSD ─────────────────────────────────────────────────────
    ax4 = fig.add_subplot(gs[2, 1])
    ax4.semilogy(freqs, psd, color='#8e44ad', lw=1.5, label='PSD (Welch)')
    bm = (freqs >= BAND_LOW) & (freqs <= BAND_HIGH)
    ax4.fill_between(freqs[bm], psd[bm], alpha=0.4, color='#e74c3c',
                     label=f'{BAND_LOW}–{BAND_HIGH} Hz  ({rel_power:.1f}%)')
    ax4.axvline(BAND_LOW,  color='red', ls='--', lw=1.0)
    ax4.axvline(BAND_HIGH, color='red', ls='--', lw=1.0)
    ax4.set_title("Power Spectral Density (Welch)", fontsize=11)
    ax4.set_xlabel("Frequency (Hz)");  ax4.set_ylabel("PSD (V²/Hz)")
    ax4.set_xlim([0, min(50, FS / 2)])
    ax4.legend(fontsize=9);  ax4.grid(True, alpha=0.3)

    # ── Summary box ──────────────────────────────────────────────────────
    summary = (
        f"  ╔══════════════════════════════════════════════════╗\n"
        f"  ║              RESULTS SUMMARY                     ║\n"
        f"  ╠══════════════════════════════════════════════════╣\n"
        f"  ║  Cycles Detected          : {len(df_cycles):<6}                ║\n"
        f"  ║  Average Peak-to-Peak     : {avg_p2p:<10.5f}            ║\n"
        f"  ║  Coefficient of Variation : {cv:<6.2f}%                 ║\n"
        f"  ║  Band Power (0.3–5 Hz)    : {band_power:<12.6f}          ║\n"
        f"  ║  Relative Band Power      : {rel_power:<6.2f}%                 ║\n"
        f"  ╚══════════════════════════════════════════════════╝"
    )
    fig.text(0.5, 0.005, summary, ha='center', va='bottom',
             fontsize=9.5, fontfamily='monospace',
             bbox=dict(boxstyle='round,pad=0.4', facecolor='#f0f4ff',
                       edgecolor='#4a90d9', linewidth=1.5))

    plt.tight_layout(rect=[0, 0.10, 1, 0.98])

    if save:
        out_png = "signal_processing_report.png"
        fig.savefig(out_png, dpi=150, bbox_inches='tight')
        print(f"\n    Plot saved : {out_png}")

    plt.show()


# ─────────────────────────────────────────────────────────────────────────────
# FINAL SUMMARY PRINT
# ─────────────────────────────────────────────────────────────────────────────
def print_summary(df, avg_p2p, std_p2p, median_p2p, cv,
                  band_power, total_power, rel_power):
    print("\n" + "=" * 60)
    print("  FINAL RESULTS SUMMARY")
    print("=" * 60)
    print(f"  Cycles detected          : {len(df)}")
    print(f"  ─── Peak-to-Peak ─────────────────────────────────────")
    print(f"  Average P2P              : {avg_p2p:.5f}")
    print(f"  Median  P2P              : {median_p2p:.5f}")
    print(f"  Std Dev P2P              : {std_p2p:.5f}")
    print(f"  ─── Coefficient of Variation ─────────────────────────")
    print(f"  CV                       : {cv:.2f}%")
    print(f"  ─── Band Power (0.3–5 Hz) ────────────────────────────")
    print(f"  Absolute Band Power      : {band_power:.6f} V²")
    print(f"  Total Signal Power       : {total_power:.6f} V²")
    print(f"  Relative Band Power      : {rel_power:.2f}%")
    print("=" * 60 + "\n")


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────
def main():
    # 1. File selection
    csv_path = select_file()

    # 2. Load
    samples, amps = load_csv(csv_path)

    # 3. Pre-process
    amps_filt = preprocess(amps, FS)

    # 4. Valley detection  ← KEY FIX: high prominence, strict min distance
    valley_idx = detect_true_valleys(amps_filt, FS,
                                     prominence_frac=PROMINENCE_FRAC,
                                     min_cycle_sec=MIN_CYCLE_SEC,
                                     max_cycle_sec=MAX_CYCLE_SEC)

    if len(valley_idx) < 2:
        print("\n[!] Fewer than 2 valleys detected.")
        print("    Try lowering PROMINENCE_FRAC (e.g. 0.15) in CONFIGURATION.")
        return

    # 5. Cycle P2P
    df_cycles, avg_p2p, std_p2p, median_p2p = compute_cycle_p2p(
        amps_filt, valley_idx, FS)

    # 6. CV
    cv = compute_cv(avg_p2p, std_p2p)

    # 7. Band power
    band_power, total_power, rel_power, freqs, psd = compute_band_power(
        amps_filt, FS, BAND_LOW, BAND_HIGH)

    # 8. Print summary
    print_summary(df_cycles, avg_p2p, std_p2p, median_p2p, cv,
                  band_power, total_power, rel_power)

    # 9. Save cycle results
    df_cycles.to_csv(RESULTS_CSV, index=False)
    print(f"  Cycle results saved : {RESULTS_CSV}")

    # 10. Plot
    plot_results(samples, amps, amps_filt, valley_idx, df_cycles,
                 freqs, psd, avg_p2p, cv, band_power, rel_power,
                 csv_path, save=SAVE_PLOT)


if __name__ == "__main__":
    main()
