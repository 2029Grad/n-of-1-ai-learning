# Research Idea

## Research Question

For one learner, how many problems and days does it take to detect whether an AI-assisted study protocol changes durable skill, when learning cannot be undone?

## The Research Gap

Most research on AI-assisted learning measures effects across groups of students. Those results cannot necessarily tell us how AI affects one particular learner. A conventional self-test may also require a large number of problems: my current `power.py` calculation estimates approximately 385 independent problems per arm under a two-independent-proportions approximation to detect a 10-percentage-point gain under its assumptions. Additionally, learning cannot simply be undone. This makes the usual N-of-1 approach of switching between treatments after a washout period difficult to apply, because knowledge gained during one condition can carry into the next.

## What I Have Found So Far

In my initial fixed-versus-adaptive retest comparison, adaptive retesting reduced mean absolute estimation error by approximately 6–12% across the tested retest lengths.

A separate Fisher-information calculation gives a theoretical benchmark for the benefit of adaptive item selection. Under the specified distribution of item difficulties, the maximum possible reduction in estimation error is approximately **14.8%**. This is equivalent to approximately **27.4% fewer problems** for the same measurement precision. This is a theoretical information bound under the model's assumptions, not an observed improvement in real learners.

## An Important Limitation

My initial power sweeps produced unreliable results. I diagnosed a measurement-ceiling artifact: simulated learners can exceed the difficulty range of the item bank and the ability estimator's bounded range. As a result, large true learning effects were underestimated. I am expanding the measurement range and item bank to address this problem.

There is also an unresolved statistical issue. Initial null simulations showed false-positive rates of 8.4–9.0% for randomized-block analyses, above the intended 5% level. The interleaved naive block comparison was not evaluated as a valid analysis; its trend-OLS result was 5.0% in the initial check. I need to investigate and recalibrate the analysis before rerunning the power sweeps. Until then, I will not treat the current minimum-detectable-effect estimates as reliable.