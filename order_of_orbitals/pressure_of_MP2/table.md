Pressure (1/3 trace of the stress, bar) and iterations of the solver for the two regtests `H2O_dh_stress` (one H2O; the first SOS-MP2, the second RPA, both with low scaling, `EPS_SCF 1.0E-8`) at different `EPS_CONV` of `&CPHF`.

| regtest | EPS_CONV | current CP2K master: pressure | iterations | preconditioner: pressure | iterations |
|---|---|---|---|---|---|
| regtest-ri-laplace-mp2-cubic-2 | 1.0E-4 | -97708.92 | 3 | -97626.06 | 3 |
| regtest-ri-laplace-mp2-cubic-2 | 1.0E-5 | -97708.92 | 3 | -97626.06 | 3 |
| regtest-ri-laplace-mp2-cubic-2 | 1.0E-6 | -97612.37 | 4 | -97592.97 | 4 |
| regtest-ri-laplace-mp2-cubic-2 | 1.0E-7 | -97595.64 | 5 | -97592.97 | 4 |
| regtest-ri-laplace-mp2-cubic-2 | 1.0E-8 | -97587.18 | 6 | -97591.97 | 5 |
| regtest-ri-laplace-mp2-cubic-2 | 1.0E-10 | -97589.44 | 7 | -97589.56 | 7 |
| regtest-rpa-cubic-scaling-2 | 1.0E-4 | 242394.13 | 2 | 242460.63 | 2 |
| regtest-rpa-cubic-scaling-2 | 1.0E-5 | 241907.46 | 3 | 241967.12 | 3 |
| regtest-rpa-cubic-scaling-2 | 1.0E-6 | 241954.66 | 4 | 241974.39 | 4 |
| regtest-rpa-cubic-scaling-2 | 1.0E-7 | 241951.78 | 5 | 241974.39 | 4 |
| regtest-rpa-cubic-scaling-2 | 1.0E-8 | 241966.27 | 6 | 241962.02 | 5 |
| regtest-rpa-cubic-scaling-2 | 1.0E-10 | 241965.34 | 8 | 241965.23 | 7 |
