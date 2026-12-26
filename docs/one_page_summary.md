# Can One Student Measure Whether AI Helps Them Learn?

### 1. The Questions

Can one student figure out whether studying with AI helps them remember and use what they learned, and how many problems does it take to find out?

### 2. Why It Matters

Most studies compare results across many students. That tells us what happens on average, but not necessarily what happens to one particular student. AI might help one student, make little difference to another, or even get in the way. I want to study how we can measure that effect for one person.

### 3. The Problem

A simple test comparing two study methods can require about 385 problems in each group to reliably detect a 10-percentage-point improvement under basic assumptions. With only 30 problems per group, a real improvement that size would usually go unnoticed. There's another problem: learning doesn't reset between study sessions. Some skill can fade over time, but some of what you learned stays with you. If you switch from studying with AI to studying without it, the effects of the earlier sessions can carry over. This makes it difficult to tell which study method caused an improvement.

### 4. What I Built

I built a computer model of one student. It simulates how the student's skill changes across study sessions using different study methods. I also built a system that estimates the student's skill and an adaptive test that chooses questions based on what the system still needs to measure. This lets me compare ordinary testing with adaptive testing without needing to begin with a human experiment.

### 5. Finding 1

Each question can only tell us so much about a student's skill. Choosing questions more carefully helps, but under my current model, it can reduce measurement error by only about 13%. That puts a limit on how much smarter question selection alone can help.

### 6. Finding 1

In my latest simulations, only 1 of 27 tested settings reached 80% power. That setting needed an effect of about 0.90 on the model's effect scale, 8 study blocks of 3 days each, and 20 retest questions at 9 checkpoints: 180 retest questions over 24 days. This is a preliminary result from one particular simulated learner setting, not a general answer for real students. It shows how difficult the measurement problem may be.

### 7. What I Need

I'd especially value your thoughts on three questions:

1. Is my research question clear, and does the problem matter?
2. Are my simulated student and study methods realistic enough to test the question?
3. What important weakness or alternative approach am I missing?