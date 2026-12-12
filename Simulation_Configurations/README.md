# Simulation Configurations

This directory contains Einstein Toolkit parameter files (`.par`)
used to configure general relativistic hydrodynamic simulations
of differentially rotating hybrid stars representative of binary
neutron star merger remnants.

This work was conducted as part of my undergraduate honors thesis
at the University of California, Berkeley, through the Network for
Neutrinos, Nuclear Astrophysics, and Symmetries (N3AS).

**Research mentor:** Dr. Pedro Espino  
**Faculty advisor:** Prof. Wick Haxton

## Simulation Objectives

The simulations investigate the influence of quark deconfinement
phase transitions on the development and growth of non-axisymmetric
hydrodynamic instabilities in differentially rotating relativistic
stars.

Different stellar configurations and equations of state are used
to explore the relationship between stellar structure, differential
rotation, phase transitions, and hydrodynamic stability.

## Parameter File Naming Convention

The parameter filenames identify the equation of state and
equilibrium properties of the corresponding stellar model.

For example:

`B145_e0.200_rp0.350_A1.200.par`

| Parameter | Description |
|---|---|
| `B145` | Equation-of-state identifier |
| `e0.200` | Maximum energy density parameter |
| `rp0.350` | Polar-to-equatorial radius ratio |
| `A1.200` | Differential rotation parameter |

These parameters distinguish stellar equilibrium configurations
used to investigate the stability of differentially rotating stars.

## Simulation Configuration

The parameter files document the numerical setup of the simulations,
including configurations for:

- Einstein Toolkit thorn activation.
- General relativistic hydrodynamic evolution.
- Tabulated equations of state.
- Differentially rotating stellar equilibrium initial data.
- Adaptive mesh refinement.
- Azimuthal density perturbations.
- Gravitational-wave extraction.
- Apparent horizon detection.
- Hydrodynamic volume integrals.
- Outflow and ejecta diagnostics.
- Simulation checkpointing and recovery.
- Numerical output frequency and data formats.

## Azimuthal Density Perturbations

Selected stellar models are initialized with azimuthal density
perturbations to investigate the development of non-axisymmetric
hydrodynamic instabilities.

For example, an $m=1$ perturbation is configured through the
CookImporter thorn using:

```ini
CookImporter::m_perturb = 1
CookImporter::amplitude_perturb = 0.005
CookImporter::perturb_on = "yes"
```

The subsequent evolution of the density modes is analyzed to
characterize the growth and relative dominance of hydrodynamic
instabilities.

The parameter files document the configuration of the perturbations,
rather than their underlying source-code implementation.

## Required Input Data

Depending on the stellar model, simulation execution requires
additional input files, including:

- Tabulated equation-of-state data.
- Beta-equilibrium electron fraction tables.
- Finite-temperature HDF5 equation-of-state tables.
- Differentially rotating stellar equilibrium initial data.

The parameter files retain references to these inputs, although
not all original datasets are distributed with this repository.

## Computational Environment

The simulations were performed using:

- [Einstein Toolkit](https://einsteintoolkit.org/)
- [Cactus Computational Framework](https://www.cactuscode.org/)
- IllinoisGRMHD
- Carpet adaptive mesh refinement
- CookImporter
- HDF5
- Linux
- SDSC Expanse supercomputer
- [NSF ACCESS](https://access-ci.org/)

## Reproducibility

The parameter files are preserved as archival records of the
numerical configurations used during the research project.

Full reproduction of the simulations requires the corresponding
initial data, equation-of-state tables, Einstein Toolkit version,
thorn implementations, and high-performance computing environment.

The complete simulation datasets are not included in this
repository due to their size.

## Related Research Materials

- [EOS Conversion and Validation](../Converting_EOS_from_CompOSE_to_StellarCollapse/)
- [Stellar Equilibrium Analysis](../Stellar_Equilibrium_Analysis/)
- [Hydrodynamic Instability Analysis](../Hydrodynamic_Instability_Analysis/)
- [Gravitational Wave Analysis](../Gravitational_Wave_Analysis/)
- [Research Posters](../Posters/)

## Undergraduate Honors Thesis

*Simulating Differentially Rotating Hybrid Neutron Star Merger
Remnants: How Deconfinement Phase Transitions Affect
Hydrodynamic Instabilities.*
