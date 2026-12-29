# THINK Research Proposal

## Project Title

Adaptive Measurement of AI-Assisted Learning in Individual Students

## 1. Abstract
Measuring how AI-assisted studying changes one learner's durable skill is difficult because learning persists across sessions and cannot simply be washed out. Existing adaptive testing and N-of-1 methods do not establish how many problems and sessions are needed to detect an effect in this irreversible-learning setting. This project simulates a single learner using a learning-and-forgetting model, randomized experimental schedules, adaptive Rasch retesting, and statistical analyses calibrated through null simulations. The theoretical information limit suggests at most about 15% less estimation error, equivalent to about 27% fewer problems, while the strongest tested design achieved only 25% power at an effect of 0.08 and required an effect of 0.20 or greater to reach 90% power. After obtaining the required school research approval, I plan to conduct a carefully supervised pilot to evaluate whether these simulation findings translate to real learning.

## 2. Background and Research Gap

### 2.1 AI-Assisted Learning

AI tools can change both how students perform during practice and what they retain afterward. These outcomes are not necessarily the same: a field experiment with high-school mathematics students found that unguarded AI assistance could improve performance while the tool was available but reduce subsequent independent performance when access was removed (Bastani et al., 2025). Other research has examined how reflection affects students' reliance on AI recommendations (Ren, 2026), while recent work has combined AI tutoring with adaptive sequencing of practice problems (Chung et al., 2026). These studies show why it is important to evaluate independent performance rather than relying only on performance during AI-assisted practice.

### 2.2 The N-of-1 Measurement Problem

Single-case experimental designs use repeated measurements and deliberate manipulation of conditions to investigate changes within an individual. Randomization and appropriate replication can strengthen these designs, while reversal designs may be unsuitable when an intervention produces lasting changes that cannot be removed (Kazdin, 2021; Lobo et al., 2017). N-of-1 studies also face challenges involving carryover, intervention sequencing, statistical power, and analysis choices (Kwasnicka et al., 2019). These issues are especially important in learning experiments because acquired knowledge may persist across study conditions.

### 2.3 Research Question
For one learner, how many problems and days does it take to detect whether an AI-assisted study protocol changes durable skill, when learning cannot be undone?

## 3. Proposed Solution

### 3.1 Adaptive Measurement

Item Response Theory (IRT) models the probability of a response as a function of a learner's ability and an item's characteristics. Computerized adaptive testing uses earlier responses to select later items that are expected to provide useful information about the individual's ability (Fries et al., 2014). A study using multidimensional IRT for cognitive assessment found that simulated adaptive administration of 11 items produced scores highly correlated with scores from a 54-item bank (Gibbons et al., 2024). This provides an example of how adaptive measurement can reduce assessment length, although it does not establish that the same efficiency will be achieved for math learning or for this project's N-of-1 design.

### 3.2 Experimental Design

The project compares blocked, randomized-block, and interleaved schedules. Single-case design research emphasizes repeated measurement and the value of randomizing condition order where appropriate (Kazdin, 2021; Lobo et al., 2017). Because within-person experiments can be affected by carryover and sequencing, the design must account for the fact that earlier conditions may influence later outcomes (Kwasnicka et al., 2019). The project therefore models learning as persistent rather than assuming that the learner returns to an unchanged baseline between conditions.

### 3.3 Data-Collection Tool

The final tool will also serve as the data-collection instrument for the pilot. It will include a timer to record session duration, a protocol field to record which study method was used, and an unaided-retest flag to distinguish practice from actual measurement.

## 4. Methods and Evaluation

### 4.1 Simulation Experiments

The project uses a computational model of one learner's changing skill over repeated study sessions. The learner's latent ability, $\theta$, changes through four components: forgetting, baseline learning, the effect of the current study protocol, and carryover from the previous protocol.

The skill update is:

$$\theta_{s+1}=\theta_s(1-f)+g_0e^{-\lambda s}+\delta_{p_s}+c\delta_{p_{s-1}}$$

