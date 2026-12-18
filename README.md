# Simulating Differentially Rotating Hybrid Neutron Star Merger Remnants: How Deconfinement Phase Transitions Affect Hydrodynamic Instabilities

Undergraduate honors thesis research conducted at the
University of California, Berkeley, through the Network
for Neutrinos, Nuclear Astrophysics, and Symmetries (N3AS).

**[Read the Honors Thesis (PDF)](Thesis/Emilie_Cote_Physics_Honors_Thesis.pdf)** |
[View Research Poster (PDF)](Posters/Simulating_Differentially_Rotating_Hybrid_Stars.pdf)

## Research Overview

The extreme densities reached in binary neutron star merger remnants may allow hadronic matter to undergo a deconfinement phase transition, leading to the emergence of deconfined quarks and potentially altering the hydrodynamic evolution and gravitational-wave emission of the remnant.

This project investigates how deconfinement phase transitions affect the development of non-axisymmetric fluid instabilities in differentially rotating neutron stars modeled as potential post-merger remnants.

## Computational Methodology

We performed three-dimensional, fully general-relativistic hydrodynamic (GRHD) simulations using the Einstein Toolkit and IllinoisGRMHD on the Expanse supercomputer at the San Diego Supercomputer Center (SDSC).

- Constructed differentially rotating stellar models with varying degrees of differential rotation and stability.
- Compared corresponding models using hadronic and hybrid quark-hadron equations of state (EOS).
- Converted finite-temperature EOS tables from CompOSE to StellarCollapse format.
- Investigated the spatial and temporal evolution of hydrodynamic variables.

## Data Analysis

### Hydrodynamic Instabilities

- Spatial and temporal evolution of baryonic rest-mass density, temperature, electron fraction, and pressure.
- Azimuthal mode decomposition of the rest-mass density.
- Identification and comparison of non-axisymmetric fluid instabilities, including the one-arm spiral instability.
- Investigation of instability development as a function of stellar stability and EOS composition.

### Gravitational-Wave Analysis

- Reconstruction of gravitational-wave strain from the Newman–Penrose Weyl scalar using fixed-frequency integration (FFI).
- Fourier spectral analysis of the (l, m) = (2, 1) and (2, 2) gravitational-wave modes.
- Investigation of spectral differences between corresponding hadronic and hybrid models.
- Sensitivity analysis of gravitational-wave spectra to the choice of FFI cutoff frequency.
- Comparison with projected sensitivity curves for the Einstein Telescope.

## Key Findings

- The presence of deconfined quarks appears to delay the development of non-axisymmetric fluid instabilities.
- The delay increases as the ratio of rotational kinetic energy to gravitational binding energy, |T/W|, decreases toward the instability threshold.
- Gravitational-wave spectra exhibit differences in peak frequencies and spectral amplitudes between corresponding hadronic and hybrid models.
- Within the investigated frequency range of 1–10 kHz, the highest-amplitude spectral peaks of the m = 1 mode occur at frequencies approximately 12.2% and 18.6% lower in two hybrid models relative to their hadronic counterparts.
- Further investigation is required to establish the physical interpretation and observational detectability of these spectral differences.

## Repository Structure

| Directory | Description |
|---|---|
| [Thesis](Thesis/) | Honors thesis and research findings |
| [EOS Conversion](Converting_EOS_from_CompOSE_to_StellarCollapse/) | EOS conversion, augmentation, and validation tools |
| [EOS](EOS/) | Equation of state resources |
| [Gravitational Wave Analysis](Gravitational_Wave_Analysis/) | Waveform reconstruction, spectral analysis, and detector sensitivity comparisons |
| [Hydrodynamic Instability Analysis](Hydrodynamic_Instability_Analysis/) | Analysis of non-axisymmetric fluid instabilities |
| [Stellar Equilibrium Analysis](Stellar_Equilibrium_Analysis/) | Analysis of initial stellar model properties |
| [Simulation Configurations](Simulation_Configurations/) | Numerical simulation configuration files |
| [Simulation Utilities](Simulation_Utilities/) | Supporting computational utilities and unit conversions |
| [Movie Generating Scripts](movie_generating_scripts/) | Python scripts for visualizing hydrodynamic evolution |
| [Results](Results/) | Research figures, simulation visualizations, and numerical sensitivity analyses |
| [Posters](Posters/) | Research posters and presentations |

## Computational Tools

- **Simulation framework:** Einstein Toolkit, Cactus, IllinoisGRMHD
- **High-performance computing:** SDSC Expanse
- **Data analysis:** Python, NumPy, SciPy, pandas, kuibit
- **Visualization:** Matplotlib, Jupyter Notebook
- **Data formats:** HDF5, ASCII, finite-temperature EOS tables

## Research Materials

![Research Poster](Posters/N3AS_Merger_Remnants_Poster_2024.png)

## Scientific Resources

### Equations of State

- [CompOSE — CompStar Online Supernova Equations of State](https://compose.obspm.fr/)
- [Hybrid Quark-Hadron EOS Models](https://compose.obspm.fr/table/fam%3D3/part%3D2#)
- [StellarCollapse EOS and Microphysics](https://stellarcollapse.org/index.php/microphysics.html)

### Numerical Relativity and Simulation Tools

- [Einstein Toolkit](https://www.einsteintoolkit.org/)
- [Zelmani](https://stellarcollapse.org/Zelmani.html)
- [kuibit](https://github.com/Sbozzolo/kuibit)

### Gravitational-Wave Analysis

- [Reisswig & Pollney — Notes on the Integration of Numerical Relativity Waveforms](https://arxiv.org/abs/1006.1632)
- [García-Quirós et al. — Frequency-Domain Gravitational-Wave Modeling](https://arxiv.org/abs/2001.10914)
- [Einstein Telescope Sensitivity Curves](https://apps.et-gw.eu/tds/?r=18213)

