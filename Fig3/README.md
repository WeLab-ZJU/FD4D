# Figure 3. Sinusoidal and pulsed stimulation at increasing power

This notebook starts from four raw fiber-photometry recordings and draws Figure 3 one panel per cell.

## Recordings

| File | Waveform | Role |
| --- | --- | --- |
| `data/20251217-1-sin.xlsx` | sinusoidal | panel C statistics |
| `data/20251217-4-sin.xlsx` | sinusoidal | panel C statistics and panel A |
| `data/20251217-2-pulse.xlsx` | pulsed | panel D statistics |
| `data/20251217-5-pulse.xlsx` | pulsed | panel D statistics and panel B |

Each file contains 405/473 nm traces for mPFC, BNST, dStr, CeA, BLA, dCA1 and VTA, plus the stimulation epoch table and channel offsets. The notebook analyzes the PL/mPFC channel.

## Figure

- **A.** Representative mPFC ΔF/F and spectrogram during 4 Hz sinusoidal stimulation.
- **B.** Representative mPFC ΔF/F and spectrogram during 4 Hz pulsed stimulation, using `20251217-5`.
- **C.** PL/mPFC band power at 4, 8, 12 and 16 Hz. Mean ± SEM across `20251217-1` and `20251217-4`, drawn like the PL panel of the sinusoidal error-bar figure.
- **D.** PL/mPFC band power at 4, 8, 12 and 16 Hz. Mean ± SEM across `20251217-2` and `20251217-5`, drawn like the PL panel of the pulsed error-bar figure.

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
pip install -r requirements.txt
jupyter notebook Fig3.ipynb
```

Or execute the notebook from the command line:

```bash
python -m nbconvert --to notebook --execute --inplace Fig3.ipynb
```

## Outputs

- `Fig3_results/Fig3A.png/.pdf`
- `Fig3_results/Fig3B.png/.pdf`
- `Fig3_results/Fig3C.png/.pdf`
- `Fig3_results/Fig3D.png/.pdf`
- `Fig3_results/bandpower_per_animal.csv`
- `Fig3_results/bandpower_mean_sem.csv`

## Figure 3G–M

`Fig3G-M.ipynb` starts from `data/Low-power_sin_stim_PL_4hz_raw_data/` and draws the low-power 4 Hz panels.

- **G.** Mean mPFC ΔF/F of all 11 mice.
- **H.** Total correlation, the mean Pearson r across the 21 region pairs.
- **L.** PL–VTA correlation of Group 1.
- **M.** PL–VTA correlation of Group 2.

Preprocessing resamples each channel, removes the baseline with airPLS (`λ = 10^13`), regresses 473 nm against 405 nm, low-pass filters the corrected trace, and computes ΔF/F with a 6000-sample sliding F0.

```bash
python -m nbconvert --to notebook --execute --inplace Fig3G-M.ipynb
```

- `Fig3_results/Fig3G.png/.pdf`
- `Fig3_results/Fig3H.png/.pdf`
- `Fig3_results/Fig3L.png/.pdf`
- `Fig3_results/Fig3M.png/.pdf`
