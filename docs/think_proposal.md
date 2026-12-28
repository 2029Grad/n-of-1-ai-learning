# THINK Research Proposal

## Project Title

Adaptive Measurement of AI-Assisted Learning in Individual Students

## 1. Abstract
1. Measuring how AI-assisted studying changes one learner's durable skill is difficult because learning persists across sessions and cannot simply be washed out.
2. Existing adaptive testing and N-of-1 methods do not establish how many problems and sessions are needed to detect an effect in this irreversible-learning setting.
3. This project simulates a single learner using a learning-and-forgetting model, randomized experimental schedules, adaptive Rasch retesting, and statistical analyses calibrated through null simulations.
4. The theoretical information limit suggests at most 14.79% less estimation error, equivalent to 27.39% fewer problems, while the strongest tested design achieved only 25.0% power at an effect of 0.08 and required 0.20 or greater to reach 90% power.
5. After obtaining the required school research approval, I plan to conduct a carefully supervised pilot to evaluate whether these simulation findings translate to real learning.

## 2. Background and Research Gap

### 2.1 AI-Assisted Learning
- Explain how AI tools can change the way students study.
- Discuss why measuring their effects on an individual matters.
- Summarize relevant existing research.

### 2.2 The N-of-1 Measurement Problem
- Explain the difference between population-level and individual-level effects.
- Discuss why learning persistence creates carryover between experimental conditions.
- Explain why conventional washout-based designs may not work.

### 2.3 Research Question
For one learner, how many problems and days does it take to detect whether an AI-assisted study protocol changes durable skill, when learning cannot be undone?

## 3. Proposed Solution

### 3.1 Adaptive Measurement
- Explain the role of Item Response Theory (IRT).
- Describe how adaptive testing selects problems based on estimated ability.
- Explain how this could reduce the number of problems needed to estimate performance.

### 3.2 Learning Model
- Describe the simulated learner.
- Explain learning gains, forgetting, and treatment carryover.
- Define how durable skill will be measured.

### 3.3 Experimental Design
- Describe the study protocols being compared.
- Explain blocked, randomized-block, and interleaved schedules.
- Explain how the design accounts for irreversible learning.

### 3.4 Data-Collection Tool
The final tool will also serve as the data-collection instrument for the pilot. It will include a timer to record session duration, a protocol field to record which study method was used, and an unaided-retest flag to distinguish practice from actual measurement. It will export the recorded information as a CSV file so that the analysis can use consistent, structured data rather than manually assembled notes.

## 4. Methods and Evaluation

### 4.1 Simulation Experiments

The project uses a computational model of one learner's changing skill over repeated study sessions. The learner's latent ability, \(\theta\), changes through four components: forgetting, baseline learning, the effect of the current study protocol, and carryover from the previous protocol.

The skill update is:

\[
\theta_{s+1}=\theta_s(1-f)+g_0e^{-\lambda s}+\delta_{p_s}+c\delta_{p_{s-1}}
\]

Here, \(f\) represents the forgetting rate, \(g_0\) is the initial learning gain, and \(\lambda\) controls how quickly baseline learning gains decline. The term \(\delta_{p_s}\) represents the effect of the current protocol, while \(c\delta_{p_{s-1}}\) represents the carryover of the previous protocol's effect. The first session has no previous protocol effect. These components allow the model to represent persistent learning rather than assuming that skill returns to its original level between conditions.

The simulations compare protocol A, represented by an attempt-first study condition, with protocol B, represented by a condition without the additional protocol effect. The treatment effect is varied to evaluate how reliably the analysis can distinguish the conditions. Simulations use reproducible random seeds, and the results are saved as CSV files for analysis.

### 4.2 Measurement Comparison

At the beginning of the experiment and after each study block, the simulated learner completes an unaided retest. The project uses a Rasch item-response model, in which the probability of a correct response depends on the difference between the learner's estimated ability and an item's difficulty:

\[
P(X_i=1\mid\theta,b_i)=\frac{1}{1+e^{-(\theta-b_i)}}
\]

