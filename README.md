# Covering arrays for two CT Competition industrial models

Three constrained covering arrays, each smaller than the best result reported in the
CT Competition 2023 (held with a 300-second time limit per run).

| Folder | Model | Strength | Rows | CT Competition 2023 best |
|---|---|---|---|---|
| `ind2_t5` | CommProtocol (IBM; INDUSTRIAL_2) | 5 | 150 | 158 |
| `ind13_t5` | SIENA (INDUSTRIAL_13) | 5 | 414 | 423 |
| `ind2_t6` | CommProtocol (IBM; INDUSTRIAL_2) | 6 | 215 | 235 |

We found no smaller published figure for these models.

**Contents of each folder.**

| File | What it is |
|---|---|
| `best.rows.json` | The rows. Each row gives one value for each parameter, numbered from 0. |
| `run.model` | Strength, parameter count and domain sizes (CASA format). |
| `run.cons` | The constraints (CASA format), translated from the competition's model file. |
| `check_output.txt` | The checker's output for that folder. |

**How to check.** With Python 3 and no installs:

    python3 -I check_ca.py ind2_t5

The checker lists every configuration that satisfies all the constraints, then checks
that no row breaks a constraint and that every t-way combination found in some valid
configuration appears in some row. Expected output:

    ind2_t5   rows 150 distinct 150 violating_rows 0 required_t_tuples 14430 uncovered 0
    ind13_t5  rows 414 distinct 414 violating_rows 0 required_t_tuples 9807 uncovered 0
    ind2_t6   rows 215 distinct 215 violating_rows 0 required_t_tuples 23865 uncovered 0

Verify the files with `shasum -a 256 -c SHA256SUMS`.

**Credit.** Adam Faust, MOBLUEHQ

**Licence.** The arrays and model files are CC BY 4.0; the checker is MIT (see `LICENSE`). Please cite this record or credit "Adam Faust, MOBLUEHQ".
