"""Fiber-photometry preprocessing for the multi-region recordings.

The pipeline fills dropped samples, resamples each channel onto a uniform
time base, removes the baseline with airPLS, regresses the 473 nm signal
against the 405 nm signal, low-pass filters the corrected trace, and
computes ΔF/F.

Baseline removal calls airPLS from airPLS_module.py in this same folder.
That module is the Python translation of airPLS by Renato Lombardo,
distributed under the GNU LGPL.
Reference: Z.-M. Zhang, S. Chen, and Y.-Z. Liang, Analyst 135, 1138-1146 (2010).
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.fftpack import fft, ifft
from scipy.interpolate import interp1d
from scipy.stats import linregress

# Resolve airPLS_module.py from this file's folder, so a clone runs without
# editing any path.
_MODULE_DIR = Path(__file__).resolve().parent
if str(_MODULE_DIR) not in sys.path:
    sys.path.insert(0, str(_MODULE_DIR))

from airPLS_module import WhittakerSmooth, airPLS


def read_excel_file(file_path):
    """Read the first sheet of a recording workbook.

    Returns the table and a mapping from each usable 405 nm column name
    to its column index. The time column is stored under its own name.
    """
    df = pd.read_excel(file_path)
    column_names = df.columns.tolist()
    df_index_dict = {column_names[0]: 0}
    roi_columns = [
        (col, df.columns.get_loc(col))
        for col in column_names
        if "_405" in col
    ]
    if not roi_columns:
        raise ValueError("No columns containing '_405' were found.")
    for col, index in roi_columns:
        if not (df[col] == 0).all():
            df_index_dict[col] = index
    return df, df_index_dict


def uniform_sig(time, sig, sf, ef, num_points=10000):
    """Resample a signal onto a uniform time grid by cubic interpolation."""
    if num_points < len(time):
        num_points = 2 * len(time)
    time = np.asarray(time, dtype=float)
    sig = np.asarray(sig, dtype=float)

    if sf < 0:
        raise ValueError("Start frame must be non-negative.")
    if time.shape[0] != sig.shape[0]:
        raise ValueError("Time and signal arrays must have the same length.")
    if ef > 0:
        time = time[sf:ef]
        sig = sig[sf:ef]
    else:
        time = time[sf:]
        sig = sig[sf:]

    t_uniform = np.linspace(time[0], time[-1], num_points)
    interpolator = interp1d(time, sig, kind="cubic")
    return t_uniform, interpolator(t_uniform)


def sig_corr(fig_on, time, sig_405, sig_473, time_corr=None, sampling_rate=1, name="Signal Correction"):
    """Correct the 473 nm signal by linear regression against the 405 nm signal.

    Returns the time base used for the fit and the corrected 473 nm trace.
    The corrected trace is the regression residual plus the mean of the
    473 nm signal in the fitting window.
    """
    sig_405 = np.asarray(sig_405, dtype=float)
    sig_473 = np.asarray(sig_473, dtype=float)
    time = np.asarray(time, dtype=float)
    if time_corr is None:
        corr_sta, corr_end = 0, len(sig_405)
    else:
        corr_sta, corr_end = time_corr
        corr_sta = max(0, corr_sta)
        corr_end = min(len(sig_405), len(sig_473), corr_end)

    x = sig_405[corr_sta:corr_end]
    y = sig_473[corr_sta:corr_end]
    t = time[corr_sta:corr_end]
    slope, intercept, _, _, _ = linregress(x, y)
    sig_473_corr = y - (intercept + slope * x) + np.mean(y)

    if fig_on:
        plt.figure(figsize=(10, 6))
        plt.plot(time, slope * sig_405 + intercept, label="Linear fit", alpha=0.7)
        plt.plot(time, sig_405, label="405 nm", alpha=0.7)
        plt.plot(time, sig_473, label="473 nm", alpha=0.7)
        plt.xlabel("Time (s)")
        plt.ylabel("Intensity (a.u.)")
        plt.legend()
        plt.tight_layout()
        plt.show()

    return t, sig_473_corr


def sliding_mean(signal, window_size):
    """Centered sliding mean used as F0.

    The half-window is window_size // 2. At the edges, the window is shortened
    to the samples that exist.
    """
    signal = np.asarray(signal, dtype=float)
    n = signal.size
    half = int(window_size) // 2
    cumulative = np.empty(n + 1, dtype=float)
    cumulative[0] = 0.0
    np.cumsum(signal, out=cumulative[1:])
    index = np.arange(n)
    start = np.maximum(0, index - half)
    end = np.minimum(n, index + half + 1)
    return (cumulative[end] - cumulative[start]) / (end - start)


def cal_dff(signal, offset=None, window_size=None):
    """Compute ΔF/F as (F − F0) / (F0 − offset).

    If window_size is None, F0 is the mean of the whole trace. Otherwise F0
    is the centered sliding mean from ``sliding_mean``.
    """
    signal = np.asarray(signal, dtype=float)
    if offset is None:
        offset = 1e-6

    if window_size is None:
        f0 = np.mean(signal)
    else:
        f0 = sliding_mean(signal, window_size)
    return (signal - f0) / (f0 - offset)


def low_pass_filter(signal, cutoff):
    """Zero Fourier coefficients above ``cutoff`` cycles per sample."""
    fft_coeffs = fft(signal)
    freq = np.fft.fftfreq(len(signal))
    fft_coeffs[np.abs(freq) > cutoff] = 0
    return np.real(ifft(fft_coeffs))


def sig_comp(t, baseline, sig_uniform):
    """Subtract the airPLS baseline and add back the first sample."""
    if not (len(t) == len(baseline) == len(sig_uniform)):
        raise ValueError("Time, baseline, and signal must have the same length.")
    return sig_uniform - baseline + sig_uniform[0]


def replace_zeros_with_median(sequence, window_size=4):
    """Replace zero samples with the median of nearby non-zero samples."""
    sequence = np.asarray(sequence, dtype=float)
    replaced = sequence.copy()
    for i, value in enumerate(sequence):
        if value == 0:
            start = max(0, i - window_size)
            end = min(len(sequence), i + window_size + 1)
            neighbors = sequence[start:end]
            neighbors = neighbors[neighbors != 0]
            replaced[i] = np.median(neighbors) if len(neighbors) else 0
    return replaced


def process_signal(
    t_raw,
    sig_405_index,
    sig_473_index,
    mpf_df,
    sf,
    ef,
    sampling_point,
    lambda_,
    offset,
    selected_channel,
    ch,
    sampling_rate,
    save_folder,
):
    """Preprocess one or all channels and return the ΔF/F traces.

    Diagnostic figures are written only when ``save_folder`` is given.
    """
    dff_channels = []

    def process_single_signal(i):
        sig_405 = replace_zeros_with_median(mpf_df.iloc[:, sig_405_index[i]].to_numpy(dtype=float))
        sig_473 = replace_zeros_with_median(mpf_df.iloc[:, sig_473_index[i]].to_numpy(dtype=float))
        t_uniform, sig_405_uniform = uniform_sig(t_raw, sig_405, sf=sf, ef=ef, num_points=sampling_point)
        _, sig_473_uniform = uniform_sig(t_raw, sig_473, sf=sf, ef=ef, num_points=sampling_point)
        baseline_405 = airPLS(sig_405_uniform, lambda_=lambda_, porder=2, itermax=15)
        baseline_473 = airPLS(sig_473_uniform, lambda_=lambda_, porder=2, itermax=15)
        sig_405_air = sig_comp(t_uniform, baseline_405, sig_405_uniform)
        sig_473_air = sig_comp(t_uniform, baseline_473, sig_473_uniform)
        t_corr, sig_473_corr = sig_corr(
            fig_on=False,
            time=t_uniform,
            sig_405=sig_405_air,
            sig_473=sig_473_air,
            sampling_rate=sampling_rate,
            name=f"ROI{i}",
        )
        denoised = low_pass_filter(sig_473_corr, cutoff=0.1)
        dff = cal_dff(denoised, offset[i], window_size=6000)
        dff_channels.append(dff)
        return sig_405, sig_473, t_corr, dff

    def save_signals(sig_405, sig_473, t_corr, dff, i):
        fig, axes = plt.subplots(3, 1, figsize=(18, 8))
        axes[0].plot(t_raw, sig_405, color="g", label="405 nm")
        axes[1].plot(t_raw, sig_473, color="m", label="473 nm")
        axes[2].plot(t_corr, dff, color="DeepSkyBlue", label=f"ΔF/F {ch[i]}")
        for ax in axes:
            ax.legend(loc="upper right")
            ax.set_xlabel("Time (s)")
        axes[0].set_ylabel("Intensity (a.u.)")
        axes[1].set_ylabel("Intensity (a.u.)")
        axes[2].set_ylabel("ΔF/F")
        fig.tight_layout()
        fig.savefig(os.path.join(save_folder, f"ROI{i + 1}_{ch[i]}_raw_data_show.png"))
        plt.close(fig)

    channel_indices = range(len(sig_405_index)) if selected_channel == "all" else [selected_channel]
    for i in channel_indices:
        sig_405, sig_473, t_corr, dff = process_single_signal(i)
        if save_folder:
            save_signals(sig_405, sig_473, t_corr, dff, i)
    return np.stack(dff_channels, axis=0)


def MPF_pipeline(datapath, selected_channel, ch, offset, sf, ef, lambda_, sampling_fold, save_folder):
    """Run the preprocessing pipeline on one recording workbook.

    Returns the sampling rate and an array of ΔF/F traces, one row per channel.
    """
    mpf_df, df_index_dict = read_excel_file(datapath)
    sig405_index = [value for key, value in df_index_dict.items() if key != "Time"]
    sig473_index = [value + 1 for value in sig405_index]
    t_raw = np.asarray(mpf_df["Time"], dtype=float)
    sampling_point = t_raw.shape[0] * sampling_fold
    sampling_rate = sampling_point / (t_raw[ef] - t_raw[sf])
    dff = process_signal(
        t_raw,
        sig405_index,
        sig473_index,
        mpf_df,
        sf,
        ef,
        sampling_point,
        lambda_,
        offset,
        selected_channel,
        ch,
        sampling_rate,
        save_folder=save_folder,
    )
    return sampling_rate, dff
