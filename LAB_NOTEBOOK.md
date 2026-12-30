# Lab Notebook

# Entry 0: Oct 16, 2026

Direction change: replaced the earlier curriculum-learning-for-physical-systems plan with an adaptive N-of-1 experimentation engine for AI-assisted learning. It is ML/CS-primary, it is a question I face every study session, and the gap is a measurement problem I can work on.

Goal today: set up the repo and README, write the problem statement, read an introduction to N-of-1/crossover designs and IRT, build the simulated learner, and reproduce the ~385-per-arm power result.

Why: the power result shows why the naive self-test fails. A simulated learner lets me test adaptive retests before collecting any human data.

Open questions:

How should carryover between protocols be modeled?
What counts as an isomorphic variant for competition math?
What are the exact steps and timeline for school IRB approval?

Next: commit after each working piece, and log numbers in the next entry.

# Entry 1: Oct 31, 2026

IRT Basics Reading:

- Every task has some sense of error, human and computer. We cannot get rid of all of these errors so we develop theories to handle them. One of the biggest ones is the IRT or item response theory.
- Classical Test Thoery or CTT believe errors can cancel each other out through summation. However, summation has its limits.
- IRT focuses on individual responses and evaluates each attribute to find the probability.
- Rasch model: P(ypi=1) = exp(θp-bi)/1+exp(θp-bi)
  - P(ypi=1) shows probability a person p getting one point on item i
  - θp = person p's attribute and bi = item i's difficulty
- Works for binary and polytomous responses
- 3 basic assumptions
  - Unidimensionality: Only one dimension of a person's attribute dominates response probability. Violation causes multidimensional IRT models.
  - Monotonicity: Probability increases as attribute increases. Ideal point models not subject to monotonicity.
  - Local Independence: Association of person's responses to different terms is due to attribute
- Advantages:
  - Precision and Granularity
  - Separation of Attributes and Characteristics
  - Adaptability to Diverse Pattern Responses
  - Individualized/Adaptive Assessment
  - Comprehensive Item Analysis

# Entry 2: November 7, 2026

Issues in N-of-1 Trials Paper:

- Serial Correlation Penalty
  - Measurements taken close together in time exhibit strong serial correlation (AR(1)), which reduces effective sample size and significantly lowers statistical power to detect treatment effects.
- Period Stacking Remedy
  - Breaking a fixed total number of observations (T) into more frequent, shorter alternation periods (e.g., shifting from 1p x 2i to 40p x 2i) largely mitigates the power loss caused by serial correlation.
- Washout Trade-offs
  - In the absence of carryover, inserting washout periods slightly decreases statistical power because positive correlation across different active/placebo periods actually helps reduce the variance of the treatment difference.
- Heteroscedasticity Effects
  - Unequal variances between treatments impact power depending on effect size; small effect sizes benefit from unequal variances under low serial correlation, but suffer under high serial correlation.
- Detecting Carryover
  - Statistical power to detect carryover effects is generally weak unless a larger block of measurements is concentrated in the initial baseline/treatment period compared to subsequent alternating periods.

To model carryover in simulate.py, I will need to simulate how a previous treatment's physiological effect lingers into the next period before fully decaying.

# Entry 3: November 8, 2026

Added simulate.py and simulated a student who tested a set of problems. Got varying results depending on how many problems and what the scores were (in percent) based on whether they had already attempted it, used AI, or neither.
With 5,000 retest problems the scores were about 0.66 (none), 0.74 (attempt-first), and 0.69 (AI-first), matching the effects that were set.
With 20 problems the order changed between seeds, even though the true effects never changed.

# Entry 4: November 20, 2026

Worked on reproducing the 385-per-arm power result.
Essentially working at the question at how many problems should be in a retest in order to increase the probability of a 10 point increase.
The formula says about 385 problems per group for 80% power to detect 50% vs 60%.
Simulation (5,000 trials): n=30 gives about 11.7% power, n=385 gives about 80.4%.
With the number of problems I’d realistically do, a real 10-point effect would usually be missed.

# Entry 5: November 26, 2026

