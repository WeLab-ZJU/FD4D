# FD4D

FD4D is a programmable full-duplex optical platform for multi-region optogenetic perturbation and continuous fluorescence recording in freely moving animals. It combines a customized glass-coated fiber bundle with galvanometer-based beam steering, allowing stimulation light to be delivered to selected fiber channels while fluorescence is acquired continuously through the same optical pathway.

## Why FD4D

FD4D is designed for experiments that require control over both the stimulation site and the temporal structure of neural perturbation. Stimulation sites, activation order, onset intervals, waveform, frequency, duration, and power can be programmed independently, while distributed calcium activity is monitored throughout the perturbation window.

Continuous readout during stimulation makes it possible to:

- calibrate stimulation power against spontaneous and evoked calcium activity,
- compare responses in stimulated and non-stimulated regions,
- quantify inter-regional response timing and coordination,
- deliver spatially patterned or sequential stimulation,
- and implement behavior-triggered perturbation protocols.

The customized glass-coated fiber bundle is designed to reduce stimulation-associated optical contamination under the tested recording conditions, while galvanometer-based beam steering enables selective addressing of individual fiber channels.

## Scope

FD4D measurements in this study are based on population-level calcium fluorescence and therefore describe neural dynamics on the timescale resolved by fiber photometry. The behavioral and timing-related findings are demonstrated in the tested circuits, stimulation configurations, and behavioral contexts. They should not be interpreted as a general mechanism that applies to all brain regions or experimental states.

## Repository

This repository accompanies the FD4D study and contains multi-fiber photometry preprocessing code, figure-generation notebooks, and the corresponding raw recordings. The notebooks cover calcium dynamics, inter-regional correlations, and response timing.

The analysis scripts may depend on the acquisition configuration, file organization, and experimental parameters described in the accompanying manuscript.

## Repository structure

```text
preprocessing code/   Shared multi-fiber photometry preprocessing modules
Fig1F/                Figure 1F notebook and raw recording
Fig3/                 Figure 3 notebooks, raw recordings and README
Fig4/Fig4D-K/         Figure 4D–K notebook, raw recordings and README
```

## Preprocessing code

- `preprocessing code/Multi_fiber_data_processing.py`: zero filling, resampling, baseline removal, 405 nm regression, low-pass filtering and ΔF/F calculation.
- `preprocessing code/airPLS_module.py`: airPLS baseline correction.

All notebooks import these modules through relative paths, so keep the folder layout unchanged.

## Figure notebooks

- [`Fig1F/Fig1f.ipynb`](Fig1F/Fig1f.ipynb): sequential stimulation traces across seven recorded regions and the stimulation-period correlation heatmap. Data: `Fig1F/20221118-7_Fig1f.xlsx`.
- [`Fig3/Fig3A-C.ipynb`](Fig3/Fig3A-C.ipynb): 4 Hz sinusoidal versus pulsed stimulation of PL/mPFC across increasing power, with representative traces, spectrograms and band power. Data: `Fig3/data/Sin_vs_pulse_stim_raw_data/`.
- [`Fig3/Fig3G-M.ipynb`](Fig3/Fig3G-M.ipynb): low-power 4 Hz sinusoidal stimulation of PL in 11 mice, with mean mPFC ΔF/F (G), total inter-regional correlation (H) and PL–VTA correlation in two groups (L, M). Data: `Fig3/data/Low-power_sin_stim_PL_4hz_raw_data/`.
- [`Fig4/Fig4D-K/Fig4D-K.ipynb`](Fig4/Fig4D-K/Fig4D-K.ipynb): PL and BNST activity during novel-object investigation in four mice, with an example trace (D), mean response (E), heatmaps grouped by mouse (F), phase-averaged responses (G), rise time (H, I) and PL–BNST cross-correlation lag (J, K). Data: `Fig4/Fig4D-K/data/`.

Details of the analysis and outputs are in [`Fig3/README.md`](Fig3/README.md) and [`Fig4/Fig4D-K/README.md`](Fig4/Fig4D-K/README.md).

## Usage

Install the dependencies:

```bash
pip install -r Fig3/requirements.txt
```

Run each notebook from its own folder, for example:

```bash
cd Fig4/Fig4D-K
python -m nbconvert --to notebook --execute --inplace Fig4D-K.ipynb
```

Figures and intermediate plotting data are written next to each notebook: `Fig1F/Fig1f_event_average/`, `Fig3/Fig3_results/` and `Fig4/Fig4D-K/Fig4DK_results/`.
