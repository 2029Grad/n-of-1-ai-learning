# Project Proposal — MIT THINK 2026–2027

**Working title:** Measuring the Learning Effects of AI-Assisted Study for One Learner with Adaptive IRT Testing

**Research question:** For one learner, how many problems and days does it take to detect whether an AI-assisted study protocol changes durable skill, when learning cannot be undone?

**Objective:** Develop and evaluate an N-of-1 measurement system that estimates how study protocols affect one learner's durable problem-solving skill while accounting for item difficulty, learning trends, forgetting, and carryover.

> **Scope discipline:** Do not claim that adaptive testing has already reduced the required number of problems. The first MDE sweep did not reach 80% power even at the largest tested effects. Diagnosing and addressing that limitation is part of the proposed work.

## 1. Project Title
- Finalize a concise title communicating individual-level measurement, AI-assisted study, and adaptive IRT.
- Include applicant name and school; include a mentor only if confirmed.
- Use the same title in the proposal PDF and application portal.

## 2. Abstract (maximum 250 words)
- Explain the gap: group-average AI-learning studies do not directly establish how a protocol changes one learner's durable skill.
- State the objective: estimate how many problems and days are needed to detect a protocol effect under irreversible learning and possible carryover.
- Summarize simulator validation, adaptive retest comparison, experimental schedules, evaluation criteria, and deliverable.

## 3. Idea

### 3.1 Problem
- Explain why individual-level evidence matters when AI study protocols may affect learners differently.
- Define durable skill as unaided performance on isomorphic retest problems after a delay (initial working definition: about one week).
- Explain why ordinary crossover assumptions fail when acquired skill persists and cannot be washed out.

### 3.2 Background and Scientific Theory
- Explain IRT: probability of a correct response depends on learner ability and item difficulty.
- Explain N-of-1 repeated measurement, randomization, within-person effects, and group-average effects.
- Review retrieval practice, learning, forgetting, transfer, and carryover; distinguish established evidence from hypotheses.

### 3.3 Current Work
- Summarize AI-assisted learning studies and their typical group-level outcomes.
- Summarize N-of-1 and adaptive-testing methods, noting whether they address irreversible learning and power planning.
- Compare fixed binary retests with adaptive IRT retests and identify the unresolved sample-efficiency question.

### 3.4 Proposed Solution
- Build and validate a computational N-of-1 simulator with skill growth, forgetting, protocol effects, and carryover.
- Compare fixed and adaptive IRT-style retesting under blocked, randomized-block, and interleaved schedules.
- Estimate minimum problems and days for a prespecified detection target; report when the target cannot be achieved.

## 4. Plan

### 4.1 Approach
- Specify the learner model, including baseline ability, practice growth, forgetting, protocol effects, and carryover; document assumptions and sensitivity ranges.
- Simulate schedules, retest methods, effect sizes, and learner parameters; evaluate false-positive rate, power, effect recovery, and uncertainty calibration.
- Refine the design in response to the initial MDE failure and produce a reproducible analysis pipeline.

### 4.2 Resources
- Use existing Python simulation/analysis code, a personal computer, scientific Python libraries, and version control.
- Request only justified project costs not reasonably covered by existing resources; itemize costs and supplier links.
- Seek THINK mentorship in psychometrics/IRT, experimental design, power analysis, and learning science; name a local mentor only if secured.

### 4.3 Goals and Evaluation
- Validate simulator behavior with unit tests and known-parameter recovery.
- Calibrate false-positive rate near 5% and evaluate power against an 80% target, reporting uncertainty and sensitivity.
- Compare fixed and adaptive retesting on required problems and calendar days; do not report an MDE if 80% power is not reached.

### 4.4 Risks and Mitigations
- **Adaptive testing fails to reduce sample size:** compare honestly with fixed testing, diagnose information loss, and report a null result if warranted.
- **Results depend on forgetting/carryover assumptions:** run parameter sweeps and avoid a universal recommendation.
- **Time trends confound protocol effects:** use randomized/interleaved schedules where appropriate and test estimator bias under simulated growth.
- **Simulation does not generalize to a real learner:** label conclusions as conditional and propose human validation only after required school/ethics approval.
- **Item difficulty/isomorphism is poorly calibrated:** document item construction and include item-level uncertainty.

### 4.5 Timeline
- **January:** finalize literature review, requirements, simulator assumptions, and evaluation criteria.
- **February:** implement and test revised simulator and estimators.
- **March:** run design and sensitivity sweeps; compare schedules and retest methods.
- **April:** analyze power, false positives, calibration, and problems/days tradeoffs; incorporate mentor feedback.
- **May:** complete reproducibility checks, figures, and interpretation.
- **June:** submit final report and present findings.

### 4.6 Current Progress and Need for Funding
- Describe the existing learner simulator, schedules, analysis methods, unit tests, and preliminary calibration/MDE work accurately.
- Disclose that the first MDE sweep did not achieve 80% power at tested settings and explain how this motivates refinement.
- State what remains: resolve design limitations, validate estimators, compare adaptive/fixed measurement, and produce defensible problems-and-days estimates.

### 4.7 Project Budget
- Include item, quantity, unit cost, total, supplier link, and justification.
- Prioritize no-cost software and existing computing resources; do not invent purchases just to use the cap.
- Keep the requested total at or below $1,000 and connect each item to a project milestone.

## 5. References
- Use APA in-text citations and a complete APA References list.
- Cite literature on AI-assisted learning, retrieval practice, forgetting, IRT, adaptive testing, and N-of-1 design.
- Cite non-original figures, diagrams, and tables; references are outside the 10-page body limit.

## Page Budget (10-page maximum)

| Component | Pages |
|---|---:|
| Title and abstract | 0.5 |
| Idea: problem, background/theory, current work | 2.0 |
| Proposed solution | 1.0 |
| Plan: approach and technical feasibility | 2.0 |
| Goals and evaluation | 1.0 |
| Resources and logistics | 0.75 |
| Risks and mitigations | 0.75 |
| Timeline | 0.5 |
| Current progress and need for funding | 0.75 |
| Project budget | 0.75 |
| **Total** | **10.0** |

References, cover page, and figures are outside the page budget according to the current THINK FAQ. Confirm updated 2026–2027 formatting rules before final PDF production.