The goal was to estimate a learner's skill (theta) from their right/wrong answers, given known problem difficulties.
I built a Rasch-model estimator. P(solve) = 1 / (1 + e^-(theta - b)). It tries every theta from -4 to 4 on a 401-point grid and picks the value that makes the observed answers most likely. It has an optional weak Normal(0, 1.5^2) prior. 
Simulated one learner (true theta 0.8, 500 problems with difficulty from N(0,1), seed 0). Estimated theta was 0.86, off by 0.06.
What I learned: The estimate is noisy because answers are random, and more problems means less noise. Pure maximum likelihood goes to the edge of the grid (+/-4) if every answer so far is right or every answer is wrong, which would be a problem for short retests. The weak prior keeps the estimate finite.
**Next: Adaptive selection rule.**

# Entry 6: November 26, 2026

The goal was to pick each next retest problem to give the most information about skill.
Pick_next chooses the unused problem whose difficulty is closest to the current skill estimate. run_retest gives an n-problem retest, either adaptive or with random difficulties, and returns the final estimate. Both designs use the same estimator with prior sd 1.5, so the comparison is fair. I used the prior in both because with pure maximum likelihood one answer sends the estimate to the grid edge and the adaptive rule would chase a bad estimate.
**Results** 20-problem retest, 300 simulated learners, seed 1, 200-problem pool. **Mean error, adaptive: 0.34. Mean error, random: 0.378.**
What I learned: Adaptive was better in this run. With only 300 learners the gap is about the size of the noise, so one run doesn't prove anything. The seed fixes the numbers, so the run is reproducible.
**Next: Sanity checks, then a bigger comparison.**

# Entry 7: November 26, 2026

The goal was to check that the estimator and adaptive rule behave correctly before trusting the comparison.
**Checks** 
(1) With 20,000 problems, the estimator recovers true theta (-1.5, 0, 1.0) to within 0.1. 
(2) pick_next returns the problem with the closest difficulty. 
(3) No problem is given twice in one retest. 
**All checks passed.**
**Next** Adaptive vs fixed comparison.


# Entry 8: November 26, 2026

The goal was to test whether an adaptive retest estimates skill more accurately than a fixed-difficulty retest at the same length.
**Setup** Rasch model, 200-problem pool with difficulties from N(0,1), true skill from N(0,1) with the same learner used in both designs, weak prior (sd 1.5) in both, seed 2026, 2,000 simulated learners per retest length. Metric: mean |estimated theta - true theta|.
| Retest length | Fixed | Adaptive | Improvement |
|---------------|-------|----------|-------------|
|       5       | 0.631 |   0.591  |      6%     |
|       10      | 0.503 |   0.460  |      9%     |
|       20      | 0.397 |   0.354  |     11%     |
|       40      | 0.289 |   0.255  |     12%     |
**Results** Adaptive had lower error at every retest length, by about 6 to 12%, and the benefit grew a little with length. Error falls roughly as 1/sqrt(n), so by that rough scaling a fixed retest would need about 25 problems to match what adaptive gets from 20. This is an estimate from the table, not a measurement.
**Limitations** The simulation assumes the Rasch model is true and every difficulty is known exactly. Real problems are noisier than that. I haven't yet measured the per-learner difference with a standard error, so the "gap is real" claim is not formally tested.
**Next: Plots (power vs n, error vs retest length), then the sensitivity analysis.**

# Entry 9: November 27, 2026

The goal was to turn the power and comparison results into two plots and a short results summary in the README.
Made `results/power_vs_n.png` (power vs problems per arm for true solve rates 0.50 vs 0.60, analytic curve plus 5,000-trial Monte Carlo points) and `results/error_vs_retest_length.png` (mean absolute error in skill estimate vs retest length, fixed vs adaptive).
The graphs show simulated power at n=30 was 11.7% (analytic 0.12) and about 80.4% at n=385 (analytic 0.80). The adaptive retest had lower error than the fixed retest at every length (5, 10, 20, 40), by about 6 to 12%.
**Limitations:** The error plot shows means only, with no confidence intervals. It assumes the Rasch model is true and difficulties are known exactly.
**Next:** Sensitivity analysis over forgetting, carryover, and effect size.

