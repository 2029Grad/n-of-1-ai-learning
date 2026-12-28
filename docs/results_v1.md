# Results v1: N-of-1 Adaptive Learning Simulation

**Status:** Simulation results; not validated on human learners.

## Research question

How many retest problems and sessions does one learner need to detect an effect of an AI-assisted study protocol with 80% statistical power?

This project uses a simulated single learner, adaptive Rasch-model retesting, and experimental schedules that account for learning persisting across sessions.

## 1. Adaptive measurement information

Source: `src/info_bound.py`

Using one million simulated item difficulties from N(0, 2):

- Mean Fisher information: 0.181526
- Maximum possible Rasch item information: 0.25
- Maximum estimation-error reduction: 14.79%
- Equivalent reduction in problems for the same precision: 27.39%

These are theoretical calculations under the specified item-difficulty distribution, not measured improvements in real learners.

## 2. Measurement-ceiling diagnosis

Source: `src/diagnose.py`

The December 26 diagnostic used 200 simulated learners per effect size, 12 randomized blocks, and 20 adaptive retest problems per checkpoint.

| True effect (delta) | Mean final true skill | Mean estimated effect | Estimates >= 3.9 | Final skill above hardest item |
|---:|---:|---:|---:|---:|
| 0.10 | 1.711 | 0.107 | 0.0% | 0.0% |
| 0.50 | 6.100 | 0.251 | 32.2% | 100.0% |
| 1.00 | 11.547 | 0.218 | 68.1% | 100.0% |

**Interpretation:** The original N(0, 1) item pool and bounded ability estimator caused large effects to be underestimated. This supports a measurement-ceiling explanation for the earlier non-monotonic power results.

The subsequent MDE v2 sweep widened the item pool to N(0, 2). This is an improvement to the simulated measurement design, but does not establish that all ceiling effects have been eliminated.

## 3. Null false-positive calibration

Source: `results/nulltest_v2.csv`

Settings: 1,000 simulated learners, 12 blocks, 3 sessions per block, 20 adaptive retest problems, delta = 0, seed 2026.

A false-positive rate between 3.5% and 6.5% is the project's calibration target.

| Schedule | Analysis | False-positive rate | Calibration |
|---|---|---:|---|
| Randomized blocks | levels_ols | 4.5% | Within target |
| Randomized blocks | paired_pairs | 5.1% | Within target |
| Interleaved | trend_ols | 4.7% | Within target |

These results show that at least one analysis method can achieve approximately nominal false-positive control under the tested null simulation.

**Important limitation:** These rates were measured at 12 blocks and 20 retest problems. They do not establish calibration for every block count and retest length in the MDE v2 sweep. In particular, the larger configurations require their own null checks before their power estimates can be treated as fully validated.

## 4. MDE v2 power sweep

Source: `results/mde_v2.csv`

Configuration:

- Seed: 2026
- Simulations attempted per analysis row: 300
- Block length: 3 sessions
- Block counts: 8, 12, 24, 36
- Retest lengths: 20 and 40 problems per checkpoint
- Effect sizes: 0.01, 0.02, 0.03, 0.05, 0.08, 0.10, 0.15, 0.20, 0.30
- Item pool: N(0, 2)
- Measurement: adaptive Rasch retesting
- Schedules: randomized blocks and interleaved

The sweep produced 216 analysis rows.

- Attempted simulations: 64,800
- Valid simulations: 64,794
- Invalid simulations: 6

Power was defined as the proportion of valid simulations with a positive estimated effect and p < 0.05.

### Configurations reaching 80% power

| Schedule | Analysis | Blocks | Retest problems per checkpoint | Effect size | Power |
|---|---|---:|---:|---:|---:|
| Randomized blocks | paired_pairs | 24 | 40 | 0.30 | 92.0% |
| Randomized blocks | paired_pairs | 36 | 20 | 0.30 | 86.7% |
| Randomized blocks | paired_pairs | 36 | 40 | 0.20 | 99.3% |

No other tested configuration reached 80% power.

### Measurement burden

There is one initial checkpoint and one checkpoint after each block.

Total retest problems = retest length × (number of blocks + 1).

| Blocks | Retest length | Total retest problems | Experimental sessions |
|---:|---:|---:|---:|
| 24 | 40 | 1,000 | 72 |
| 36 | 20 | 740 | 108 |
| 36 | 40 | 1,480 | 108 |

The number of sessions is not automatically the number of calendar days. That conversion depends on the actual study schedule.

### Effect-size interpretation

The conversion used in this project is:

Points per 10 sessions = 250 × delta.

Therefore:

- delta = 0.20 corresponds to 50 retest points per 10 sessions.
- delta = 0.30 corresponds to 75 retest points per 10 sessions.

These are model-scale conversions, not percentages or observed test-score gains.

### Non-monotonic power

The sweep found non-monotonic power in multiple schedule/analysis configurations. Some larger tested effects produced lower power than smaller effects.

Consequently, the first observed crossing of 80% should not automatically be treated as a stable minimum detectable effect. The tested effect grid is also relatively coarse.

## 5. What can be concluded

The simulations suggest that randomized-block schedules analyzed with paired block comparisons can achieve high power under some of the tested conditions.

The strongest observed result was 99.3% power with 36 blocks and 40 retest problems per checkpoint at delta = 0.20.

The lowest measurement burden among the configurations that crossed 80% was 740 retest problems across 108 experimental sessions, using 36 blocks and 20 retest problems per checkpoint. Its observed power was 86.7% at delta = 0.30.

These are conditional simulation results. They do not yet establish the number of problems or days required in a real learner.

## 6. Limitations before treating results as final

1. The null calibration was performed at 12 blocks and 20 retest problems, not at every MDE configuration.
2. The paired-pairs method needs additional validation at the larger configurations.
3. Power was non-monotonic in multiple configurations.
4. The MDE effect grid is coarse, so threshold estimates are approximate.
5. The simulator assumes a specified learning, forgetting, and carryover model.
6. No human participants or real learning outcomes are represented.

## 7. Reproducibility files

| Result | Source |
|---|---|
| Learner dynamics | `src/learner.py` |
| Experimental simulation | `src/experiment.py` |
| Adaptive measurement | `src/adaptive.py`, `src/estimate.py` |
| Analysis methods | `src/analyze.py` |
| Null calibration | `src/nulltest.py`, `results/nulltest_v2.csv` |
| MDE v2 sweep | `src/mde_v2.py`, `results/mde_v2.csv` |
| Measurement-ceiling diagnostic | `src/diagnose.py` |
| Information calculation | `src/info_bound.py` |
| Research notes | `LAB_NOTEBOOK.md` |

**Reporting rule:** Treat all power and MDE findings as simulation-based and conditional on the model. Do not present them as experimentally established results for real learners.
