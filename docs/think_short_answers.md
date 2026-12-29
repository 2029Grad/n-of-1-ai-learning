# MIT THINK Short Answers

## A. Why are you interested in THINK and do you feel you are a good fit?
**150–250 words**

**Facts to include:**
- My central question: Does AI-assisted studying help me solve unfamiliar problems independently later, or mainly help me complete the work in front of me?
- The research gap: learning persists, making traditional N-of-1 washout designs difficult; the number of problems needed to detect an individual effect is not established.
- THINK could provide psychometrics mentorship, feedback on my research design, and a community of student researchers.

**Draft (208 words):**

I am interested in MIT THINK because of a question I keep returning to when I study: if I use AI to help me create a study guide or do my Calculus homework, am I really going to do well when I'm tested on it or am I just using it to avoid the work in front of me? 

Answering that for one learner is harder than it looks. Many students, even my friends, make this same choice every day with no way to tell what it is doing for them. Learning persists, so the usual approach of switching conditions with a washout period does not apply. In my search so far, I have not found an established method for deciding how many problems and sessions one person needs to detect an effect.

I built a simulation that models learning, forgetting, and carryover, and compares study schedules and adaptive retests using item response theory. In it, adaptive selection could reduce measurement error by no more than about 15%, and one learner could detect only very large effects.

THINK would let me take the next step: an approved pilot on my own practice, with guidance from a measurement researcher, instead of treating simulated results as proof about real students.

## B. What resources can THINK provide that you do not already have access to in your community?
**100–200 words**

**Facts to include:**
- A mentor experienced in psychometrics, educational measurement, or adaptive testing.
- Guidance on school or institutional review before any human-subject pilot.
- Support with research costs and access to statistical references and a student research cohort.

**Draft (186 words):**

No one around me can tell me whether my measurement model is wrong. I taught myself item response theory from papers, built a Rasch-based measurement system in Python, and I tested my tool with about ten people, but my parents, friends, or even teachers cannot review a psychometric model.

THINK could give me a mentor in psychometrics or educational measurement. I would bring a specific question: whether a single-skill model is adequate for competition math, where algebra, geometry, and number theory problems may measure different skills. I also need guidance on human-subjects review before any learner pilot, so that a future study stays inside approved boundaries.

THINK funding would help me access two reference books and cloud computing for larger simulations. Item Response Theory would strengthen my understanding of Rasch measurement, while Statistical Rethinking would improve my Bayesian analysis. Cloud computing would let me run simulation sweeps in parallel. I also need a psychometrics mentor to review my measurement model and guide me through the school research-review process before any human-subject pilot. These resources would help me make the project more rigorous and evaluate its limitations.

## C. Interest: academic background, personal interest, previous research experience.
**150–250 words**

**Facts to include:**
- Academic interests in mathematics, physics, and computer science; debate has developed my argumentation and evidence evaluation.
- Personal motivation from using AI while studying and wanting to measure durable, independent learning.
- Project work: literature review, Python learner simulation, experimental schedules, Rasch retesting, code tests, null calibration, and power simulations.

**Draft (193 words):**

I am drawn to math and computer science because they let me test an idea against reality. I compete in MathLeague each month, and last year I qualified for states and finished one spot short of Nationals. Speech and debate taught me the other half: to expect the strongest objection to my claim. I now apply that to my own work by identifying five major objections to my study and evaluating each against evidence.

This project grew out of my own experience studying with AI. I wanted to know whether AI-assisted practice builds durable learning that transfers to unfamiliar problems. After reviewing work on N-of-1 experiments and adaptive testing, I built a Python simulation of one learner whose skill grows, fades, and carries over between study methods. My first power results looked wrong, so I traced the problem to a measurement ceiling in my own simulation and rebuilt my analysis around effect sizes the model can actually measure. These are preliminary simulation results, not evidence that the same effects occur in real learners.

This is my first independent research project. I also built a practice tool and tested it with about ten people.

## D. Qualifications: current skills and skills needed to complete the project.
**100–200 words**
**Facts to include:**
- Current skills: Python, simulation, experimental-design implementation, Rasch-based adaptive retesting, statistical analysis, and testing code.
- Skills to develop: formal psychometrics and educational measurement.
- Further needs: mixed-effects or Bayesian modeling and the IRB/school research-review process.

**Draft (172 words):**

I can use Python to build and test a research simulation from scratch. I wrote the learner model (forgetting, carryover), the Rasch-based adaptive retesting, and the analysis code, compared blocked, randomized-block, and interleaved schedules, and checked the work with automated tests and 1,000-run null simulations. When my first power results looked wrong, I found the cause myself.

What I still need to learn is how to make the measurement defensible. I need formal psychometrics, especially knowing when an item response theory model and adaptive item selection are justified. I have used basic Bayesian regression, but my own checks showed its probabilities were poorly calibrated, and I need to learn how to fix that. I also want to learn mixed-effects models for repeated measurements and how to estimate uncertainty for a single learner. 

I also need to learn how to write a protocol that keeps a pilot safe and approvable by my school. I can build and test the computational system, but I need expert guidance to make the research design hold up.