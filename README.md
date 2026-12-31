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

This repository accompanies the FD4D study and contains analysis code, figure-generation scripts, and supporting materials for optical validation, calcium dynamics, inter-regional correlations, response timing, and behavior-linked stimulation experiments.

The analysis scripts may depend on the acquisition configuration, file organization, and experimental parameters described in the accompanying manuscript.

## Figure notebooks

- `Fig1F/Fig1f.ipynb`: sequential stimulation traces and correlation heatmap.
- `Fig3/Fig3.ipynb`: 4 Hz sinusoidal versus pulsed stimulation of PL/mPFC across increasing power.

