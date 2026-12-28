# N-of-1 AI Learning: Adaptive Measurement for One Learner

A simulation research project investigating how to measure whether AI-assisted studying changes one learner's durable skill, and how many problems and sessions are needed to detect that change.

> **Status: simulation and validation phase.** No human data has been collected. Any personal pilot will begin only after the required school research approval.

## Research Question

For one learner, how many problems and days does it take to detect whether an AI-assisted study protocol changes durable skill, when learning cannot be undone?

Traditional studies often estimate average effects across groups. This project focuses on the measurement problem for one learner. Learning persists between sessions, so switching study methods does not erase what was learned under the previous method.

## What Is Built

1. **Single-learner simulator** (`src/learner.py`): models baseline learning, forgetting, protocol effects, and carryover from previous sessions.
2. **Experimental schedules** (`src/schedules.py`): generates blocked, randomized-block, and interleaved protocol schedules.
3. **Experiment engine** (`src/experiment.py`): simulates a learner's trajectory and measures skill at retest checkpoints.
4. **Skill estimation and adaptive retesting** (`src/estimate.py`, `src/adaptive.py`): estimates ability using a Rasch model and selects questions based on the current estimate.
5. **Analysis methods** (`src/analyze.py`): implements statistical comparisons and estimation methods, including trend-adjusted OLS and paired block comparisons.
6. **Null calibration** (`src/nulltest.py`): checks whether analysis methods produce false positives when the true treatment effect is zero.
7. **MDE v2 power analysis** (`src/mde_v2.py`): evaluates detection rates across schedules, effect sizes, block counts, and retest lengths.
8. **Measurement-ceiling diagnosis** (`src/diagnose.py`): investigates why large simulated effects were being underestimated.
9. **Information bound** (`src/info_bound.py`): calculates the theoretical information available from the specified distribution of item difficulties.
10. **Simulator plots** (`src/plot_lam.py`, `src/plot_carry.py`): visualize the effects of learning-curve decay and protocol carryover.

## Findings So Far

### Adaptive measurement information

The information calculation gives an average item information of approximately 0.1815, compared with the Rasch maximum of 0.25. Under the specified assumptions, this corresponds to a maximum estimation-error reduction of approximately 14.8%, or approximately 27.4% fewer problems for equivalent measurement precision.

This is a theoretical benchmark, not an observed improvement in real learners.

### Measurement ceiling

An earlier diagnostic identified a measurement-ceiling artifact. At large treatment effects, simulated learners could exceed the difficulty range of the original item bank and the estimator's bounded ability range, causing effects to be underestimated.

The MDE v2 sweep widened the simulated item pool to N(0, 2). This improved the measurement design, although it does not prove that every ceiling effect has been eliminated.

### False-positive calibration

The null tests use 1,000 simulated learners per schedule and a target false-positive rate of 3.5–6.5%, around the nominal 5% significance level.

Three design-analysis combinations passed calibration at the tested configurations:

- Randomized blocks + levels OLS
- Randomized blocks + paired block comparisons
- Interleaved schedules + trend OLS

Calibration was checked at:
- 12 blocks with 20 retest problems per checkpoint.
- 24 blocks with 40 retest problems per checkpoint.
- 36 blocks with 40 retest problems per checkpoint.

Other combinations showed inflated or overly conservative false-positive rates and should not be used for confirmatory conclusions.

### MDE v2 power analysis

The MDE v2 sweep evaluated 216 analysis configurations across schedules, effect sizes, block counts, and retest lengths.

The best observed power at selected effect sizes was:

| Effect size (delta) | Best observed power |
|---:|---:|
| 0.08 | 25.0% |
| 0.10 | 40.3% |
| 0.15 | 72.0% |
| 0.20 | 90.0% |
| 0.30 | 99.3% |

The strongest tested configuration used randomized blocks, paired block comparisons, 36 blocks, and 40 retest problems per checkpoint. It required 108 experimental sessions and 1,480 retest problems.

**Main finding:** The simulated system detects sufficiently large effects, but has limited power for smaller effects, even at substantial measurement burdens. These results are conditional on the simulator and are not evidence of equivalent performance in real learners.

See [`docs/results_v1.md`](docs/results_v1.md) for the detailed results, calibration tables, and limitations.

## Reproducing the Project

Run all commands from the repository root.

### Install dependencies

```powershell
py -m pip install -r requirements.txt
```

### Run the simulator

```powershell
py src/simulate.py
```

### Reproduce the information calculation

```powershell
py src/info_bound.py
```

### Run the null calibration

```powershell
py src/nulltest.py
```

The default null test uses the script's default settings. To test specific configurations:

```powershell
py src/nulltest.py --blocks 24 --learners 1000 --retest 40
py src/nulltest.py --blocks 36 --learners 1000 --retest 40
```

### Run the MDE v2 power analysis

See `src/mde_v2.py` for the simulation configuration and command-line arguments. The frozen results are stored in `results/mde_v2.csv`.

### Generate simulator plots

```powershell
py src/plot_lam.py
py src/plot_carry.py
```

### Run the tests

```powershell
py -m pytest
```

Run this command from the repository root.

## Results and Documentation

| File | Purpose |
|---|---|
| `docs/results_v1.md` | Detailed simulation results and limitations |
| `results/mde_v2.csv` | MDE v2 power sweep |
| `results/nulltest_v2.csv` | Original 12-block null calibration |
| `results/nulltest_v2_blocks24_retest40.csv` | 24-block null calibration |
| `results/nulltest_v2_blocks36_retest40.csv` | 36-block null calibration |
| `LAB_NOTEBOOK.md` | Research notes and development history |

Earlier MDE sweeps (`mde_sweep1` and `mde_sweep2`) are superseded by MDE v2 and should not be used for the current headline conclusions.

## Related Project

See [CUSP](https://github.com/2029Grad/cusp), a separate adaptive practice-tracking project.

## License

No license has been added. All rights remain with the copyright holder. Public visibility does not grant permission to reuse the code.