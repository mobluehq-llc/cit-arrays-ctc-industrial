# Covering arrays for three CT Competition industrial models

Seven constrained covering arrays, each smaller than the best result reported in the
CT Competition 2023 (held with a 300-second time limit per run).

| Folder | Model | Strength | Rows | CT Competition 2023 best |
|---|---|---|---|---|
| `ind2_t3` | CommProtocol (IBM; INDUSTRIAL_2) | 3 | 41 | 45 |
| `ind2_t4` | CommProtocol (IBM; INDUSTRIAL_2) | 4 | 83 | 97 |
| `ind2_t5` | CommProtocol (IBM; INDUSTRIAL_2) | 5 | 150 | 158 |
| `ind13_t5` | SIENA (INDUSTRIAL_13) | 5 | 414 | 423 |
| `ind2_t6` | CommProtocol (IBM; INDUSTRIAL_2) | 6 | 215 | 235 |
| `ind14_t3` | Healthcare4 (INDUSTRIAL_14) | 3 | 238 | 294 |
| `ind14_t4` | Healthcare4 (INDUSTRIAL_14) | 4 | 1,295 | 1,632 |

We found no smaller published figure for the INDUSTRIAL_2 and INDUSTRIAL_13 arrays. For INDUSTRIAL_14 we compared only against the CT Competition 2023 results.

**Contents of each folder.**

| File | What it is |
|---|---|
| `best.rows.json` | The rows. Each row gives one value for each parameter, numbered from 0. |
| `run.model` | Strength, parameter count and domain sizes (CASA format). |
| `run.cons` | The constraints (CASA format), translated from the competition's model file. |
| `check_output.txt` | The checker's output for that folder. |

`ind14_t4` uses the same model as `ind14_t3`, so it holds only the rows and the checker's output.

**How to check.** With Python 3 and no installs:

    python3 -I check_ca.py ind2_t5

The checker lists every configuration that satisfies all the constraints, then checks
that no row breaks a constraint and that every t-way combination found in some valid
configuration appears in some row. Expected output:

    ind2_t3   rows 41 distinct 41 violating_rows 0 required_t_tuples 1650 uncovered 0
    ind2_t4   rows 83 distinct 83 violating_rows 0 required_t_tuples 5978 uncovered 0
    ind2_t5   rows 150 distinct 150 violating_rows 0 required_t_tuples 14430 uncovered 0
    ind13_t5  rows 414 distinct 414 violating_rows 0 required_t_tuples 9807 uncovered 0
    ind2_t6   rows 215 distinct 215 violating_rows 0 required_t_tuples 23865 uncovered 0

`ind14_t3` has 35 parameters, too many to list every configuration, so check it with
`check_ca_large.py`, which tests each combination exactly by a backtracking search:

    python3 -I check_ca_large.py ind14_t3
    ind14_t3  rows 238 distinct 238 violating_rows 0 required_t_tuples 191398 uncovered 0

`ind14_t4` takes its model from the `ind14_t3` folder, with strength 4 (about half a minute):

    python3 -I check_ca_large.py ind14_t4 ind14_t3 4
    ind14_t4  rows 1295 distinct 1295 violating_rows 0 required_t_tuples 4625149 uncovered 0

Version 1.1 adds `ind2_t3` and `ind2_t4`. Version 1.2 adds `ind14_t3`, found with AL, the automated learning software developed by MOBLUEHQ, using stock solvers. Version 1.3 corrects the comparison sentence above. Version 1.4 replaces `ind14_t3` with a smaller array (251 rows, down from 255). Version 1.5 replaces it again (248 rows). Version 1.6 replaces it again (246 rows). Version 1.7 adds `ind14_t4` (1,584 rows), found with AL; it is smaller than the 1,632 reported in the CT Competition 2023 results, is not proven smallest, and we have not searched later papers. Version 1.8 replaces `ind14_t4` with a smaller array (1,583 rows, down from 1,584). Version 1.9 replaces both `ind14_t3` (238 rows, down from 246) and `ind14_t4` (1,295 rows, down from 1,583). Each was improved from our own earlier array, using processes developed for AL.

Verify the files with `shasum -a 256 -c SHA256SUMS`.

**Credit.** Adam Faust, MOBLUEHQ, Inc.

**Licence.** The arrays and model files are CC BY 4.0; the checker is MIT (see `LICENSE`). Please cite this record or credit "Adam Faust, MOBLUEHQ".