Here, $f$ represents the forgetting rate, $g_0$ is the initial learning gain, and $\lambda$ controls how quickly baseline learning gains decline. The term $\delta_{p_s}$ represents the effect of the current protocol, while $c\delta_{p_{s-1}}$ represents the carryover of the previous protocol's effect. The first session has no previous protocol effect. These components allow the model to represent persistent learning rather than assuming that skill returns to its original level between conditions.

The simulations compare protocol A, represented by an attempt-first study condition, with protocol B, represented by a condition without the additional protocol effect.

### 4.2 Measurement Comparison

At the beginning of the experiment and after each study block, the simulated learner completes an unaided retest. The project uses a Rasch item-response model, in which the probability of a correct response depends on the difference between the learner's estimated ability and an item's difficulty:

$$P(X_i=1\mid\theta,b_i)=\frac{1}{1+e^{-(\theta-b_i)}}$$

Here, $b_i$ is the difficulty of item $i$. The adaptive measurement procedure selects items based on the current ability estimate, aiming to obtain informative responses rather than repeatedly presenting items that are much too easy or too difficult.

Measurement performance is evaluated separately from treatment-effect detection. The project calculates Fisher information to assess how informative selected items are and examines estimation error and the number of problems required to achieve a given level of precision. A lower estimation error alone does not show greater power to detect effects.

### 4.3 Statistical Power

The experimental design compares three schedules. In a blocked schedule, all sessions using one protocol occur before sessions using the other. In a randomized-block schedule, the order of protocol blocks is randomized within pairs, with one block for each protocol in each pair. In an interleaved schedule, the protocols are mixed across individual sessions.

The analysis evaluates how often each design-analysis combination detects an effect when the simulated treatment effect is zero and how often it detects effects of different sizes when an effect is present. This separates false-positive calibration from statistical power. The number of repeated measurements and the strength of an intervention can affect power in single-case designs, making simulation useful for evaluating design choices before conducting a pilot (Kwasnicka et al., 2019; Wilbert et al., 2022).

### 4.4 Risks and Mitigation
| Risk | How I Will Detect It | What I Will Do |
|---|---|---|
| Simulation artifacts | A simulation artifact was identified, corrected, and the affected simulations rerun. | Maintain regression tests and verify future simulation outputs against expected behavior. |
| Incorrect model assumptions | Compare model predictions with observed practice and retest patterns; test sensitivity to assumptions. | Evaluate alternative model assumptions and report where conclusions change. |
| Carryover between protocols | Examine whether previous sessions predict later retest performance. | Include carryover in the model and interpret protocol comparisons cautiously. |
| Lack of blinding | Recognize that I will know which study method I am using during my own pilot. | Randomize protocol order, standardize procedures, automate recording where possible, and report this limitation. |

## 5. Preliminary Results

### 5.1 Adaptive Measurement Information

The information calculation estimates the theoretical benefit of adaptive item selection under the simulated item-difficulty distribution. Taking learner skill and item difficulty each to be distributed $N(0,1)$, so that their difference has variance 2, the mean Fisher information was about 0.18, compared with the maximum possible Rasch item information of 0.25. Under these assumptions, the maximum estimation-error reduction was about 15%, equivalent to about a 27% reduction in the number of problems needed for the same precision.

**Figure 2.** Adaptive measurement information and the relationship between retest length and estimation error. The figure illustrates the potential measurement benefit under the simulated item-difficulty distributio

### 5.2 Null False-Positive Calibration

Before interpreting power results, the analysis methods were evaluated under a null treatment effect. The target false-positive rate was 3.5% to 6.5%, around the nominal significance level of 5%.

Three design-analysis combinations met this calibration target across the tested configurations: randomized blocks with levels OLS, randomized blocks with paired block comparisons, and interleaved schedules with trend OLS. In particular, blocked schedules analyzed with levels OLS showed substantially inflated false-positive rates.

