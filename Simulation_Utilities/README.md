# Simulation Utilities

This directory contains supplementary computational utilities
developed to support the numerical analysis of differentially
rotating relativistic stellar models during my undergraduate
honors thesis research at the University of California, Berkeley.

## Simulation Time Conversions

[Simulation_Time_Conversions.ipynb](Simulation_Time_Conversions.ipynb)

The Einstein Toolkit simulations employ geometrized units.
This notebook converts recorded simulation times into
physical units for interpreting the temporal evolution
of stellar models and comparing simulation durations.

The notebook includes:

- Initialization of geometrized units using a solar-mass scale.
- Conversion factors for time in milliseconds and distance
  in kilometers.
- Conversion of recorded simulation times into milliseconds.
- Reference notes identifying individual stellar configurations.
- Original numerical calculations and results.

The unit conversions are performed using the `unitconv`
module of the `kuibit` Python package.

## Computational Tools

- Python
- Jupyter Notebook
- [kuibit](https://github.com/Sbozzolo/kuibit)

## Related Research Materials

- [Simulation Configurations](../Simulation_Configurations/)
- [Stellar Equilibrium Analysis](../Stellar_Equilibrium_Analysis/)
- [Hydrodynamic Instability Analysis](../Hydrodynamic_Instability_Analysis/)
- [Gravitational Wave Analysis](../Gravitational_Wave_Analysis/)
- [Research Results and Visualizations](../Results/)

## Undergraduate Honors Thesis

*Simulating Differentially Rotating Hybrid Neutron Star Merger
Remnants: How Deconfinement Phase Transitions Affect
Hydrodynamic Instabilities.*

**Research mentor:** Dr. Pedro Espino  
**Faculty advisor:** Prof. Wick Haxton
