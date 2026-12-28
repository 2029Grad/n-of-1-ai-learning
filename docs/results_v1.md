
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

Sources:
- `results/nulltest_v2.csv`
- `results/nulltest_v2_blocks24_retest40.csv`
- `results/nulltest_v2_blocks36_retest40.csv`

The calibration target was a false-positive rate between 3.5% and 6.5%, around the nominal 5% significance level.

The 12-block test used 1,000 simulated learners, 3 sessions per block, 20 adaptive retest problems, delta = 0, and seed 2026.

The 24- and 36-block tests used 1,000 simulated learners, 3 sessions per block, 40 adaptive retest problems, and delta = 0.

| Schedule | Analysis | 12 blocks, 20 retests | 24 blocks, 40 retests | 36 blocks, 40 retests |
|---|---|---:|---:|---:|
| Blocked | trend_ols | 0.6% | 0.0% | 0.0% |
| Blocked | levels_ols | 18.9% | 49.2% | 36.2% |
| Blocked | paired_pairs | N/A | N/A | N/A |
| Randomized blocks | trend_ols | 8.6% | 10.8% | 10.0% |
| Randomized blocks | levels_ols | 4.5% | 4.1% | 3.6% |
| Randomized blocks | paired_pairs | 5.1% | 5.2% | 5.3% |
| Interleaved | trend_ols | 4.7% | 6.1% | 4.6% |
| Interleaved | levels_ols | 8.3% | 20.2% | 21.7% |
| Interleaved | paired_pairs | N/A | N/A | N/A |

N/A indicates that an analysis did not produce valid estimates, not a zero false-positive rate.

**Interpretation:** Three design-analysis combinations stayed within the prespecified calibration range across the tested configurations:

- Randomized blocks analyzed with levels OLS.
- Randomized blocks analyzed with paired block comparisons.
- Interleaved schedules analyzed with trend OLS.

Other combinations failed the calibration target or did not produce valid estimates. In particular, blocked schedules analyzed with levels OLS had substantially inflated false-positive rates.

The 12-block calibration used 20 retest problems, while the 24- and 36-block calibrations used 40. These checks support the selected analysis methods at the tested configurations; they do not establish calibration for every possible configuration.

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

### Power at different effect sizes

The following values summarize the best observed power at each effect size across the tested configurations. The best results came from randomized blocks analyzed with paired block comparisons, using 36 blocks and 40 retest problems per checkpoint.

| Effect size (delta) | Best observed power |
|---:|---:|
| 0.08 | 25.0% |
| 0.10 | 40.3% |
| 0.15 | 72.0% |
| 0.20 | 90.0% |
| 0.30 | 99.3% |

These results show that the system had difficulty detecting smaller effects, even with the largest tested measurement burden. Effects of 0.08 to 0.15 did not reach 80% power in the best tested configuration.

The first tested effect size to exceed 80% power was 0.20. Because the effect grid is coarse, this is not an exact minimum detectable effect.

### Configurations reaching 80% power

| Schedule | Analysis | Blocks | Retest problems per checkpoint | Effect size | Power |
|---|---|---:|---:|---:|---:|
| Randomized blocks | paired_pairs | 24 | 40 | 0.30 | 92.0% |
| Randomized blocks | paired_pairs | 36 | 20 | 0.30 | 86.7% |
| Randomized blocks | paired_pairs | 36 | 40 | 0.20 | 90.0% |
| Randomized blocks | paired_pairs | 36 | 40 | 0.30 | 99.3% |

No other tested configuration reached 80% power.

### Measurement burden

There is one initial checkpoint and one checkpoint after each block.

Total retest problems = retest length x (number of blocks + 1).

| Blocks | Retest length | Total retest problems | Experimental sessions |
|---:|---:|---:|---:|
| 24 | 40 | 1,000 | 72 |
| 36 | 20 | 740 | 108 |
| 36 | 40 | 1,480 | 108 |

The number of sessions is not automatically the number of calendar days. That conversion depends on the actual study schedule.

### Effect-size interpretation

Effect sizes are reported directly as changes on the simulator's skill scale per experimental session. They should not be converted into retest-score points or percentages without additional validation.

### Non-monotonic power

The sweep found non-monotonic power in multiple schedule-analysis configurations. Some larger tested effects produced lower power than smaller effects.

Consequently, the first observed crossing of 80% should not automatically be treated as a stable minimum detectable effect. The tested effect grid is also relatively coarse.

## 5. What can be concluded

The simulations suggest that an adaptive N-of-1 testing system can detect sufficiently large effects of an AI-assisted study protocol under some experimental designs.

However, the system did not reliably detect smaller effects. Even in the strongest tested configuration, with 36 blocks and 40 retest problems per checkpoint, observed power was:

- 25.0% for an effect of 0.08.
- 40.3% for an effect of 0.10.
- 72.0% for an effect of 0.15.

The strongest configuration reached 90.0% power at an effect of 0.20 and 99.3% at an effect of 0.30.

That strongest configuration required 108 experimental sessions and 1,480 retest problems. Therefore, the results do not show that the system can efficiently detect modest learning effects. Instead, they identify a substantial measurement and experimental-design challenge for single-learner studies.

The null simulations support three calibrated design-analysis combinations at the tested settings. This makes the power findings more interpretable, but does not establish that the simulator accurately represents human learning.

## 6. Limitations

1. All results are simulated; no human participants or real learning outcomes are represented.
2. The simulator assumes a specified learning, forgetting, and carryover model. Real learners may behave differently.
3. Null calibration was tested at 12 blocks with 20 retest problems and at 24 and 36 blocks with 40 retest problems. Other configurations have not all received matching null checks.
4. Some schedule-analysis combinations had inflated or overly conservative false-positive rates and should not be used for confirmatory conclusions.
5. Power was non-monotonic in multiple configurations.
6. The MDE effect grid is coarse, so the exact 80% power threshold remains unknown.
7. The largest tested configuration requires 1,480 retest problems and 108 experimental sessions, which may be impractical for a real learner.

## 7. Reproducibility files

| Result | Source |
|---|---|
| Learner dynamics | `src/learner.py` |
| Experimental simulation | `src/experiment.py` |
| Adaptive measurement | `src/adaptive.py`, `src/estimate.py` |
| Analysis methods | `src/analyze.py` |
| Null calibration | `src/nulltest.py`, `results/nulltest_v2.csv`, `results/nulltest_v2_blocks24_retest40.csv`, `results/nulltest_v2_blocks36_retest40.csv` |
| MDE v2 sweep | `src/mde_v2.py`, `results/mde_v2.csv` |
| Measurement-ceiling diagnostic | `src/diagnose.py` |
| Information calculation | `src/info_bound.py` |
| Research notes | `LAB_NOTEBOOK.md` |

**Reporting rule:** Treat all power and MDE findings as simulation-based and conditional on the model. Do not present them as experimentally established results for real learners.
