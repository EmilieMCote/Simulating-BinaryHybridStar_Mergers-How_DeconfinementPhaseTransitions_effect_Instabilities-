# Gravitational Wave Analysis

This directory contains the gravitational-wave analysis performed as part of my undergraduate honors thesis at the University of California, Berkeley, through the Network for Neutrinos, Nuclear Astrophysics, and Symmetries (N3AS).

**Research mentor:** Dr. Pedro Espino  
**Faculty advisor:** Prof. Wick Haxton

## Research Objectives

The objective of this analysis is to investigate how quark deconfinement phase transitions influence the gravitational-wave signatures of differentially rotating hybrid stars representative of binary neutron star merger remnants.

General relativistic hydrodynamic simulations were performed using the Einstein Toolkit on the Expanse supercomputer at the San Diego Supercomputer Center (SDSC).

The analysis focuses on:

- Gravitational-wave multipole decomposition.
- Identification of gravitational-wave signatures associated with non-axisymmetric hydrodynamic instabilities.
- Comparison of gravitational-wave spectra between purely hadronic and hybrid stellar models.
- Identification and comparison of dominant spectral frequencies.
- Investigation of the relative contributions of the $(\ell,m)=(2,1)$ and $(2,2)$ modes.
- Comparison of gravitational-wave spectra with the projected sensitivity of the Einstein Telescope (ET).

## Theoretical Background

Gravitational radiation is extracted from the simulations using the Newman-Penrose scalar $\Psi_4$, which is related to the gravitational-wave strain polarizations by

$$
\Psi_4 = \ddot{h}_+ - i\ddot{h}_{\times}.
$$

The scalar can be decomposed into spin-weighted spherical harmonics:

$$
\Psi_4(t,r,\theta,\phi) =
\sum_{\ell,m}
\Psi_4^{\ell m}(t,r)\,
{}_{-2}Y_{\ell m}(\theta,\phi).
$$

The individual multipoles provide information about the non-axisymmetric dynamics of the stellar remnant. In particular, the $(\ell,m)=(2,1)$ and $(2,2)$ modes are of interest when investigating the development of one-arm spiral and quadrupolar fluid instabilities.

Frequency-domain analysis is used to investigate how deconfinement phase transitions affect the characteristic frequencies and relative amplitudes of these modes.

## Analysis Notebooks

| Notebook | Description |
|---|---|
| [Gravitational_Wave_Psi_Analysis.ipynb](Gravitational_Wave_Psi_Analysis.ipynb) | Analysis and visualization of gravitational-wave multipoles extracted from the simulations. |
| [GW_Spectra_notebook.ipynb](GW_Spectra_notebook.ipynb) | Frequency-domain analysis of gravitational-wave signals and comparison of spectral features across stellar models. |
| [ET_Spectra_Comparison.ipynb](ET_Spectra_Comparison.ipynb) | Comparison of gravitational-wave spectra with projected Einstein Telescope sensitivity curves. |

## Einstein Telescope Sensitivity

The gravitational-wave spectra are compared with projected sensitivity curves for the Einstein Telescope, a proposed third-generation gravitational-wave observatory.

This comparison provides context for assessing the potential observability of gravitational-wave signatures associated with deconfinement phase transitions in neutron star merger remnants.

Reference technical document: ET-0304B-22, *ET Sensitivity Curves Used for CoBA*.

## Computational Tools

- Einstein Toolkit
- Python
- Jupyter Notebook
- NumPy
- SciPy
- Matplotlib
- kuibit
- SDSC Expanse

## Data Availability

Due to the size of the original simulation outputs, the complete HDF5 datasets are not included in this repository. The analysis notebooks and retained outputs document the computational methodology and resulting gravitational-wave analysis.

Full execution of the notebooks may require access to the original Einstein Toolkit simulation data and modification of local file paths.

## Research Context

This analysis forms part of my undergraduate honors thesis:

*Simulating Differentially Rotating Hybrid Neutron Star Merger Remnants: How Deconfinement Phase Transitions Affect Hydrodynamic Instabilities.*

Additional research materials, including equation-of-state conversion code, simulation visualizations, and research posters, are available in the [main project repository](../README.md).