**Figure 3.** False-positive rates across experimental schedules and analysis methods. The figure distinguishes methods that met the prespecified calibration range from methods that were too liberal, too conservative, or invalid.

### 5.3 Statistical Power and Measurement Burden

The power sweep showed that the strongest tested design was randomized blocks analyzed with paired block comparisons, using 36 blocks and 40 adaptive retest problems per checkpoint. At an effect of 0.08 logits of skill per session, this design achieved only 25.0% power. Power increased to 40.3% at 0.10 and 72.0% at 0.15. Effects of 0.20 and 0.30 achieved 90.0% and 99.3% power, respectively.

The first tested effect size to exceed 80% power was 0.20. Because the effect-size grid was coarse and power was non-monotonic in several configurations, this value should not be interpreted as an exact minimum detectable effect.

The strongest configuration required 108 experimental sessions and 1,480 total retest problems.

**Figure 4.** Statistical power across treatment-effect sizes and experimental configurations. The figure shows that the strongest tested design achieved high power only for comparatively large simulated effects.

### 5.4 Interpretation and Limitations

No human learning data have been collected. The results therefore establish neither the real-world effectiveness of AI-assisted studying nor the accuracy of the simulator for an individual learner. A supervised pilot, after the required school research approval, will be needed to evaluate whether the simulated findings translate to actual learning.

## 6. Project Timeline

**Phase 1 (completed, December 2026):**
simulated learner, skill estimator, adaptive retesting, and initial power analyses.

**Phase 2 (January–February 2027):** richer learning outcomes, including hint use and response time (E3); hierarchical priors that allow information to be shared across simulated learners; and trend analysis and model-misfit checks (E4). 

**Phase 3 (after school research approval):** a pilot using my own practice logs, with eight blocks of three sessions and study protocols randomized in pairs. 

**Phase 4 (following the pilot):** analysis according to a written plan, and the final research report.

## 7. Goals and Evaluation

The project will proceed through five milestones. First, I will complete the data-collection tool, with version 1.1 considered complete when it records session duration, study protocol, unaided-retest status, and responses, and exports the data in a usable CSV format. Second, I will complete the simulation and analysis improvements, with completion requiring passing regression tests, reproducible simulation outputs, and documented checks of false-positive rates and statistical power. Third, I will submit the pilot protocol for the required school research review; this milestone is complete only when the school has granted the necessary approval and supervision arrangements are established. Fourth, I will complete the approved pilot by recording eight blocks of three sessions, using randomized protocol order and unaided retests, with all planned sessions and measurements documented. Fifth, I will complete the analysis and final report, including the estimated protocol effect, uncertainty, measurement performance, and limitations, and share the report with THINK.

## 8. Team Organization

This is an individual research project, and I will be responsible for the programming, simulations, experimental procedures, data analysis, and final report. A THINK mentor would provide guidance on psychometrics, IRT, experimental design, and statistical interpretation, while helping me evaluate whether the methods and conclusions are scientifically justified.

## 9. Current Progress and Need for Funding

I have already built a simulated learner model that represents baseline learning, forgetting, study-protocol effects, and carryover between sessions. I have implemented adaptive Rasch-model retesting, multiple experimental schedules, and several statistical analysis methods. These findings remain simulation-based; I have not collected human learning data.

The remaining work is to improve and validate the data-collection tool, finalize the pilot protocol and analysis plan, obtain the required school approval, conduct the supervised pilot, and analyze and report the results. THINK funding would help cover the project materials and resources itemized in the accompanying budget, making it possible to move from a simulation-only study to a documented pilot. THINK mentorship is equally important because I need expert guidance to assess the validity of the measurement model, refine the experimental design, and interpret results without overstating what a single-learner study can establish.

## 10. Resources and Feasibility

