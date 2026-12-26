# Research Idea

## Research Question

For one learner, how many problems and days does it take to detect whether an AI-assisted study protocol changes durable skill, when learning cannot be undone?

## The Research Gap

Most research on AI-assisted learning measures effects across groups of students. Those results cannot necessarily tell us how AI affects one particular learner. A conventional self-test may also require a large number of problems: my current `power.py` calculation estimates approximately approximately 385 independent problems per arm under a two-independent-proportions approximation to detect a 10-percentage-point gain under its assumptions. Additionally, learning cannot simply be undone. This makes the usual N-of-1 approach of switching between treatments after a washout period difficult to apply, because knowledge gained during one condition can carry into the next.

## What I Have Found So Far

In my current simulations, adaptive retesting reduces estimation error by approximately 6–12% compared with the comparison method, according to my current `comparison.csv` results. This suggests that adaptive measurement may make it possible to estimate an individual learner's performance more efficiently. The improvement may be approaching a theoretical limit, but I have not established that limit yet; I plan to quantify it in a later analysis.

## An Important Limitation

My initial power sweeps found that even relatively large effects were difficult to detect in the simulated experiments. I am investigating whether this reflects a fundamental limitation of one-person learning experiments or a flaw in my simulation assumptions and experimental design.