# Hydrodynamic Instability Analysis

This directory contains computational analyses of non-axisymmetric
hydrodynamic instabilities in differentially rotating hybrid stars
representative of binary neutron star merger remnants.

This work was conducted as part of my undergraduate honors thesis
at the University of California, Berkeley, through the Network for
Neutrinos, Nuclear Astrophysics, and Symmetries (N3AS).

**Research mentor:** Dr. Pedro Espino  
**Faculty advisor:** Prof. Wick Haxton

## Research Objectives

The objective of this research is to investigate how quark
deconfinement phase transitions influence the development and
growth of hydrodynamic instabilities in differentially rotating
relativistic stars.

The analysis focuses on:

- Azimuthal density-mode decomposition.
- Development of the one-arm spiral ($m=1$) instability.
- Development of the quadrupolar ($m=2$) instability.
- Comparison of instability growth across hadronic and hybrid
  equations of state.
- Temporal evolution of maximum baryonic rest-mass density
  and minimum lapse.
- Visualization of hydrodynamic quantities.
- Exploration of differentially rotating stellar equilibrium
  configurations.

## Density-Mode Decomposition

Non-axisymmetric hydrodynamic instabilities can be characterized
through an azimuthal decomposition of the conserved rest-mass
density.

On the equatorial plane, the density-mode coefficients are
defined as

$$
C_m(t) =
\int \rho_b W \sqrt{\gamma}
e^{-im\phi}\,dx\,dy,
$$

where:

- $\rho_b$ is the baryonic rest-mass density.
- $W$ is the relativistic Lorentz factor.
- $\gamma$ is the determinant of the spatial metric.
- $\phi$ is the azimuthal angle relative to the stellar
  center of mass.
- $m$ is the azimuthal mode number.

The normalized mode amplitudes are given by

$$
\frac{|C_m(t)|}{C_0(t)}.
$$

Tracking these amplitudes throughout the simulation provides
insight into the growth and relative dominance of different
hydrodynamic instabilities.

## Computational Methodology

The general relativistic hydrodynamic simulations were performed
using the Einstein Toolkit on the Expanse supercomputer at the
San Diego Supercomputer Center (SDSC).

Post-processing methods include:

- Extraction of hydrodynamic and spatial metric data from
  HDF5 simulation outputs.
- Interpolation of simulation data onto uniform grids.
- Calculation of the stellar center of mass.
- Numerical integration of azimuthal density-mode coefficients.
- Normalization and visualization of mode amplitudes.
- Comparison of instability evolution across stellar models.

The notebook includes alternative implementations using
both kuibit and scidata for processing simulation grid data.

## Research Notebooks

[TabulatedHybrid_Density_Decomposition_Archived.ipynb](TabulatedHybrid_Density_Decomposition_Archived.ipynb)

This comprehensive research notebook documents the development
of numerical analysis methods throughout the project.

In addition to density-mode decomposition, it contains:

- Equation-of-state conversion and validation.
- Thermodynamic analysis of hybrid equations of state.
- Differential rotation parameter-space exploration.
- Analysis of stellar equilibrium configurations.
- Hydrodynamic evolution diagnostics.
- Gravitational-wave spectral analysis.

Original scientific calculations and ten research figures
have been preserved.

### Perturbation and Equilibrium Tests

[Perturbation_and_Equilibrium_Tests.ipynb](Perturbation_and_Equilibrium_Tests.ipynb)

This notebook contains supplementary numerical analyses of
stellar equilibrium evolution and the response of differentially
rotating stellar configurations to imposed density perturbations.

The analyses include:

- Comparison of Type B stellar configurations subjected to
  $m=1$ and $m=2$ perturbations.
- Evolution of maximum baryonic density normalized by its
  initial value.
- Comparison of simulation evolution relative to the
  characteristic rotation period.
- Equilibrium evolution of a perturbed Type B configuration.
- Comparison of maximum baryonic density evolution for
  TM1 and B145 stellar models.

These supplementary analyses complement the azimuthal density
mode decomposition and provide additional insight into the
hydrodynamic evolution of the simulated stellar configurations.

Original numerical calculations and simulation figures are
preserved.


## Computational Tools

- Einstein Toolkit
- IllinoisGRMHD
- Carpet
- Python
- Jupyter Notebook
- NumPy
- SciPy
- NumExpr
- h5py
- Matplotlib
- kuibit
- scidata
- SDSC Expanse

## Data Availability and Reproducibility

This notebook is preserved as an archival record of the
computational research process, including exploratory analyses,
alternative numerical implementations, and original scientific
visualizations.

Due to the size of the original HDF5 simulation outputs,
the complete simulation datasets are not included in this
repository.

Filesystem paths have been anonymized for public distribution.
The original scientific calculations and figures have been
retained, but the archived notebook has not been re-executed.

Reproducing the analyses requires access to the corresponding
simulation outputs, supporting modules, and computational
environment.

## Related Research Materials

- [EOS Conversion and Validation](../Converting_EOS_from_CompOSE_to_StellarCollapse/)
- [Gravitational Wave Analysis](../Gravitational_Wave_Analysis/)
- [Research Posters](../Posters/)

## Undergraduate Honors Thesis

*Simulating Differentially Rotating Hybrid Neutron Star Merger
Remnants: How Deconfinement Phase Transitions Affect
Hydrodynamic Instabilities.*
