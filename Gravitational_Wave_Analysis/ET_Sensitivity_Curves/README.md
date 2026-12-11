# Einstein Telescope Sensitivity Curves

The gravitational-wave spectral analysis in this repository
uses the projected Einstein Telescope sensitivity curves
developed for the Cost and Benefit Analysis (CoBA) Science Study.

## Data Source

- **Authors:** Stefan Danilishin and Teng Zhang
- **Document:** ET-0304B-22
- **Title:** ET Sensitivity Curves Used for CoBA Science Study
- **Release date:** March 28, 2023
- **Source:** [Official ET Data Release](https://apps.et-gw.eu/tds/?r=18213)

## Download Instructions

Download the following supplementary data files from the
official release and place them in this directory:

- `18213_ET10kmcolumns.txt`
- `18213_ET15kmcolumns.txt`
- `18213_ET20kmcolumns.txt`

## Data Format

Each file contains 3,000 frequency samples spanning
1 Hz to 10 kHz, organized into four columns:

1. Frequency (Hz)
2. High-frequency interferometer noise PSD
3. Low-frequency interferometer noise PSD
4. Combined high- and low-frequency noise PSD

## Licensing

The sensitivity data are not redistributed in this
repository because an explicit redistribution license
has not been identified. Please obtain the original
data directly from the Einstein Telescope Collaboration.