Here, \(b_i\) is the difficulty of item \(i\). The adaptive measurement procedure selects items based on the current ability estimate, aiming to obtain informative responses rather than repeatedly presenting items that are much too easy or too difficult. Fixed retesting provides a comparison in which item difficulty is not selected adaptively.

Measurement performance is evaluated separately from treatment-effect detection. The project calculates Fisher information to assess how informative selected items are and examines estimation error and the number of problems required to achieve a given level of precision. The theoretical information calculation uses an item-difficulty distribution of \(N(0,2)\). It places an upper bound on the potential benefit of adaptive item selection under that distribution; it does not establish an improvement in actual learners.

### 4.3 Statistical Power

The experimental design compares three schedules. In a blocked schedule, all sessions using one protocol occur before sessions using the other. In a randomized-block schedule, the order of protocol blocks is randomized within pairs, with one block for each protocol in each pair. In an interleaved schedule, the protocols are mixed across individual sessions. Randomized blocks are particularly useful for paired comparisons because each pair contains both conditions, while interleaving distributes protocol exposure throughout the experiment.

The analysis evaluates several methods: a naive comparison of protocol outcomes, trend regression, levels regression, and paired block comparisons. The paired method compares the estimated changes within consecutive pairs of randomized blocks. Null simulations set the treatment effect to zero and estimate how often each method incorrectly reports a

### 4.4 Distinguishing Measurement Accuracy from Statistical Power
The project evaluates two separate questions. First, does adaptive IRT estimate an individual learner's ability more accurately than fixed binary-outcome testing? Second, does that improved measurement translate into greater statistical power to detect differences between study protocols using fewer problems?

These outcomes will be evaluated separately. A reduction in estimation error alone will not establish that the experiment can detect treatment effects more efficiently. The comparison will use equivalent simulated learners, treatment effects, and evaluation criteria across measurement methods.

### 4.5 Limitations
- Discuss assumptions in the simulated learner.
- Address uncertainty about how well simulation results generalize to real learners.
- Explain the challenge of irreversible learning and carryover.

### 4.6 Risks and Mitigation
| Risk | How I Will Detect It | What I Will Do |
|---|---|---|
| Simulation artifacts | A simulation artifact was identified, corrected, and the affected simulations rerun. | Maintain regression tests and verify future simulation outputs against expected behavior. |
| Incorrect model assumptions | Compare model predictions with observed practice and retest patterns; test sensitivity to assumptions. | Evaluate alternative model assumptions and report where conclusions change. |
| Carryover between protocols | Examine whether previous sessions predict later retest performance. | Include carryover in the model and interpret protocol comparisons cautiously. |
| Lack of blinding | Recognize that I will know which study method I am using during my own pilot. | Randomize protocol order, standardize procedures, automate recording where possible, and report this limitation. |

## 5. Preliminary Results

### 5.1 Adaptive Measurement Information

The information calculation estimates the theoretical benefit of adaptive item selection under the simulated item-difficulty distribution. Using item difficulties drawn from \(N(0,2)\), the mean Fisher information was 0.181526, compared with the maximum possible Rasch item information of 0.25. Under these assumptions, the maximum estimation-error reduction was 14.79%, equivalent to a 27.39% reduction in the number of problems needed for the same precision. These values are theoretical bounds from the specified measurement model, not measured improvements in human learners.

**Figure 2.** Adaptive measurement information and the relationship between retest length and estimation error. The figure illustrates the potential measurement benefit under the simulated item-difficulty distribution.

### 5.2 Null False-Positive Calibration

Before interpreting power results, the analysis methods were evaluated under a null treatment effect. The target false-positive rate was 3.5% to 6.5%, around the nominal significance level of 5%.

Three design-analysis combinations met this calibration target across the tested configurations: randomized blocks with levels OLS, randomized blocks with paired block comparisons, and interleaved schedules with trend OLS. Other combinations failed calibration or did not produce valid estimates. In particular, blocked schedules analyzed with levels OLS showed substantially inflated false-positive rates.

