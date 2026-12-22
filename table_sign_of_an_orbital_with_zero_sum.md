| molecule | MPI ranks | orbital | weighted sum | its largest coefficient | its largest response coefficient | sign | largest error (ppm), current_CP2K_master | iterations (reference / restarted), current_CP2K_master | largest error (ppm), first_commit | iterations (reference / restarted), first_commit | largest error (ppm), pull_request | iterations (reference / restarted), pull_request |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H2O | 1 | 3 | -4.7e-09 | 0.42 | 0.06 | same sign | 0.0001 | 207 / 6 | 0.0001 | 207 / 6 | 0.0001 | 207 / 6 |
| H2O | 1 | 3 | -4.7e-09 | 0.42 | 0.06 | changed sign | **19.5698** | 207 / 55 | **19.5698** | 207 / 55 | 0.0108 | 207 / 204 |
| H2O | 2 | 3 | -4.7e-09 | 0.42 | 0.06 | same sign | 0.0001 | 207 / 6 | 0.0001 | 207 / 6 | 0.0001 | 207 / 6 |
| H2O | 2 | 3 | -4.7e-09 | 0.42 | 0.06 | changed sign | **19.5698** | 207 / 55 | **19.5698** | 207 / 55 | 0.0108 | 207 / 204 |
| H2O | 4 | 3 | -4.6e-09 | 0.42 | 0.06 | same sign | 0.0000 | 208 / 6 | 0.0000 | 208 / 6 | 0.0000 | 208 / 6 |
| H2O | 4 | 3 | -4.6e-09 | 0.42 | 0.06 | changed sign | **19.5685** | 208 / 55 | **19.5685** | 208 / 55 | 0.0054 | 208 / 204 |
| NH3 | 1 | 4 | 4.9e-10 | 0.38 | 0.08 | same sign | 0.0000 | 195 / 6 | 0.0000 | 195 / 6 | 0.0000 | 195 / 6 |
| NH3 | 1 | 4 | 4.9e-10 | 0.38 | 0.08 | changed sign | **6.0832** | 195 / 52 | **6.0832** | 195 / 52 | 0.0035 | 195 / 193 |
| NH3 | 2 | 4 | -4.9e-10 | 0.38 | 0.08 | same sign | 0.0000 | 195 / 6 | 0.0000 | 195 / 6 | 0.0000 | 195 / 6 |
| NH3 | 2 | 4 | -4.9e-10 | 0.38 | 0.08 | changed sign | **6.0832** | 195 / 52 | **6.0832** | 195 / 52 | 0.0035 | 195 / 193 |
| NH3 | 4 | 4 | -5.0e-10 | 0.38 | 0.08 | same sign | 0.0000 | 195 / 6 | 0.0000 | 195 / 6 | 0.0000 | 195 / 6 |
| NH3 | 4 | 4 | -5.0e-10 | 0.38 | 0.08 | changed sign | **6.0832** | 195 / 52 | **6.0832** | 195 / 52 | 0.0035 | 195 / 193 |
| CH2O | 1 | 6 | -4.6e-09 | 0.40 | 0.08 | same sign | 0.0016 | 480 / 6 | 0.0016 | 480 / 6 | 0.0016 | 480 / 6 |
| CH2O | 1 | 6 | -4.6e-09 | 0.40 | 0.08 | changed sign | **16.9346** | 480 / 87 | **16.9346** | 480 / 87 | 0.0097 | 480 / 470 |
| CH2O | 2 | 6 | -4.6e-09 | 0.40 | 0.08 | same sign | 0.0016 | 480 / 6 | 0.0016 | 480 / 6 | 0.0016 | 480 / 6 |
| CH2O | 2 | 6 | -4.6e-09 | 0.40 | 0.08 | changed sign | **16.9346** | 480 / 87 | **16.9346** | 480 / 87 | 0.0097 | 480 / 470 |
| CH2O | 4 | 6 | -4.6e-09 | 0.40 | 0.08 | same sign | 0.0061 | 403 / 6 | 0.0061 | 403 / 6 | 0.0061 | 403 / 6 |
| CH2O | 4 | 6 | -4.6e-09 | 0.40 | 0.08 | changed sign | **16.9269** | 403 / 73 | **16.9269** | 403 / 73 | 0.0129 | 403 / 394 |

current_CP2K_master: wrong in 9 of 18 cases

first_commit: wrong in 9 of 18 cases

pull_request: wrong in 0 of 18 cases

