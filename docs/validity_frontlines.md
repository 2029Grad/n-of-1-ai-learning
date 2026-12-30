# Validity Frontlines

## Central Claim

This project investigates whether adaptive Rasch retesting and randomized experimental schedules can help one learner measure changes in durable mathematical skill with fewer problems. Because learning persists across sessions, the design must account for natural improvement and carryover rather than assuming that skill returns to baseline. Current results support the statistical behavior of the design under specified simulation assumptions, but do not establish that it works for real learners.

## NEG 1: The learner's skill would rise on its own, even without the experimental protocol.

**Objection:** A learner naturally improves through practice over time. If performance increases during the experiment, that improvement could be mistaken for an effect of the study protocol. A simple comparison of scores before and after a condition would not distinguish the protocol's effect from ordinary learning.

**ANSWER:** The simulator explicitly includes baseline learning that declines over time, as well as forgetting. The experiment compares randomized blocks containing both conditions, and the paired analysis compares the two conditions within each pair. Randomizing their order helps prevent one condition from consistently occurring later, when natural learning may be different. However, this does not guarantee that every possible learning trend is controlled.

**EVIDENCE:** `src/learner.py` includes the baseline learning term \(g_0e^{-\lambda s}\) and forgetting. `src/analyze.py` implements `paired_pairs`, which compares one full A block with one full B block in each pair. In `results_v1.md`, the additional null simulations for randomized-block paired comparisons produced false-positive rates of 4.0%–5.6%, within the prespecified 3.5%–6.5% range.

**STATUS:** PARTIALLY ADDRESSED. Randomized order and paired comparisons help control natural improvement under the simulated conditions. More complex real-world learning trends could still bias the comparison.

## NEG 2: Carryover contaminates the comparison between study protocols.

**Objection:** Learning from one protocol may persist into later sessions. If one condition improves skill, that improvement can affect performance during the next condition. The two conditions are therefore not independent, and a traditional washout period may not remove the effect of earlier learning.

**ANSWER:** The project does not assume that learning can be undone. The learner model includes a carryover term from the previous protocol, and the design compares blocked, randomized-block, and interleaved schedules. Randomizing the order of paired blocks helps balance which condition comes first. Nevertheless, including carryover in the simulator does not prove that the analysis fully separates carryover from the current protocol's effect.

**EVIDENCE:** `src/learner.py` includes the term \(c\delta_{p_{s-1}}\), with a default carryover parameter of 0.3. `src/experiment.py` generates the experimental schedule and simulates the resulting skill trajectory. The null calibration results in `results_v1.md` show acceptable false-positive rates for randomized-block paired comparisons under the tested simulator settings.

**STATUS:** PARTIALLY ADDRESSED. Carryover is represented in the simulation and tested under null conditions, but its effect on real learning and treatment-effect estimates remains uncertain.

## NEG 3: The learning or measurement model is wrong.

**Objection:** Real learning may not follow the simulator's assumed pattern of baseline gains, forgetting, and carryover. Mathematical ability may also involve multiple distinct skills rather than one latent ability measured by a single Rasch model. If these assumptions are wrong, the estimated effects and power calculations may not describe an actual learner.

**ANSWER:** The simulator is a testable starting model, not a claim that all learning follows one equation. The project will examine sensitivity to different learning and carryover assumptions and evaluate model fit. The measurement model also needs expert review to determine whether a single-skill Rasch model is appropriate for the selected mathematics content or whether a multidimensional model is needed.

**EVIDENCE:** `src/learner.py` specifies the learning, forgetting, and carryover assumptions. `src/experiment.py` uses Rasch-based adaptive retesting. `results_v1.md`, Section 6, explicitly states that all results are conditional on the simulator's assumptions and have not been validated on human learners. The proposal's Phase 2 includes additional model-misfit checks; Gibbons et al. (2024) provides an example of multidimensional IRT.

**STATUS:** UNRESOLVED. The model is implemented and its assumptions are documented, but it has not been validated against real learning data. Expert review and further sensitivity testing are necessary.

## NEG 4: You know which protocol you are using, so expectations could bias the results.

**Objection:** The researcher is also the learner and will know which study method is being used. Expectations about a protocol could affect effort, attention, or how consistently the procedures are followed. Automated scoring cannot eliminate every source of expectation bias.

**ANSWER:** Full blinding is not practical for this individual study. The project can reduce some avoidable bias by randomizing protocol order, standardizing session procedures, using unaided retests, and automating the recording of responses and timing where possible. The researcher will still know the condition, so this limitation must be reported rather than presented as solved.

**EVIDENCE:** `docs/think_proposal.md`, Section 4.4, identifies lack of blinding as a risk and lists randomization, standardized procedures, and automated recording as mitigations. Section 3.3 specifies a timer, protocol field, and unaided-retest flag for the data-collection tool.

**STATUS:** NOT ELIMINATED. The design can standardize procedures and reduce some recording bias, but the learner cannot be blinded to the study protocol.

## NEG 5: One person's results cannot establish that the method works for other learners.

**Objection:** A single-learner experiment cannot show that the same effects, measurement properties, or study-method benefits apply to other students. Individual differences in prior knowledge, learning rate, and response to AI assistance could make the results specific to one person.

**ANSWER:** The project is deliberately an N-of-1 investigation. Its primary question concerns measuring change within one learner, not estimating an average effect across a population. A pilot can evaluate feasibility and whether observed data are consistent with the simulation assumptions. It cannot establish general effectiveness or generalizability to other students.

**EVIDENCE:** `docs/think_proposal.md`, Sections 2.3 and 8, define the project around one learner. `results_v1.md` states that no human learning data have been collected. The proposal's Phase 3 describes a supervised pilot using the researcher's own practice logs.

**STATUS:** ACCEPTED LIMITATION. The project will restrict its conclusions to the individual learner and will not claim that one person's results generalize to other students.

## Overall Assessment

The strongest evidence currently concerns the behavior of the proposed design inside the simulator. The learner model represents baseline improvement, forgetting, and carryover; randomized-block paired comparisons passed the tested null-calibration checks; and the power sweep shows that detecting smaller effects remains difficult. The largest unresolved questions are whether the simulator represents real learning accurately and whether a single-skill Rasch model is appropriate for the selected mathematics content.

The proposed eight-block pilot should be treated as a feasibility study, not as a confirmatory test with demonstrated 80% power. The strongest tested simulation configuration required 36 blocks, 108 sessions, and 1,480 retest problems to achieve 90% power at an effect of 0.20. Any human pilot will depend on the required school research approval and supervision.

The project is therefore a simulation-first investigation of an individual measurement problem, not a validated adaptive testing system.
