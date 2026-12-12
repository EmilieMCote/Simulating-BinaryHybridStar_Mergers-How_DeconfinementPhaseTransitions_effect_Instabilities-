# Equation-of-State Tables

This directory contains equation-of-state (EOS) input tables
associated with the differentially rotating stellar models
used in the general relativistic hydrodynamic simulations.

These models are used to investigate the influence of quark
deconfinement phase transitions on hydrodynamic instabilities
in neutron star merger remnants.

## Equation-of-State Input Files

The simulation configurations reference several types of
EOS input data:

| Filename convention | Description |
|---|---|
| `EOS.<model>` | Tabulated EOS data used by CookImporter |
| `Ye_beq.<model>` | Electron fraction tables in beta equilibrium |
| `<model>.h5` | Finite-temperature EOS tables in StellarCollapse HDF5 format |

The model identifier corresponds to the equation of state
specified in the associated simulation parameter file.

## Integration with the Einstein Toolkit

The EOS tables are referenced by the simulation parameter
files during initialization and hydrodynamic evolution.

For example, the B145 stellar model uses the following
CookImporter configuration:

```ini
CookImporter::read_eos_table = "yes"
CookImporter::eos_dat_file = "EOS/EOS.B145"
CookImporter::eos_table_lines = 1000
```

## EOS Preparation and Conversion

Equation-of-state preparation involved processing tabulated
nuclear matter data and converting CompOSE tables into the
StellarCollapse format required by the hydrodynamic simulations.

The associated conversion routines, thermodynamic analyses,
unit conversions, and numerical validation notebooks are
documented in the
[EOS Conversion and Validation](../../Converting_EOS_from_CompOSE_to_StellarCollapse/)
directory.

## Data Availability

Selected EOS input tables are provided to document the
simulation configurations used throughout the research project.

Large finite-temperature HDF5 tables are not included in
this repository due to file size limitations.

Full reproduction of the simulations requires the corresponding
EOS tables, stellar equilibrium initial data, and Einstein
Toolkit configurations.

## Resources

- [CompOSE — CompStar Online Supernova Equations of State](https://compose.obspm.fr/)
- [StellarCollapse](https://stellarcollapse.org/)
- [Einstein Toolkit](https://einsteintoolkit.org/)

## Related Research Materials

- [Simulation Configurations](../)
- [EOS Conversion and Validation](../../Converting_EOS_from_CompOSE_to_StellarCollapse/)
- [Stellar Equilibrium Analysis](../../Stellar_Equilibrium_Analysis/)
- [Hydrodynamic Instability Analysis](../../Hydrodynamic_Instability_Analysis/)
