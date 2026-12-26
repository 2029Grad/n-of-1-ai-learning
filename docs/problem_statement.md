# Problem Statement

## 1. Research Question

For one learner, how many problems and days does it take to detect whether an AI-assisted study protocol changes durable skill, when learning cannot be undone?

## 2. Why It Matters / What's Known

Much of the research on AI-assisted learning measures effects across groups of students. These studies estimate average effects, but cannot necessarily determine how AI affects one particular learner. Results can also vary with study design and patterns of AI use, making individual-level measurement important.

A simple self-testing design illustrates the measurement challenge. Under a two-independent-proportions approximation, detecting a 10-percentage-point gain from 50% to 60%, with 80% power and a 5% significance level, requires approximately 385 problems per arm. With only 30 problems per arm, the approximate power is much lower. These calculations illustrate why detecting relatively small individual-level effects can require substantial testing.

N-of-1 and replicated-crossover methods provide ways to estimate effects within individuals. However, my literature search suggests that these approaches have not been extensively applied to AI-assisted learning while accounting for persistent learning. Traditional crossover designs often rely on washout periods, but learned knowledge cannot simply be removed between conditions.

This creates a measurement and experimental-design challenge: how can an individual learning experiment distinguish protocol effects from ongoing skill growth, forgetting, and carryover without requiring an impractical number of problems?

## 3. Hypothesis

Adaptive retesting using Item Response Theory (IRT) may improve measurement efficiency compared with fixed binary-outcome testing. I will investigate whether this improvement translates into fewer problems and days needed to detect a treatment effect under equivalent experimental conditions.

My initial expectation is that attempt-first studying retains more skill on unaided retests than AI-first studying. This is a hypothesis to test, not an established result.

## 4. What Would Surprise Me?

- Adaptive IRT retests do not reduce the required number of problems by a meaningful factor. This would challenge the central premise of the project.
- The required sample size depends primarily on assumed forgetting and carryover. This would mean that simulation results alone cannot support a reliable experimental-design recommendation.
- A rising skill trend over time overwhelms the protocol effect even with randomization. This would suggest that the experimental design needs a better way to account for time.

## 5. Definitions

**Durable skill:** Solve rate on an unaided retest of isomorphic variants approximately one week after practice.

**Isomorphic variant:** A problem with the same underlying structure and similar difficulty but different surface details and numbers.

**Difficulty calibration:** A measure of problem difficulty, such as a contest difficulty rating or an IRT difficulty estimate.

**Simulated learner parameters:** Skill growth rate, forgetting rate, per-protocol effect, and per-protocol carryover.

**Power target:** 80% power at a 5% significance level for detecting a 10-percentage-point gain, comparing binary and adaptive measurement designs.

**Own data:** Any data collected from human participants will only be collected after the appropriate school research approval. The simulation and measurement engine can be developed without collecting human-subject data.