# Entry 10: November 27, 2026

**Setup:** 3 values each for per-session forgetting rate (0.02, 0.05, 0.10), carryover fraction c (0, 0.3, 0.6), and protocol effect scale (0.5x, 1x, 2x of the effect sizes in simulate.py): 27 combinations. For each, the retest problems per arm needed for 80% power to detect attempt_first vs none, with a fixed and an adaptive retest, 500 experiments per point, seed 2026. Both designs use the same Rasch estimator and the same z-test on estimated skill. Table: results/sensitivity.csv.
**Checks:** My training loop matches simulate.run_experiment exactly at the defaults; with zero effect both designs reject about 5% of the time.
**What the answer depends on:** The problems per arm needed for 80% power depend most on the true protocol effect size: the median fell about 8-fold across its three values, from about 1,280 at half the default effect to 480 at the default and 160 at double for the fixed design, and from 960 to 320 to 120 for the adaptive design. Forgetting rate and carryover mattered much less, each changing the median by about 1.6 to 2 times across its three values (for the fixed design, 280 to 560 across forgetting and 280 to 480 across carryover), and more of either made the effect harder to detect. The adaptive design needed fewer problems than the fixed design at every level of every knob, by roughly 12% to 33% in the medians (for example 480 vs 320 at the default effect size), but because the grid is coarse and these are group medians, the exact saving is uncertain.
**Limitations:** Training in my simulator has no randomness, so power reflects measurement noise only. Sample sizes come from a grid, so each is "at most this many". The bank holds 4x the retest length in problems; with a smaller bank the adaptive advantage would shrink. Results hold only for this simulator. The medians leave out combinations that did not reach 80% power by 1,280 problems per arm, so the numbers at the smallest effect size are lower bounds.
**Next:** Finish building the tool and ship it out to 10 people to start working on the paper.

# Entry 11: December 22, 2026

**Goal:** Extend the single-learner simulator to calculate true gains across blocks and visualize the effects of baseline learning decay and protocol carryover.
**Simulator update:** Added `block_gains(theta_traj, block_len)` to `learner.py`. It calculates the actual change in theta across each complete block. These true gains can later be compared with gains estimated from assessment data.
**Defaults and calibration:** Kept forgetting = 0.05, g0 = 0.10, lambda = 0.05, and carryover = 0.30. Protocol effects remain none = 0.00, attempt-first = 0.08, and AI-first = 0.03. With 24 all-none sessions and theta0 = 0, total learning is approximately 0.749 logits. This falls within the target 0.5-1.0 range.
**Plots:**
- `results/sim_lam.png`: Compares lambda values of 0, 0.05, and 0.15 over 24 all-none sessions. Higher lambda values cause baseline learning to flatten sooner.
- `results/sim_carry.png`: Compares carryover values of 0, 0.3, and 0.6 across alternating four-session attempt-first and none blocks. Higher carryover increases gains during none sessions immediately following attempt-first blocks.
**Interpretation:** The simulator now calculates both full learning trajectories and true block-level gains. These plots are sanity checks of the model's mechanics, not empirical evidence about real learners.

# Entry 12: December 23, 2026

**Goal:** Build the analysis layer for comparing estimated learning gains across experimental blocks.
**Methods:** Added three analysis methods in `src/analyze.py`. The naive test compares average gains in A-majority blocks against B-majority blocks. The OLS model estimates the per-session effect of protocol A while controlling for time. The Bayesian model uses the same design matrix with a Normal prior on the coefficients.
**Validation:** Tested all three methods on 500 simulated datasets with 12 blocks of 3 sessions. The planted protocol effect was 0.10 per A session, with Gaussian noise (SD 0.30). The mean estimated effects were:
- Naive: 0.09971347827672605
- OLS: 0.09964287576964498
- Bayesian: 0.09854128055135906
**Interpretation:** [Briefly describe whether the three methods recovered the planted effect.]
**Limitations:** This test uses artificial data with a known treatment effect. It checks whether the methods recover a planted effect; it does not establish that any method has a well-calibrated false-positive rate.
**Next:** Run the null simulations and check whether the analysis methods produce appropriate false-positive rates.

