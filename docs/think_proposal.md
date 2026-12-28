# THINK Research Proposal

## Project Title

Adaptive Measurement of AI-Assisted Learning in Individual Students

## 1. Abstract
- Introduce the problem of measuring AI-assisted learning for an individual.
- Explain why traditional group-level experiments and conventional N-of-1 designs may be insufficient.
- Summarize the proposed adaptive measurement system and its evaluation.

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
- Define the simulation parameters and assumptions.
- Explain how different learner characteristics will be tested.
- Describe how simulation results will be reproduced.

### 4.2 Measurement Comparison
- Compare adaptive and fixed retesting.
- Define estimation error and other evaluation metrics.
- Evaluate whether adaptive measurement reduces testing burden.

### 4.3 Statistical Power
- Explain how effect detection will be evaluated.
- Define the target statistical power and false-positive rate.
- Investigate how many problems and days are needed to detect different effect sizes.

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

## 5. Project Timeline
**Phase 1: Foundation (Completed — December 2026)**

Build the simulated learner, skill estimator, adaptive retesting system, and initial statistical power sweeps. These components establish the foundation for evaluating how efficiently an individual learner's progress can be measured.

**Phase 2: Model Improvement (January–February 2027)**

Continue improving the model and analysis. The previously identified simulation artifacts have been corrected, regression tests added, and affected simulations rerun. Remaining work includes adding richer learning outcomes, including hint use and response time (E3); evaluating hierarchical priors that allow information to be shared across simulated learners; and developing trend analysis and model-misfit checks (E4).

**Phase 3: Personal Pilot (After School Research Approval)**

After receiving the required school approval, pilot the system using my own practice logs. Complete eight blocks of three sessions, with study protocols randomized in pairs. Conduct unaided retests before and after each block to measure changes in durable skill.

**Phase 4: Analysis and Reporting (Following the Pilot)**

Analyze the collected data according to a written analysis plan. Evaluate estimated learning effects, uncertainty, measurement accuracy, and the limitations of the experimental design. Use the results to write the final research report.

## 6. Resources and Feasibility
- Describe the programming and computational resources available.
- Identify mentorship and research guidance needed.
- Explain what support from THINK would make possible.

### 6.1 Research Approval and Data Protection
The pilot will use only my own practice logs. These will include the study protocol used, session dates, time spent, hint use, response times, answers, and unaided retest results. I do not currently have a faculty sponsor, so I will first ask my school what research approval and faculty supervision are required before beginning the pilot. The data will be stored locally on my personal computer in the project's research folder, rather than uploaded to a public repository. I will follow any additional school requirements for research approval, data storage, and privacy.

## 7. Expected Contributions
- A framework for evaluating AI-assisted learning at the individual level.
- An analysis of adaptive versus fixed measurement.
- Evidence about the feasibility and limitations of detecting learning effects with fewer problems.

The best-case outcome is a validated experimental design that can detect a meaningful learning effect using a known number of problems and sessions. The worst-case outcome is that only large effects are detectable with a practical number of problems; this would still provide a useful warning about the limitations of relying on small self-experiments to evaluate learning methods.

## 8. References
[Add cited academic sources.]