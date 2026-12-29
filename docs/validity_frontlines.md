# Validity Frontlines

## Central Claim

This project investigates whether adaptive Rasch-based retesting, combined with an experimental schedule that accounts for persistent learning, can help one learner measure changes in durable mathematical skill using fewer problems than traditional fixed testing. The current evidence establishes simulation-based feasibility and identifies important limitations; it does not establish that the method works for real learners.

## Objection 1: The simulated learner is too simple to represent real learning.

**Objection:** The simulator assumes a particular pattern of learning, forgetting, and carryover. Real learning may be more complicated, with differences across topics, uneven progress, and interactions between study methods. Results from this model may therefore fail to predict what happens to an actual learner.

**Answer:** The simulation is intended to test the statistical behavior of a clearly specified model, not to claim that every learner follows its assumptions. The project explicitly models baseline learning, forgetting, protocol effects, and carryover. Its conclusions are conditional on those assumptions, and the proposed pilot is intended to examine whether the approach is useful in practice.

**Evidence:** The learner model explicitly includes forgetting and carryover. The project also identifies model assumptions and generalizability as limitations in `results_v1.md`.

**Status:** PARTIALLY ADDRESSED. The model includes important learning dynamics, but its assumptions have not been validated against human learning data.

## Objection 2: A single-skill Rasch model may not measure mathematical ability adequately.

**Objection:** Mathematics includes different skills, such as algebra, geometry, and number theory. A single latent ability estimate may combine distinct abilities and produce misleading estimates if the item bank measures several different dimensions.

**Answer:** This is a central measurement question rather than an assumption that the project can simply ignore. The proposed measurement model needs to be evaluated against the actual domain and item bank. A psychometrics mentor could help determine whether a single-skill model is defensible or whether a multidimensional model is necessary.

**Evidence:** Fries et al. (2014) describes IRT and computerized adaptive testing, while Gibbons et al. (2024) provides an example of multidimensional IRT for adaptive cognitive measurement. Neither source establishes that this project's single-skill math model is valid.

**Status:** UNRESOLVED. Requires expert review and further validation of the item bank and measurement model.

## Objection 3: Better measurement precision does not necessarily mean greater statistical power.

**Objection:** Adaptive testing might estimate ability more precisely without making it substantially easier to detect a difference between study protocols. A theoretical reduction in measurement error does not prove that fewer problems are needed to detect a treatment effect.

**Answer:** The project treats measurement accuracy and statistical power as separate outcomes. The information calculation gives a theoretical upper bound on the potential measurement benefit. The power simulations separately evaluate whether that benefit translates into more reliable treatment-effect detection. The preliminary results show that detecting smaller effects remains difficult.

**Evidence:** Under the simulated item-difficulty distribution, the information calculation found a maximum estimation-error reduction of 14.79%, equivalent to 27.39% fewer problems for the same precision. However, the strongest tested power configuration achieved 25.0% power at an effect of 0.08 and 90.0% at 0.20. These are simulation results, not human validation.

**Status:** ADDRESSED IN THE SIMULATION DESIGN, BUT THE PRACTICAL BENEFIT REMAINS UNPROVEN. The distinction is explicitly evaluated, but the results do not establish that adaptive measurement makes real-world experiments substantially shorter.

## Objection 4: Carryover makes it difficult to separate the effects of different study protocols.

**Objection:** Learning from one study condition can persist into later conditions. If a learner completes one protocol first, the resulting knowledge may influence performance during the next protocol. This makes ordinary crossover designs and washout assumptions inappropriate.

**Answer:** The project models persistent learning and includes carryover from the previous protocol. It compares blocked, randomized-block, and interleaved schedules rather than assuming that the learner returns to an unchanged baseline. Randomized-block paired comparisons are used because each pair contains both experimental conditions.

**Evidence:** The learner update includes a carryover term. In the additional randomized-block paired-comparison null simulations, false-positive rates were 5.6%, 4.2%, 4.0%, and 4.8% across the tested combinations of 24 or 36 blocks and 20 or 40 retest problems. All were within the prespecified 3.5%–6.5% range.

**Status:** PARTIALLY ADDRESSED. The tested null simulations support calibration under these configurations, but they do not prove that carryover is fully controlled when treatment effects are present or that the model captures every real learning interaction.

## Objection 5: A pilot involving one learner cannot establish that the method works for other students.

**Objection:** An individual experiment can provide information about one person's learning, but it cannot establish that the same effects or measurement properties apply to other learners. If the researcher is also the participant, expectations and lack of blinding may introduce additional bias.

**Answer:** The project is explicitly an N-of-1 investigation. Its primary goal is to evaluate measurement and experimental-design methods for an individual learner, not to estimate an average effect across students. A supervised pilot would be used to examine whether the method can be implemented and whether the observed data are consistent with the simulation assumptions. Any conclusions would be limited to that learner.

**Evidence:** The current results are entirely simulation-based, and no human learning outcomes have been collected. The proposal identifies lack of blinding as a limitation and plans to use randomized protocol order, standardized procedures, and automated recording where possible.

**Status:** ADDRESSED AS A LIMITATION, NOT ELIMINATED. The project will not claim that one learner's results generalize to other students.

## Overall Assessment

The strongest current evidence concerns the computational behavior of the proposed design: the learner simulator includes persistent learning and carryover, the randomized-block paired-comparison method passed the tested null calibration checks, and the power sweep quantifies how difficult it is to detect smaller effects. The largest unresolved issues concern whether the learning model and Rasch measurement assumptions adequately represent real mathematical learning.

The project should therefore be presented as a simulation-first investigation with a possible supervised pilot, not as a validated adaptive testing system. Any human pilot will depend on the required school research approval and supervision.