# Entry 13: December 24, 2026

**Goal:** Test whether the experimental schedules and analysis methods produce false positives when the true treatment effect is zero, then check whether OLS can recover a known effect.
**Setup:** 1,000 simulated learners per schedule, 12 blocks of 3 sessions, 20 adaptive retest items, delta = 0, lambda = 0.05, and seed 2026. Tested blocked, randomized-block, and interleaved schedules. Used the naive test for blocked and randomized blocks, and trend OLS for all three schedules. A false-positive rate of 3.5%-6.5% is considered approximately calibrated; above 6.5% is too high, and below 3.5% is potentially conservative.
**Null-test results:** The false-positive rates were:

|      Schedule     | Naive | Trend OLS |
|-------------------|-------|-----------|
|      Blocked      |  0.1% |    0.5%   |
| Randomized blocks |  9.0% |    8.4%   |
|    Interleaved    |  N/A  |    5.0%   |

**Interpretation:** Blocked schedules were highly conservative, with both methods producing false-positive rates below 3.5%. Randomized blocks produced too many false positives with both methods, even after controlling for a linear time trend. Interleaved with trend OLS was approximately calibrated at 5.0%. This was unexpected because randomizing block order did not prevent elevated false positives. It suggests that schedule choice and analysis method interact, and that controlling for a linear time trend does not necessarily eliminate bias from the learner's natural improvement curve.
**Recovery check:** Tested randomized blocks with a planted effect of 0.10 per A session across 1,000 learners using trend OLS. The mean estimated effect was 0.1073, with 1,000/1,000 valid estimates. Relative error was 7.3%, calculated as |0.1073 - 0.10| / 0.10. This passes my 15% acceptance threshold, so I did not need to test a weaker adaptive-retest prior (prior_sd = 3).
**Limitations:** These results come from one random seed and one simulated learner model, so they may not generalize to other learning patterns. The learner's natural improvement is nonlinear, while trend OLS only controls for a linear time trend. The null-test valid-fit counts should also be reported alongside the false-positive rates. A single simulation is not enough to establish that one schedule is consistently better than another.
**Next:** Repeat the null test across multiple independent seeds to determine whether the elevated false-positive rate for randomized blocks is consistent. Investigate why blocked schedules are conservative while randomized blocks produce too many false positives. Compare both false-positive rates and effect recovery before choosing a design.

# Entry 14: December 24, 2026 (Part 2)

**Goal:** Test whether the Bayesian analysis method produces reliable probability estimates, since its posterior probability will eventually power the ballot output.
**Setup:** 1,000 simulated learners for coverage and 1,000 for probability calibration. Used randomized blocks, 12 blocks of 3 sessions, 20 adaptive retest items, and seed 2026. Tested tau values of 0.25, 0.5, and 1.0.
**Coverage:** With a true treatment effect of 0.10, calculated the 95% credible interval for each learner using the posterior mean +/- 1.96 times the posterior standard deviation. The target coverage was 90%-98%.

|  Tau | Coverage | Valid |
|------|----------|-------|
| 0.25 |   91.5%  |  1000 |
| 0.50 |   88.8%  |  1000 |
| 1.00 |   87.4%  |  1000 |

Tau = 0.25 was the only value within the acceptable range, so I selected it as the new default.

**Probability calibration:** Simulated 1,000 learners with true effects randomly selected with equal probability from 0, 0.05, 0.10, and 0.20. Grouped posterior probabilities into four bins and compared the average predicted probability with the actual percentage of positive treatment effects.

|  Tau | Probability bin | Count | Mean predicted | Observed positive |
|------|-----------------|-------|----------------|-------------------|
| 0.25 |      0-0.5      |  215  |      29.3%     |       53.0%       |
| 0.25 |     0.5-0.8     |  277  |      67.4%     |       73.6%       |
| 0.25 |     0.8-0.95    |  239  |      88.4%     |       81.6%       |
| 0.25 |    0.95-1.0     |  269  |      98.5%     |       91.4%       |

