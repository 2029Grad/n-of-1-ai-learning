# Can One Student Measure Whether AI Helps Them Learn?

### 1. The Question

Can one student figure out whether studying with AI helps them remember and use what they learned, and how many problems does it take to find out?

### 2. Why It Matters

Most studies compare results across many students. That tells us what happens on average, but not necessarily what happens to one particular student. AI might help one student, make little difference to another, or even get in the way. I want to study how we can measure that effect for one person.

### 3. The Problem

A simple test comparing two study methods can require about 385 problems in each group to reliably detect a 10-percentage-point improvement under basic assumptions. With only 30 problems per group, a real improvement that size would usually go unnoticed.

There's another problem: learning doesn't reset between study sessions. Some skill can fade over time, but some of what you learned stays with you. If you switch between study methods, the effects of earlier sessions can carry over. This makes it difficult to tell which method caused an improvement.

### 4. What I Built

I built a computer model of one student. It simulates how the student's skill changes across study sessions, including learning, forgetting, and carryover from previous study methods. I also built a skill estimator and an adaptive test that chooses questions based on what the system still needs to measure.

### 5. Finding 1: The Information Limit

Each question can only tell us so much about a student's skill. My information calculation estimates that, under the current assumptions, ideal adaptive question selection could reduce estimation error by at most **14.8%**. That is equivalent to using about **27.4% fewer questions** for the same measurement precision. This is a theoretical limit under the model, not a result from real students.

### 6. Finding 2: What Still Needs Fixing

My power analysis is not ready to produce a trustworthy answer about how many problems are enough. I diagnosed a measurement ceiling: simulated learners can become more skilled than the available questions and the estimator can represent, making large effects appear smaller than they really are. I also found that randomized-block analyses reject too many null simulations. I am fixing the measurement and statistical problems before rerunning the power analysis.

### 7. What I Need

I'd especially value your thoughts on three questions:

1. Is my research question clear, and does the problem matter?
2. Are my simulated student and study methods realistic enough to test the question?
3. What important weakness or alternative approach am I missing?