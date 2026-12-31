# Figure 4D–K. Novel-object investigation

This notebook starts from four raw NOR recordings and draws Figure 4D–K one panel per cell.

## Recordings

| File | Role |
| --- | --- |
| `data/20240730-5-D-5377-1NOVEL_data.xlsx` | trial averages and heatmaps |
| `data/20240730-6-D-5375-1NOVEL_data.xlsx` | trial averages and panel D example |
| `data/20240801-4-A-SS-1NOVEL_data.xlsx` | trial averages and heatmaps |
| `data/20240801-8-C-MLS-1NOVEL_data.xlsx` | trial averages and heatmaps |

Each workbook contains the 405/473 nm traces, the behavior table and the channel offsets. The channel named `mPFC` is plotted as PL. Familiar is `Investigating OLD 1`. Novel is `Investigating NOVEL`.

`data/figure_trials.csv` lists the 52 Novel bouts and 47 Familiar bouts used in the figure. The behavior sheets contain additional bouts that were not included.

## Figure

- **D.** Example PL and BNST ΔF/F from `20240730-6-D-5375` during the first 200 s. Familiar bouts are purple and Novel bouts are yellow.
- **E.** Mean ± SEM Novel z-scored ΔF/F from 5 s before onset to 15 s after onset.
- **F.** Novel trial heatmaps. Trials are not sorted; bouts from the same mouse are shown together.
- **G.** Novel mean z-scored ΔF/F in Pre (−5 to 0 s), Novel (0 to 3 s) and Post (5 to 15 s).
- **H.** PL rise time, Familiar versus Novel.
- **I.** BNST rise time, Familiar versus Novel.
- **J.** PL$^{BLA}$ and BNST$^{BLA}$ lag histogram.
- **K.** PL–BNST lag, Familiar versus Novel.

## Preprocessing

The notebook imports `Multi_fiber_data_processing.py` from `../../preprocessing code`.

1. Replace zeros with the median of a ±4-sample neighborhood.
2. Resample each channel onto a uniform time base.
3. Remove baseline drift with airPLS (`λ = 10^12`, polynomial order 2, 15 iterations).
4. Correct the 473 nm trace by linear regression against the 405 nm trace.
5. Low-pass filter the corrected trace at 0.1 cycles/sample.
6. Compute `ΔF/F = (F − F0) / (F0 − offset)`, where `F0` is the 6000-sample sliding mean.

## Trial analysis

Each listed bout is cut from 5 s before onset to 15 s after onset and z-scored to that 5 s baseline. The trace is linearly interpolated to 1250 points.

- Peak and mean z-scored ΔF/F use the 0 to 15 s window.
- Rise time is the interval from the peak back to the last point at or above 10% of that peak.
- Cross-correlation uses the first `int(10 × sampling rate)` samples of each extracted trial. PL and BNST are smoothed (`σ = 1.0`), the full cross-correlation is smoothed (`σ = 0.5`), and the lag is the time of the maximum correlation.

## Run

```bash
pip install -r requirements.txt
jupyter notebook Fig4D-K.ipynb
```

Or execute the notebook from this folder:

```bash
python -m nbconvert --to notebook --execute --inplace Fig4D-K.ipynb
```

## Outputs

- `Fig4DK_results/Fig4D.png/.pdf` through `Fig4DK_results/Fig4K.png/.pdf`
- `Fig4DK_results/Fig4E_novel_mean_sem.csv`
- `Fig4DK_results/Fig4F_novel_heatmap_order.csv`
- `Fig4DK_results/Fig4G_novel_phase_mean.csv`
- `Fig4DK_results/Fig4H_PL_rise_time.csv`
- `Fig4DK_results/Fig4I_BNST_rise_time.csv`
- `Fig4DK_results/Fig4JK_lag.csv`
- `Fig4DK_results/Fig4JK_lag_summary.csv`
- `Fig4DK_results/Fig4K_lag.csv`
- `Fig4DK_results/Fig4JK_cross_correlation.png/.pdf`
- `Fig4DK_results/Fig4JK_cross_correlation.csv`
- `Fig4DK_results/Fig4JK_cross_correlation_comparison.png/.pdf`
- `Fig4DK_results/Fig4JK_lag_comparison.png/.pdf`
- `Fig4DK_results/figure_trials_zscore.npz`