**Interpretation:** Tau = 0.25 produced the best coverage at 91.5%, meeting my acceptance threshold. However, the probability calibration results showed substantial differences between predicted probabilities and observed positive-effect rates. For example, the lowest probability bin predicted a 29.3% chance of a positive effect, while 53.0% of the actual effects were positive. The highest bin predicted 98.5%, while only 91.4% were positive. Therefore, passing the coverage test does not establish that the posterior probabilities are reliable.
**Limitations:** The true effects were only selected from nonnegative values (0, 0.05, 0.10, and 0.20). This makes it difficult to test whether the model can reliably distinguish positive effects from negative ones. The experiment also uses one random seed and one simulated learner model.
**Next:** Keep tau = 0.25 as the default and run another probability-calibration experiment with negative, zero, and positive treatment effects. Determine whether the Bayesian method can reliably distinguish beneficial treatments from harmful ones before using its probability output in the ballot.

# Entry 15: December 25, 2026

**Goal:** Determine how many problems and days a single learner needs to detect an effect of AI-assisted learning with 80% statistical power. I compared blocked, randomized-block, and interleaved schedules across 4, 6, 8, and 12 blocks.
**Setup:** I ran 300 simulated learners per condition using seed 2026, with a block length of 3 sessions, 20 adaptive re-test problems per checkpoint, and effect sizes ranging from 0.02 to 1.00. Each simulation used `experiment.py` to generate the learner's trajectory and `analyze.trend_ols` to estimate the treatment effect. A detection required a positive estimated effect and a p-value below 0.05. Power was calculated using valid simulations. I also recorded total re-test problems and days.
**Results:** Randomized blocks performed best overall. With 12 blocks (36 days and 260 re-test problems), it reached a maximum power of 56% at an effect size of 0.50. With 8 blocks (24 days and 180 problems), its maximum power was 44%. Interleaved schedules reached a maximum of approximately 20% with 12 blocks, while blocked schedules never exceeded 10%. None of the 12 schedule/block-count combinations reached 80% power, even after extending the effect size to 1.00. Therefore, all MDE80 estimates were above 1.00.
**Interpretation:** These results suggest that detecting an effect in a single learner may require substantially more observations than initially expected. Randomized blocks were the most promising schedule because they produced the highest detection rates. However, even the best condition only achieved 56% power. Additionally, power did not consistently increase as the simulated effect became larger, suggesting that the learning trajectory, schedule, and statistical model may interact in unexpected ways.
**Schedule selection:** Because no schedule reached 80% power, a valid MDE80 comparison was not possible. Instead, I selected randomized blocks for Sweep 2 because it achieved the highest observed power at 8 blocks (44%), compared with 17.7% for interleaved and 5.3% for blocked. This is a provisional selection based on observed power, not a confirmed minimum detectable effect.
**Limitations:** The simulations use a simplified learner model and a specific adaptive re-testing procedure. The 4-block conditions also have only one residual degree of freedom in the OLS regression. Some interleaved simulations produced invalid fits, reducing their effective sample sizes. Each condition used 300 simulations, so the power estimates have some Monte Carlo uncertainty. The unexpected declines in power at larger effect sizes also need investigation.
**Next:** Investigate how forgetting, carryover, and learning-curve shape affect detectability. Use randomized blocks as the provisional schedule for Sweep 2 and examine which learner parameters have the greatest influence on statistical power.

# Entry 16: December 25, 2026 (Part 2)

