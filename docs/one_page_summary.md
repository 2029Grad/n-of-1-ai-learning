# Can One Student Measure Whether AI Helps Them Learn?

### 1. The Question

Can one student figure out whether studying with AI helps them remember and use what they learned, and how many problems and sessions does it take to find out?

### 2. Why It Matters

Most studies compare results across many students. That tells us what happens on average, but not necessarily what happens to one particular student. AI might help one student, make little difference to another, or even get in the way. I want to study how we can measure that effect for one person.

### 3. The Problem

A simple test comparing two study methods can require about 385 problems in each group to reliably detect a 10-percentage-point improvement under basic assumptions. With only 30 problems per group, a real improvement that size would usually go unnoticed.

There's another problem: learning doesn't reset between study sessions. Some skill can fade over time, but some of what you learned stays with you. If you switch between study methods, the effects of earlier sessions can carry over. This makes it difficult to tell which method caused an improvement.

### 4. What I Built

I built a computer model of one student. It simulates how the student's skill changes across study sessions, including learning, forgetting, and carryover from previous study methods. I also built a skill estimator based on Item Response Theory (IRT) and an adaptive test that chooses questions based on what the system still needs to measure.

### 5. Finding 1: The Information Limit

Each question can only tell us so much about a student's skill. My information calculation estimates that, under the current assumptions, ideal adaptive question selection could reduce estimation error by at most **14.8%**. That is equivalent to using about **27.4% fewer questions** for the same measurement precision. This is a theoretical result under the model, not a result from real students.

### 6. Finding 2: Statistical Calibration

I tested whether the statistical methods would incorrectly report an effect when the simulated treatment effect was actually zero. Three combinations passed the project's false-positive calibration target across the tested configurations:

- Randomized study blocks analyzed with levels OLS.
- Randomized study blocks analyzed with paired block comparisons.
- Interleaved study sessions analyzed with trend OLS.

This matters because a power analysis is only useful when its statistical method controls false positives appropriately.

### 7. Finding 3: Small Effects Are Difficult to Detect

I ran a power analysis across 216 configurations, varying the number of study blocks, test questions, schedules, and simulated treatment effects.

Even in the strongest tested configuration, which used 36 blocks, 108 study sessions, and 1,480 retest problems, the system had:

| Simulated effect per session | Statistical power |
|---:|---:|
| 0.08 | 25.0% |
| 0.10 | 40.3% |
| 0.15 | 72.0% |
| 0.20 | 90.0% |
| 0.30 | 99.3% |

The results suggest that the system can detect large effects, but has difficulty detecting smaller ones, even with a substantial number of questions and sessions.

These are simulation results, not evidence that the same effects or detection rates would occur in real students. The exact minimum detectable effect also remains uncertain because the simulation tested a limited set of effect sizes.

### 8. What I Need

I'd especially value your thoughts on three questions:

1. Is my research question clear, and does the problem matter?
2. Are my simulated student, learning dynamics, and study methods realistic enough to test the question?
3. What important weakness or alternative approach am I missing?