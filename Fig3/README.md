# Figure 3. Sinusoidal and pulsed stimulation

This folder contains two notebooks. Both write their outputs to `Fig3_results/`.

- `Fig3A-C.ipynb`: sinusoidal and pulsed stimulation at increasing power.
- `Fig3G-M.ipynb`: low-power 4 Hz sinusoidal stimulation of PL.

Install the dependencies with `pip install -r requirements.txt`.

# Figure 3A–C. Sinusoidal and pulsed stimulation at increasing power

`Fig3A-C.ipynb` starts from four raw fiber-photometry recordings in `data/Sin_vs_pulse_stim_raw_data/` and draws Figure 3A–C one panel per cell.

## Recordings

| File | Waveform | Role |
| --- | --- | --- |
| `20251217-1-sin.xlsx` | sinusoidal | panel C1 band power |
| `20251217-4-sin.xlsx` | sinusoidal | panel C1 band power and panel A |
| `20251217-2-pulse.xlsx` | pulsed | panel C2 band power |
| `20251217-5-pulse.xlsx` | pulsed | panel C2 band power and panel B |

Each file contains 405/473 nm traces for mPFC, BNST, dStr, CeA, BLA, dCA1 and VTA, plus the stimulation epoch table and channel offsets. The notebook analyzes the PL/mPFC channel.

## Figure

- **A.** Representative mPFC ΔF/F and spectrogram during 4 Hz sinusoidal stimulation, using `20251217-4`.
- **B.** Representative mPFC ΔF/F and spectrogram during 4 Hz pulsed stimulation, using `20251217-5`.
- **C1.** PL/mPFC band power at 4, 8, 12 and 16 Hz during sinusoidal stimulation. Mean ± SEM across `20251217-1` and `20251217-4`.
- **C2.** PL/mPFC band power at 4, 8, 12 and 16 Hz during pulsed stimulation. Mean ± SEM across `20251217-2` and `20251217-5`.

Spectrograms convert STFT power to dB, z-score the values over frequencies up to 40 Hz, and display them with the rainbow colormap and a color scale from -3 to 3. The color bar is labeled at -2, 0 and 2.

The eight stimulation epochs are labeled 8, 16, 32, 63, 125, 250, 500 and 1000 μW. In the analysis tables these epochs are stored as 8, 16, 31, 62.5, 125, 250, 500 and 1000 μW.

## Preprocessing

The notebook imports `Multi_fiber_data_processing.py` from `../preprocessing code`.

1. Replace zeros with the median of a ±4-sample neighborhood.
2. Remove baseline drift with airPLS (`λ = 10^13`, polynomial order 2, 15 iterations).
3. Correct the 473 nm trace by linear regression against the 405 nm trace.
4. Compute `ΔF/F = (F − F0) / (F0 − offset)`, where `F0` is the mean of the corrected 473 nm trace.

The low-pass filter and 6000-sample sliding F0 inside `MPF_pipeline` are not used, so the PL band-power statistics stay comparable to the multi-power error-bar figures.

## Spectral analysis

- Sampling rate: `n / (t[-1] − t[0])`
- STFT: Hann window, `nperseg = 256`, `noverlap = 128`
- Band power: mean STFT power in `center ± 0.2 Hz` within each 60 s stimulation epoch
- Spectrogram display: `10 log10(power)` is z-scored as `(x − mean) / std` before plotting
- Group statistic: mean ± SEM of the per-animal dB values

## Run

```bash
jupyter notebook Fig3A-C.ipynb
```

Or execute the notebook from the command line:

```bash
python -m nbconvert --to notebook --execute --inplace Fig3A-C.ipynb
```

## Outputs

- `Fig3_results/Fig3A.png/.pdf`
- `Fig3_results/Fig3B.png/.pdf`
- `Fig3_results/Fig3C1.png/.pdf`
- `Fig3_results/Fig3C2.png/.pdf`
- `Fig3_results/bandpower_per_animal.csv`
- `Fig3_results/bandpower_mean_sem.csv`

# Figure 3G–M. Low-power 4 Hz sinusoidal stimulation of PL

`Fig3G-M.ipynb` starts from `data/Low-power_sin_stim_PL_4hz_raw_data/` and draws the low-power 4 Hz panels.

## Recordings

The notebook reads the recordings in the `Group1/` and `Group2/` subfolders. The same 11 files are also stored directly in `data/Low-power_sin_stim_PL_4hz_raw_data/`.

- Group 1 (6 mice): 5347, 5348, 6510, Y0802, Y897, Y898
- Group 2 (5 mice): 5346, 6513, Y0801, Y0803, Y0900

## Figure

Each panel compares the Pre, On, Off and Late Off epochs.

- **G.** Mean mPFC ΔF/F of all 11 mice.
- **H.** Total correlation, the mean Pearson r across the 21 region pairs, shown separately for Group 1 and Group 2.
- **L.** PL–VTA correlation of Group 1.
- **M.** PL–VTA correlation of Group 2.

## Preprocessing and analysis

Preprocessing resamples each channel, removes the baseline with airPLS (`λ = 10^13`), regresses 473 nm against 405 nm, low-pass filters the corrected trace, and computes ΔF/F with a 6000-sample sliding F0.

Each epoch is about 180 s. When the event table contains only the stimulation epoch, the 180 s before and after stimulation are used as Pre and Off. Late Off is included only when that window is present and complete.

Panels G and H compare epochs with paired t-tests and Holm correction.

## Run

```bash
python -m nbconvert --to notebook --execute --inplace Fig3G-M.ipynb
```

## Outputs

- `Fig3_results/Fig3G.png/.pdf`
- `Fig3_results/Fig3H.png/.pdf`
- `Fig3_results/Fig3L.png/.pdf`
- `Fig3_results/Fig3M.png/.pdf`
- `Fig3_results/Fig3G_mouse_mean_dff.csv`
- `Fig3_results/Fig3G_paired_tests.csv`
- `Fig3_results/Fig3_pair_correlation.csv`
- `Fig3_results/Fig3H_total_correlation.csv`
- `Fig3_results/Fig3L_mouse_r.csv`
- `Fig3_results/Fig3M_mouse_r.csv`