**Goal:** Determine how forgetting, carryover, and learning-curve shape affect the minimum detectable effect in a single-learner experiment.
**Setup:** I used the `randomized_blocks` schedule with 8 blocks, 20 retest problems per checkpoint, and 200 simulations per setting. I tested 27 combinations of forgetting (0.02, 0.05, 0.10), carryover (0.0, 0.3, 0.6), and learning-curve parameter λ (0.00, 0.05, 0.15), across effect sizes from 0.05 to 1.00.
**Results:** Only one of the 27 parameter combinations reached 80% power: forgetting = 0.10, carryover = 0.0, and λ = 0.15, with an estimated MDE80 of 0.86. The other 26 combinations remained below 80% power even at an effect size of 1.00. Across the tested settings, average power was highest with more forgetting and lowest with more carryover. However, power was non-monotonic in every parameter combination: increasing the effect size sometimes caused power to decrease instead of increase.
**Interpretation:** Across the tested grid, forgetting had the largest association with detectability, carryover also had a noticeable influence, and λ had the smallest overall influence. This suggests that assumptions about how learning persists or fades can substantially change how easily an experiment detects an effect. However, the non-monotonic results make it difficult to identify a reliable minimum detectable effect.
**Limitations:** The MDE80 estimate of 0.86 is not a stable threshold because power reached 80% and then decreased at a larger effect size. For example, in the one setting that crossed 80%, power was 78.5% at an effect size of 0.80, 81.0% at 0.90, and then fell to 71.5% at 1.00. This behavior needs investigation before the MDE80 estimates can be trusted. The results also come from a simulated learner, so they do not automatically generalize to real students.
**Next:** Investigate why power decreases at larger effect sizes, determine whether the issue comes from the learner simulation or statistical analysis, and rerun the power analysis after addressing it.

# Entry 17: December 26, 2026

**Goal:** Calculate the theoretical information limit of adaptive testing and investigate why estimated power decreases at large treatment effects.
**Information limit:** I calculated the average Fisher information for randomly selected items as 0.1815, compared with the maximum possible information of 0.25 for a Rasch item. This corresponds to a maximum estimation-error reduction of 14.8%, or approximately 27.4% fewer problems for equivalent precision under the same assumptions. This provides a theoretical benchmark for the benefits of adaptive item selection.
**Diagnostic setup:** I simulated 200 learners for each treatment effect (\(\delta=0.1, 0.5, 1.0\)) using randomized blocks, 12 blocks, and 20 adaptive retest problems per checkpoint. I recorded final true skill, the fraction of ability estimates at or above 3.9, the fraction of learners whose final skill exceeded the hardest item in the pool, and the mean estimated OLS treatment effect.
**Results:**
- At \(\delta=0.1\), mean final skill was 1.711. No learner exceeded the hardest pool item, no estimates reached 3.9, and the mean estimated effect was 0.107—close to the true effect of 0.1.
- At \(\delta=0.5\), mean final skill rose to 6.100. All learners exceeded the hardest pool item, 32.2% of estimates reached at least 3.9, and the mean estimated effect fell to 0.251 instead of 0.5.
- At \(\delta=1.0\), mean final skill reached 11.547. All learners exceeded the hardest pool item, 68.1% of estimates reached at least 3.9, and the mean estimated effect fell further to 0.218 instead of 1.0.
**Interpretation:** The results support a measurement-ceiling explanation for the power drop at large treatment effects. The simulated learners continue gaining skill, but the 200-item pool does not contain sufficiently difficult problems to measure that growth. The ability estimator is also bounded between -4 and 4, so estimates eventually saturate. This makes large true effects appear smaller in the measured data. The problem is therefore not necessarily that large learning effects are harder to detect; the current measurement system loses the ability to represent them accurately.
**Limitations:** These are simulated results, not evidence from real learners. The diagnostic uses a fixed 200-item pool and a bounded ability-estimation grid. The theoretical information calculation also assumes the specified distribution of item difficulties. Additionally, the randomized-block OLS analysis still needs further false-positive calibration before its power estimates can be treated as reliable.
**Next:** Expand the item difficulty pool and ability-estimation range, then rerun the diagnostic and MDE sweeps. Also test whether the revised measurement system restores accurate effect estimates at larger treatment effects and recalibrate the null false-positive rate.


# Entry 18: December 27, 2026