**Figure 3.** False-positive rates across experimental schedules and analysis methods. The figure distinguishes methods that met the prespecified calibration range from methods that were too liberal, too conservative, or invalid.

### 5.3 Statistical Power and Measurement Burden

The power sweep showed that the strongest tested design was randomized blocks analyzed with paired block comparisons, using 36 blocks and 40 adaptive retest problems per checkpoint. At an effect of 0.08 logits of skill per session, this design achieved only 25.0% power. Power increased to 40.3% at 0.10 and 72.0% at 0.15. Effects of 0.20 and 0.30 achieved 90.0% and 99.3% power, respectively.

The first tested effect size to exceed 80% power was 0.20. Because the effect-size grid was coarse and power was non-monotonic in several configurations, this value should not be interpreted as an exact minimum detectable effect.

The strongest configuration required 108 experimental sessions and 1,480 total retest problems. This demonstrates the difficulty of detecting smaller treatment effects in a single learner, even with adaptive measurement and a schedule designed to account for persistent learning.

**Figure 4.** Statistical power across treatment-effect sizes and experimental configurations. The figure shows that the strongest tested design achieved high power only for comparatively large simulated effects.

### 5.4 Interpretation and Limitations

Together, these results suggest that adaptive item selection offers a bounded improvement in measurement precision, but that better measurement alone does not guarantee adequate power to detect changes in learning. The null simulations support only the specific schedule-analysis combinations tested. The power findings are conditional on the learner model, item-difficulty distribution, and simulated treatment effects.

No human learning data have been collected. The results therefore establish neither the real-world effectiveness of AI-assisted studying nor the accuracy of the simulator for an individual learner. A supervised pilot, after the required school research approval, will be needed to evaluate whether the simulated findings translate to actual learning.

## 6. Project Timeline
**Phase 1: Foundation (Completed — December 2026)**

Build the simulated learner, skill estimator, adaptive retesting system, and initial statistical power sweeps. These components establish the foundation for evaluating how efficiently an individual learner's progress can be measured.

**Phase 2: Model Improvement (January–February 2027)**

Continue improving the model and analysis. The previously identified simulation artifacts have been corrected, regression tests added, and affected simulations rerun. Remaining work includes adding richer learning outcomes, including hint use and response time (E3); evaluating hierarchical priors that allow information to be shared across simulated learners; and developing trend analysis and model-misfit checks (E4).

**Phase 3: Personal Pilot (After School Research Approval)**

After receiving the required school approval, pilot the system using my own practice logs. Complete eight blocks of three sessions, with study protocols randomized in pairs. Conduct unaided retests before and after each block to measure changes in durable skill.

**Phase 4: Analysis and Reporting (Following the Pilot)**

Analyze the collected data according to a written analysis plan. Evaluate estimated learning effects, uncertainty, measurement accuracy, and the limitations of the experimental design. Use the results to write the final research report.

## 7. Resources and Feasibility
- Describe the programming and computational resources available.
- Identify mentorship and research guidance needed.
- Explain what support from THINK would make possible.

### 7.1 Research Approval and Data Protection
The pilot will use only my own practice logs. These will include the study protocol used, session dates, time spent, hint use, response times, answers, and unaided retest results. I do not currently have a faculty sponsor, so I will first ask my school what research approval and faculty supervision are required before beginning the pilot. The data will be stored locally on my personal computer in the project's research folder, rather than uploaded to a public repository. I will follow any additional school requirements for research approval, data storage, and privacy.

## 8. Expected Contributions
- A framework for evaluating AI-assisted learning at the individual level.
- An analysis of adaptive versus fixed measurement.
- Evidence about the feasibility and limitations of detecting learning effects with fewer problems.

The best-case outcome is a validated experimental design that can detect a meaningful learning effect using a known number of problems and sessions. The worst-case outcome is that only large effects are detectable with a practical number of problems; this would still provide a useful warning about the limitations of relying on small self-experiments to evaluate learning methods.

## 9. References
[Add cited academic sources.]