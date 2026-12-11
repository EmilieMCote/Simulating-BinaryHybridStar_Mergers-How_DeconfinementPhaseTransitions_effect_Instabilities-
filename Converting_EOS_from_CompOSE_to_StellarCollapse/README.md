# CompOSE Thermodynamic Parameters

Reference table of thermodynamic quantities used in the
conversion of CompOSE equation-of-state tables to
StellarCollapse format.

## Thermodynamic Quantities

| Index | Physical quantity | Symbol | Units |
|---:|---|---|---|
| 1 | Pressure | $p$ | $\mathrm{MeV\,fm^{-3}}$ |
| 2 | Entropy per baryon | $S$ | Dimensionless |
| 3 | Shifted baryon chemical potential | $\mu_b-m_n$ | $\mathrm{MeV}$ |
| 4 | Charge chemical potential | $\mu_q$ | $\mathrm{MeV}$ |
| 5 | Lepton chemical potential | $\mu_l$ | $\mathrm{MeV}$ |
| 6 | Scaled free energy per baryon | $F/m_n-1$ | Dimensionless |
| 7 | Scaled internal energy per baryon | $E/m_n-1$ | Dimensionless |
| 8 | Scaled enthalpy energy per baryon | $H/m_n-1$ | Dimensionless |
| 9 | Scaled free enthalpy per baryon | $G/m_n-1$ | Dimensionless |
| 10 | Pressure derivative | $\left.\frac{\partial p}{\partial n_b}\right|_E$ | $\mathrm{MeV}$ |
| 11 | Pressure derivative | $\left.\frac{\partial p}{\partial E}\right|_{n_b}$ | $\mathrm{fm^{-3}}$ |
| 12 | Squared speed of sound | $c_s^2$ | Dimensionless |
| 13 | Specific heat capacity at constant volume | $c_V$ | Dimensionless |
| 14 | Specific heat capacity at constant pressure | $c_p$ | Dimensionless |
| 15 | Adiabatic index | $\Gamma$ | Dimensionless |

## Compilation Notes

Before compiling the CompOSE Fortran conversion code,
source the environment configuration:

```bash
source sourceme
make
```

The original compilation environment used Anaconda
paths for HDF5 dependencies.

## References

- [CompOSE](https://compose.obspm.fr/)
- [StellarCollapse](https://stellarcollapse.org/)