I already have the programming environment and the project code, tests, and results in a public GitHub repository. The pilot will use only my own practice logs. These will include the study protocol used, session dates, time spent, hint use, response times, answers, and unaided retest results. I do not currently have a faculty sponsor, so I will first ask my school what research approval and faculty supervision are required before beginning the pilot. The data will be stored locally on my personal computer in the project's research folder, rather than uploaded to a public repository. I will follow any additional school requirements for research approval, data storage, and privacy.

## 11. Budget

The estimated budget is $252.39, below the $1,000 limit.

|**Item**|**Qty**|**Cost each**|**Total**|**Why needed**|
|---|---:|---:|---:|---|
|Item Response Theory (Embretson & Reise, 2nd ed.)|1|$70.99|$70.99|Psychometric theory behind my Rasch model and adaptive retesting|
|Statistical Rethinking (McElreath, 2nd ed.)|1|$110.00|$110.00|Bayesian and multilevel models for repeated measurements|
|AWS EC2 c7i.4xlarge, on-demand|100 hours|$0.714/hour|$71.40|Run large power simulations in parallel|
|**Total**|||**$252.39**||

## 12. Expected Contributions

The best-case outcome is a validated experimental design that can detect a meaningful learning effect using a known number of problems and sessions. The worst-case outcome is that only large effects are detectable with a practical number of problems; this would still provide a useful warning about the limitations of relying on small self-experiments to evaluate learning methods.

<w:p><w:r><w:br w:type="page"/></w:r></w:p>

## References

Wilbert, J., Börnert-Ringleb, M., & Lüke, T. (2022). Statistical power of piecewise regression analyses of single-case experimental studies addressing behavior problems. Frontiers in Education, 7, Article 917944. https://doi.org/10.3389/feduc.2022.917944

Lobo, M. A., Moeyaert, M., Baraldi Cunha, A., & Babik, I. (2017). Single-case design, analysis, and quality assessment for intervention research. Journal of Neurologic Physical Therapy, 41(3), 187–197. https://doi.org/10.1097/NPT.0000000000000187

Kazdin, A. E. (2021). Single-case experimental designs: Characteristics, changes, and challenges. Journal of the Experimental Analysis of Behavior, 115(1), 56–85. https://doi.org/10.1002/jeab.638

Fries, J. F., Witter, J., Rose, M., Cella, D., Khanna, D., & Morgan-DeWitt, E. (2014). Item response theory, computerized adaptive testing, and PROMIS: Assessment of physical function. The Journal of Rheumatology, 41(1), 153–158. https://doi.org/10.3899/jrheum.130813

Gibbons, R. D., Lauderdale, D. S., Wilson, R. S., Bennett, D. A., Arar, T., & Gallo, D. A. (2024). Adaptive measurement of cognitive function based on multidimensional item response theory. Alzheimer's & Dementia: Translational Research & Clinical Interventions, 10(4), Article e70018. https://doi.org/10.1002/trc2.70018

Kwasnicka, D., Inauen, J., Nieuwenboom, W., Nurmi, J., Schneider, A., Short, C. E., Dekkers, T., Williams, A. J., Bierbauer, W., Haukkala, A., Picariello, F., & Naughton, F. (2019). Challenges and solutions for N-of-1 design studies in health psychology. Health Psychology Review, 13(2), 163–178. https://doi.org/10.1080/17437199.2018.1564627

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. Proceedings of the National Academy of Sciences, 122(26), Article e2422633122. https://doi.org/10.1073/pnas.2422633122

Ren, S. (2026). College students' metacognitive awareness of generative-AI reliance: An experimental study of decision confidence and attribution bias. Frontiers in Psychology, 17, Article 1926110. https://doi.org/10.3389/fpsyg.2026.1926110

Chung, A. T.-H., Kung, L.-C., & Bastani, O. (2026). Effective personalized AI tutors via LLM-guided reinforcement learning. Academy of Management Proceedings. https://doi.org/10.5465/AMPROC.2026.17622abstract