**Goal:** Fix the measurement and statistical-analysis problems identified in the earlier power sweeps, then rerun the minimum-detectable-effect analysis with a more realistic effect-size grid.
**Methods:** Added `levels_ols`, which regresses checkpoint ability estimates on time and cumulative A sessions, and `paired_pairs`, which compares paired A/B block gains. Expanded the item-difficulty pool from N(0, 1) to N(0, 2) to reduce the measurement ceiling. Used effect sizes from 0.01 to 0.30, equivalent to 2.5–75 retest points per 10 sessions.
**Null calibration:** With 1,000 simulated learners, 12 blocks, and 20 adaptive retest problems, the false-positive rates were 4.5% for randomized blocks with levels OLS, 5.1% for randomized blocks with paired pairs, and 4.7% for interleaved schedules with trend OLS. All three were within the 3.5–6.5% target range.
**MDE v2 setup:** Ran 300 simulations per analysis row using seed 2026, block length 3, 8/12/24/36 blocks, 20/40 retest problems per checkpoint, and the N(0, 2) item pool. The sweep produced 216 analysis rows, with 64,794 valid simulations out of 64,800 attempted.
**Results:** Three configurations reached 80% power:
- Randomized blocks + paired pairs, 24 blocks, 40 retest problems: 92.0% power at delta = 0.30.
- Randomized blocks + paired pairs, 36 blocks, 20 retest problems: 86.7% power at delta = 0.30.
- Randomized blocks + paired pairs, 36 blocks, 40 retest problems: 99.3% power at delta = 0.20.
The most efficient tested configuration to cross 80% used 36 blocks and 20 retest problems per checkpoint. It required 740 total retest problems across 108 experimental sessions and achieved 86.7% power at delta = 0.30.
**Interpretation:** Randomized blocks with paired-pairs analysis performed best in the tested MDE v2 configurations. Widening the item pool addressed the specific measurement-ceiling problem identified in Entry 17, but non-monotonic power remained in several configurations.
**Limitations:** Null calibration was measured at 12 blocks and 20 retest problems, not at every MDE configuration. The larger configurations therefore still need their own null tests. The paired-pairs method also needs additional validation. The effect-size grid is coarse, and the simulator does not establish results for real learners.
**Next:** Run null simulations at the larger configurations, investigate remaining non-monotonicity, and refine the effect-size grid around the observed 80% crossings before treating any MDE as final.

# Entry 19: December 29, 2026

**Goal:** Test whether the revised analysis methods maintain an acceptable false-positive rate as the number of experimental blocks and retest problems increases.
**Setup:** I ran null simulations with no true treatment effect. I compared blocked, randomized-block, and interleaved schedules using trend OLS, levels OLS, and paired-block comparisons where applicable. I evaluated three configurations: 12 blocks with 20 retest problems, 24 blocks with 40 retest problems, and 36 blocks with 40 retest problems. The target false-positive range was 3.5%-6.5%, centered on the nominal 5% rate.
**Numbers:**

| Schedule and analysis | 12 blocks / 20 retests | 24 blocks / 40 retests | 36 blocks / 40 retests |
|---|---:|---:|---:|
| Blocked + trend OLS | 0.6% | 0.0% | 0.0% |
| Blocked + levels OLS | 18.9% | 49.2% | 36.2% |
| Randomized blocks + trend OLS | 8.6% | 10.8% | 10.0% |
| Randomized blocks + levels OLS | 4.5% | 4.1% | 3.6% |
| Randomized blocks + paired pairs | 5.1% | 5.2% | 5.3% |
| Interleaved + trend OLS | 4.7% | 6.1% | 4.6% |
| Interleaved + levels OLS | 8.3% | 20.2% | 21.7% |

Three methods stayed within the target range across all three configurations: randomized blocks with levels OLS, randomized blocks with paired-pairs analysis, and interleaved schedules with trend OLS. The other methods were either too conservative or produced inflated false-positive rates.
**Interpretation:** The expanded tests show that calibration depends on both the schedule and the analysis method. Randomized blocks with paired-pairs analysis had the most consistent rates, ranging from 5.1% to 5.3%. Randomized blocks with levels OLS also remained within the target range, as did interleaved trend OLS. The original 12-block results alone would not have revealed how badly some methods performed at larger configurations.
**Limits:** These are simulated null results, not evidence from real learners. Passing the null calibration test does not establish that a method has adequate power, unbiased effect estimates, or reliable probability estimates. The tests also cover only three configurations and one simulated learner model.
**Next:** Use the three consistently calibrated methods in future power comparisons. Continue checking calibration at any new block and retest configurations before interpreting their power results.