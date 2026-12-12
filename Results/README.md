# Research Results and Simulation Visualizations

This directory contains scientific figures, numerical results,
and simulation animations generated throughout my undergraduate
honors thesis research at the University of California, Berkeley,
through the Network for Neutrinos, Nuclear Astrophysics, and
Symmetries (N3AS).

**Research mentor:** Dr. Pedro Espino  
**Faculty advisor:** Prof. Wick Haxton

The research investigates how quark deconfinement phase transitions
influence hydrodynamic instabilities and gravitational-wave signatures
in differentially rotating hybrid stars representative of binary
neutron star merger remnants.

## 1. Hydrodynamic Evolution

### Comparison of Hadronic and Hybrid Stellar Models

The following animations illustrate the evolution of corresponding
stellar configurations constructed using the TM1 and B145 equations
of state.

| TM1 — Hadronic EOS | B145 — Hybrid EOS |
|---|---|
| ![TM1 simulation](TM1_e0.200_rp0.150_A0.800_firstPert_quick.gif) | ![B145 simulation](B145_e0.200_rp0.150_A0.800quick.gif) |

### Density Evolution and Fluid Structure

![Density map](TM1-350_Density_Map.png)

Additional visualizations:

- [B145 and TM1 density and pressure comparison](Density_plot_andP_for_B145andTM1_1200.png)
- [TM1 fluid vortices](TM1_e0.200_rp0.150_A1.200_vortices.jpg)
- [TM1 final configuration](TM1_e0.200_rp0.150_A1.200_final.jpg)
- [Explosive model density evolution](Explosive_Model_rho_b.gif)
- [Additional simulation visualization](Latest_model_sim.png)

## 2. Hydrodynamic Instabilities and Numerical Diagnostics

The development of non-axisymmetric hydrodynamic instabilities
is investigated through perturbation tests, fluid evolution,
and numerical diagnostics.

![Perturbation tests](Purturbation_tests_m1_m2.png)

Additional figures:

- [Minimum lapse evolution](Alps_plot.png)
- [Rest-mass evolution](restmass_plot.png)
- [BBKF1.3 model drift](Drift_BBKF1.3_TC_e1.225_q1.png)
- [BBKF1.3 evolution diagnostics](BBKF_1.3_plots_Tmin.pdf)
- [BBKF1.7 evolution diagnostics](BBKF_1.7_plots_minT.pdf)
- [BBKF1.9 evolution diagnostics](BBKF_1.9_plots_minT.pdf)

The corresponding computational methods are documented in the
[Hydrodynamic Instability Analysis](../Hydrodynamic_Instability_Analysis/)
directory.

## 3. Gravitational-Wave Analysis

Gravitational-wave multipoles and frequency spectra are analyzed
to investigate the influence of deconfinement phase transitions
on gravitational radiation produced by non-axisymmetric
hydrodynamic instabilities.

### Gravitational-Wave Multipoles

![Gravitational-wave multipoles](GW_Psi4_4rows.png)

### Gravitational-Wave Spectra

![Gravitational-wave spectra](GW_Spectra_2col.png)

Additional frequency-domain analyses:

- [Gravitational-wave frequency branch comparison](GW_frequency_branch_comparison.pdf)
- [Gravitational-wave spectra and Einstein Telescope sensitivity](GW_spectra_ET.pdf)

The corresponding analysis notebooks are available in the
[Gravitational Wave Analysis](../Gravitational_Wave_Analysis/)
directory.

## 4. Equation-of-State Analysis and Validation

Thermodynamic comparisons and numerical validation were performed
as part of the preparation of tabulated nuclear equations of state
for general relativistic hydrodynamic simulations.

![Equation-of-state comparison](EOS_plot.png)

Additional results:

- [LS220 equation-of-state validation](LS_220_pos_cs2_all.pdf)

The associated conversion and validation routines are available in
the [EOS Conversion and Validation](../Converting_EOS_from_CompOSE_to_StellarCollapse/)
directory.

## 5. Stellar Equilibrium Configurations

The equilibrium properties of differentially rotating stellar
models are explored to investigate the relationship between
stellar structure, differential rotation, and hydrodynamic
stability.

![Stellar equilibrium solution space](Solution_Space_4_Gamma2_polytrope.png)

Additional figures:

- [Stellar model configurations](Presentation_Models.png)
- [Stellar model properties](model_table.png)
- [Polytropic and TM1 model comparison](Gamma_2_polytrope_typeB_TM1_350A1.200.png)

The associated numerical analyses and simulation configurations
are available in:

- [Stellar Equilibrium Analysis](../Stellar_Equilibrium_Analysis/)
- [Simulation Configurations](../Simulation_Configurations/)

## Computational Environment

The general relativistic hydrodynamic simulations were performed
using the Einstein Toolkit on the Expanse supercomputer at the
San Diego Supercomputer Center (SDSC), with computational resources
provided through NSF ACCESS.

Scientific post-processing and visualizations were performed
using Python, Jupyter Notebook, NumPy, SciPy, Matplotlib,
kuibit, and scidata.

## Research Archive

This directory preserves scientific visualizations generated
throughout the research project, including exploratory analyses,
numerical validation tests, simulation animations, and figures
prepared for research presentations and the undergraduate
honors thesis.

The original high-resolution simulation outputs are not included
in this repository due to their size.

Additional research presentations are available in the
[Posters](../Posters/) directory.

## Undergraduate Honors Thesis

*Simulating Differentially Rotating Hybrid Neutron Star Merger
Remnants: How Deconfinement Phase Transitions Affect
Hydrodynamic Instabilities.*
