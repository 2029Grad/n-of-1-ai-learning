# N-of-1 AI Learning: Adaptive Measurement for One Learner

A simulation research project investigating how to measure whether AI-assisted
studying changes one learner's durable skill, and how many problems and
sessions are needed to detect that change.

> **Status: simulation and validation phase.** No human data has been
> collected. Any personal pilot will begin only after the required school
> research approval.

## Research Question

For one learner, how many problems and days does it take to detect whether an
AI-assisted study protocol changes durable skill, when learning cannot be
undone?

Traditional studies often estimate average effects across groups. This
project focuses on the measurement problem for one learner. Learning persists
between sessions, so switching study methods does not erase what was learned
under the previous method.

## What Is Built

1. **Single-learner simulator** (`src/learner.py`): models baseline learning,
   forgetting, protocol effects, and carryover from previous sessions.
2. **Experimental schedules** (`src/schedules.py`): generates blocked,
   randomized-block, and interleaved protocol schedules.
3. **Experiment engine** (`src/experiment.py`): simulates a learner's
   trajectory and measures skill at retest checkpoints.
4. **Skill estimation and adaptive retesting** (`src/estimate.py`,
   `src/adaptive.py`): estimates ability using a Rasch model and selects
   questions based on the current estimate.
5. **Analysis methods** (`src/analyze.py`): implements naive comparisons,
   trend-adjusted OLS, and Bayesian estimation.
6. **Null calibration** (`src/nulltest.py`): checks whether analysis methods
   produce false positives when the true treatment effect is zero.
7. **Power sweeps** (`src/mde.py`, `src/mde_sweep2.py`): evaluates detection
   rates across schedules, effect sizes, and learner settings.
8. **Measurement-ceiling diagnosis** (`src/diagnose.py`): investigates why
   large simulated effects were being underestimated.
9. **Information bound** (`src/info_bound.py`): calculates the theoretical
   information available from the specified distribution of item difficulties.
10. **Simulator plots** (`src/plot_lam.py`, `src/plot_carry.py`): visualize
    the effects of learning-curve decay and protocol carryover.

## Findings So Far

### Adaptive measurement information

The information calculation gives an average item information of
approximately 0.1815, compared with the Rasch maximum of 0.25. Under the
specified assumptions, this corresponds to a maximum estimation-error
reduction of approximately 14.8%, or approximately 27.4% fewer problems for
equivalent measurement precision.

This is a theoretical benchmark, not an observed improvement in real learners.

### Measurement ceiling

A diagnostic identified a measurement-ceiling artifact. At large treatment
effects, simulated learners can exceed the difficulty range of the item bank
and the estimator's bounded ability range. The measured treatment effect is
then underestimated. This issue is being fixed before the power analysis is
repeated.

### False-positive calibration

The initial null test used 1,000 simulated learners per schedule, 12 blocks,
3 sessions per block, and 20 adaptive retest items.

| Schedule | Naive analysis | Trend OLS |
|---|---:|---:|
| Blocked | 0.1% | 0.5% |
| Randomized blocks | 9.0% | 8.4% |
| Interleaved | Not evaluated | 5.0% |

The randomized-block false-positive rates are too high for the intended
5% significance level. The interleaved naive block comparison was not
evaluated as a valid method. These results mean that the analysis still needs
calibration.

**No current power or minimum-detectable-effect result should be treated as
reliable until the measurement ceiling and false-positive problems are fixed.**

## Simple Baseline

Under a simplified two-independent-proportions approximation, detecting a
solve-rate change from 50% to 60% with 80% power and a 5% significance level
requires approximately 385 independent problems per arm.

This is a baseline under simplifying assumptions, not a universal
requirement for a single-learner experiment.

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

This runs 1,000 simulated learners per schedule and may take several minutes.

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

### Power analysis

The power sweeps are implemented in `src/mde.py` and `src/mde_sweep2.py`. Their results are not currently considered validated because measurement-ceiling and false-positive calibration issues remain unresolved. Do not interpret their current outputs as reliable power or minimum-detectable-effect findings.

## Related Project

See [CUSP](https://github.com/2029Grad/cusp), a separate adaptive practice-tracking project.

## License

No license has been added. All rights remain with the copyright holder. Public visibility does not grant permission to reuse the code.