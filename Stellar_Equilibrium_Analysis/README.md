# Stellar Equilibrium Analysis

This directory contains computational analyses of the equilibrium
properties of differentially rotating relativistic stellar models
representative of binary neutron star merger remnants.

This work was conducted as part of my undergraduate honors thesis
at the University of California, Berkeley, through the Network for
Neutrinos, Nuclear Astrophysics, and Symmetries (N3AS).

**Research mentor:** Dr. Pedro Espino  
**Faculty advisor:** Prof. Wick Haxton

## Research Objectives

The analysis characterizes the physical properties of stellar
equilibrium configurations constructed using different nuclear
equations of state.

These properties provide a basis for investigating the relationship
between stellar structure, differential rotation, quark deconfinement
phase transitions, and the development of non-axisymmetric
hydrodynamic instabilities.

## Equations of State

The notebook examines stellar configurations associated with
the following equations of state:

- TM1
- B145
- BBKF1.3
- BBKF1.8

## Stellar Model Properties

Selected physical quantities are extracted from the equilibrium
model data files (`model_properties.dat`).

| Physical quantity | Symbol |
|---|---|
| Gravitational mass | $M$ |
| Inverse differential rotation parameter | $A^{-1}$ |
| Polar-to-equatorial radius ratio | $r_p/r_e$ |
| Mass-shedding parameter | $\hat{\beta}$ |
| Rotational kinetic-to-binding energy ratio | $T/\lvert W\rvert$ |
| Maximum energy density | $\epsilon_{\max}$ |

These quantities characterize the mass, geometry, rotation,
and compact matter properties of the equilibrium configurations
used in the broader hydrodynamic instability study.

The rotational kinetic-to-binding energy ratio is of particular
interest when investigating the development of non-axisymmetric
fluid instabilities.

## Analysis Notebook

[Stellar_Model_Properties_Analysis.ipynb](Stellar_Model_Properties_Analysis.ipynb)

The notebook contains:

- Extraction of stellar equilibrium properties from numerical
  model data files.
- Selection of physically relevant model parameters.
- Comparison of stellar configurations across different
  equations of state.
- Original numerical results.
- Reference notes describing the equilibrium model parameters.

## Computational Tools

- Python
- NumPy
- Jupyter Notebook

## Data Availability and Reproducibility

The notebook is preserved as an archival record of the stellar
equilibrium analysis performed during the research project.

Original numerical calculations and saved results have been
retained. Personal filesystem paths have been replaced with
relative paths for public distribution.

Full execution requires access to the original stellar equilibrium
model data files. The archived notebook has not been re-executed.

## Related Research Materials

- [EOS Conversion and Validation](../Converting_EOS_from_CompOSE_to_StellarCollapse/)
- [Simulation Configurations](../Simulation_Configurations/)
- [Hydrodynamic Instability Analysis](../Hydrodynamic_Instability_Analysis/)
- [Gravitational Wave Analysis](../Gravitational_Wave_Analysis/)
- [Research Posters](../Posters/)

## Undergraduate Honors Thesis

*Simulating Differentially Rotating Hybrid Neutron Star Merger
Remnants: How Deconfinement Phase Transitions Affect
Hydrodynamic Instabilities.*
