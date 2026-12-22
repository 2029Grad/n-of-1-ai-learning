# Literature Search 12/21/2026

**1. 7 Fellows, 7 Fellowships: Why N = 1 Matters in Program Evaluation**
- Traditional medical education evaluations assume that aggregating learner scores accurately reflects a single, uniform training program, but this paper argues that evaluations actually capture unique "learner-program interactions" shaped by each trainee's individual identity. As a result, isolated negative evaluations ("N of 1" outliers) should not be dismissed as statistical noise, since they highlight real, meaningful experiences that aggregate scoring obscures and require educators to rethink how they interpret data and design curricula. 
- individual-level
- Group averages can hide individual learning experiences and individual-level research is important.
**2. Statistical Power of Piecewise Regression Analyses of Single-Case Experimental Studies Addressing Behavior Problems**
- This paper uses computer simulations to investigate how different design choices affect the statistical power of single-case experiments. It finds that the number of measurements, intervention strength, and frequency of the measured behavior can substantially affect whether researchers detect a real effect.
- individual-level
- Individual-level experiments can be scientifically rigorous. The design and number of measurements matter when trying to detect an effect reliably.
**3. Single-Case Design, Analysis, and Quality Assessment for Intervention Research**
- This paper explains how single-case experimental designs work and how they differ from ordinary case studies and large randomized controlled trials. It describes how repeated measurements, manipulation of an intervention, randomization, and replication can make individual-level experiments scientifically rigorous.
- individual-level
- Studying one individual can provide valid experimental evidence. Repeated measurements and controlled interventions can help establish whether an intervention caused a change.
**4. Single-case experimental designs: Characteristics, changes, and challenges**
- Alan Kazdin reviews the development, strengths, and limitations of single-case experimental designs. He explains how these designs help researchers understand behavior and evaluate interventions by examining changes within individuals.
- individual-level
- - Individual-level experiments are an established research tradition. Single-case designs have distinct strengths that complement group-level research.
**5. Item Response Theory, Computerized Adaptive Testing, and PROMIS: Assessment of Physical Function**
- This paper explains how Item Response Theory (IRT) and computerized adaptive testing (CAT) can make assessments more precise and efficient. Instead of giving everyone the same questions, CAT selects questions based on previous responses to estimate each person's ability more accurately.
- individual measurement, group calibrated
- Adaptive testing can estimate an individual's ability using fewer questions. Questions can be selected based on a person's previous responses rather than using a fixed test.
**6. Adaptive measurement of cognitive function based on multidimensional item response theory**
- Researchers developed a computerized adaptive test using multidimensional IRT to measure cognitive abilities across several areas, including memory, language, and executive function. Their simulations showed that an adaptive test using 11 items could produce scores highly correlated with scores from the full item bank, which contained 54 adaptive items.
- individual measurement, group calibrated
- Adaptive IRT can measure ability accurately with substantially fewer questions. Adaptive tests can provide efficient, repeated measurements of an individual's ability.
**7. Challenges and solutions for N-of-1 design studies in health psychology**
- This conceptual review explains why N-of-1 experiments can be useful for understanding how interventions affect individuals rather than relying exclusively on group averages. It identifies important challenges in designing these experiments, including carryover effects, participant adherence, randomization, statistical power, and choosing appropriate analysis methods.
- individual-level
- Group-level averages may not accurately represent how an intervention affects an individual. N-of-1 experiments require careful handling of carryover, randomization, and statistical power to produce reliable conclusions.
**8. Impact of AI Tools on Learning Outcomes: Decreasing Knowledge and Over-Reliance**
- This study investigates how allowing students to use AI affects their learning and understanding in a university operations research course. Its findings suggest that uncontrolled AI use can lead to disengagement and weaker understanding, although the experiment was modified before completion.
- group-level
- AI use may affect genuine understanding, not just immediate assignment performance. Using AI to complete work does not necessarily mean someone has learned the material.
**9. College students' metacognitive awareness of generative-AI reliance: an experimental study of decision confidence and attribution bias**
- This experiment studied how college students make decisions with and without ChatGPT, including whether they recognize when they rely on incorrect AI advice. It found that a short reflection prompt reduced students' acceptance of incorrect AI recommendations, suggesting that how students interact with AI matters.
- group-level
- Different ways of interacting with AI can produce different outcomes. AI reliance does not necessarily reflect genuine understanding or independent judgment.
**10. Effective Personalized AI Tutors via LLM-Guided Reinforcement Learning**
- Researchers developed an AI tutoring platform that uses reinforcement learning to select practice problems based on student-chatbot interactions. In a study involving students across ten high schools, adaptive problem sequencing improved unassisted final exam performance compared with a fixed problem sequence.
- group-level experiment, individualized adaptation
- AI tutoring and the way practice is structured can affect independent learning outcomes. Adaptive problem selection can improve the efficiency of learning and assessment.

# Novelty Check 12/21/2026

**i. Has anyone run single-learner N-of-1 experiments on AI-assisted learning?** 
Based on my search, I found research on both N-of-1 experiments and AI-assisted learning, but I did not find a study that combines the two in the exact way my project proposes. Research on N-of-1 designs, such as Kwasnicka et al. shows that studying one individual over repeated measurements can reveal effects that group averages might hide. Separately, studies on AI-assisted learning have examined how AI affects students' understanding and independent performance, but they generally use groups of students rather than repeatedly testing different AI study methods on one learner. This leaves an opportunity for my project to investigate how different ways of using AI affect one person's ability to independently solve new math problems.
**ii. Has anyone quantified how many problems one learner needs to detect an effect?**
My search found research on statistical power in single-case experiments, including studies showing that the number of measurements and the size of an intervention's effect influence whether an effect can be detected. However, I did not find anything that directly calculates how many math problems one learner needs to detect the effect of different AI-assisted study methods. My initial calculations suggest that a traditional approach using right-or-wrong answers could require approximately 385 problems per condition to detect a 10-percentage-point improvement, making it impractical for a single learner. My project addresses this limitation by exploring whether IRT and adaptive testing can estimate changes in an individual's math ability using fewer, more informative problems.
**iii. Does any N-of-1 power analysis treat learning as irreversible (no washout)?**
I did not find an N-of-1 power analysis in my literature search that specifically treats learning as irreversible, meaning that knowledge gained during one condition cannot simply be removed before the next condition. Existing N-of-1 methodology, including Kwasnicka et al., recognizes carryover effects as an important design challenge, but does not directly address the problem of permanent learning accumulation in the context of AI-assisted education. This matters for my project because learning a math concept in one condition could influence performance in later conditions, making a traditional crossover design with washout periods inappropriate. I therefore want to model learning as a process that accumulates over time, potentially with some forgetting, rather than assuming that each condition starts with a clean slate.

**Nobody has done this.**
