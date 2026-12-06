---
title: "AQ10.2: Activity Questions 2 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 10"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 6
question_types: {"Multiple choice (select all that apply)": 2, "Single choice": 3, "Code / long answer": 1}
answer_key: false
qid: "MLT W10 #166"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=192"
---

# AQ10.2: Activity Questions 2 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Type:** Activity Questions · **Questions:** 6

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W10 #166 Q1 — Question 1 / 6 (1 mark) — Multiple choice (select all that apply)

What are the constraints for the data-point $(x_i, y_i)$ given a linearly separable data with $\gamma$ margin? Exactly two options are correct. The two correct options are equivalent ways of formulating the same constraint.

![screenshot of Q1](screenshots/q01.png)

- **A.** $(\mathbf{w}^T \mathbf{x}_i)y_i \geq \gamma$
- **B.** $\begin{aligned} \mathbf{w}^T \mathbf{x_i} &\geq \gamma,\quad \text{ if }\ y_i = 1\\ \mathbf{w}^T \mathbf{x_i} &\geq \gamma,\quad \text{ if }\ y_i = -1 \end{aligned}$
- **C.** $\begin{aligned} \mathbf{w}^T \mathbf{x_i} &\geq \gamma,\quad \text{ if }\ y_i = 1\\ \mathbf{w}^T \mathbf{x_i} &\leq \gamma,\quad \text{ if }\ y_i = -1 \end{aligned}$
- **D.** $\begin{aligned} \mathbf{w}^T \mathbf{x_i} &\leq \gamma,\quad \text{ if }\ y_i = 1\\ \mathbf{w}^T \mathbf{x_i} &\leq \gamma,\quad \text{ if }\ y_i = -1 \end{aligned}$
- **E.** $\begin{aligned} \mathbf{w}^T \mathbf{x_i} &\geq \gamma,\quad \ \ \ \text{ if }\ y_i = 1\\ \mathbf{w}^T \mathbf{x_i} &\leq -\gamma,\quad \text{ if }\ y_i = -1 \end{aligned}$

---

## MLT W10 #166 Q2 — Question 2 / 6 (1 mark) — Multiple choice (select all that apply)

Select all true statements.

![screenshot of Q2](screenshots/q02.png)

- **A.** $\mathbf{w}^T \mathbf{x} = 0$ is the equation of a hyperplane passing through the origin.
- **B.** $\mathbf{w}^T \mathbf{x} = \gamma$ is the equation of a hyperplane parallel to the one given in option-(a)
- **C.** $(2\mathbf{w})^T \mathbf{x} = 2 \cdot \gamma$ is the same hyperplane as the one given option-(b)

---

## MLT W10 #166 Q3 — Question 3 / 6 (1 mark) — Single choice

What is the optimal value of $\gamma^{*}$ for the following optimization problem?

$\max \limits_{\mathbf{w}, \gamma}\quad \gamma\\ \text{sub. to}\quad (\mathbf{w}^T \mathbf{x}_i) y_i \geq \gamma$

![screenshot of Q3](screenshots/q03.png)

- **A.** It is the $\gamma$ corresponding to the classifier that has the maximum margin (width).
- **B.** $0$
- **C.** $1$
- **D.** $\infty$

---

## MLT W10 #166 Q4 — Question 4 / 6 (1 mark) — Code / long answer

What is the width (distance) between the two bounding planes $\mathbf{w}^T \mathbf{x} = -1$ and $\mathbf{w}^T \mathbf{x} = 1$ for $\mathbf{w} = [1 \quad \sqrt{2} \quad -\sqrt{13}]^T$?

Note: the exact value of the width is different from the solution to the optimization problem that is discussed in the lecture.

![screenshot of Q4](screenshots/q04.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #166 Q5 — Question 5 / 6 (1 mark) — Single choice

If we have two classifiers $\mathbf{w}_1$ and $\mathbf{w}_2$ with $||\mathbf{w}_1||^2 > ||\mathbf{w}_2||^2$, what can you say about their corresponding widths?

![screenshot of Q5](screenshots/q05.png)

- **A.** The first classifier will have a wider width.
- **B.** The second classifier will have a wider width.
- **C.** The two classifiers will have equal width.

---

## MLT W10 #166 Q6 — Question 6 / 6 (1 mark) — Single choice

What is the final form of the optimization problem for the max-margin classifier?

![screenshot of Q6](screenshots/q06.png)

- **A.** $\max \limits_{\mathbf{w}}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2$
- **B.** $\min \limits_{\mathbf{w}}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2$
- **C.** $\min \limits_{\mathbf{w}}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2\\ \text{sub. to} \quad (\mathbf{w}^T \mathbf{x}_i) \cdot y_i \geq 1, \quad \forall i$
- **D.** $\min \limits_{\mathbf{w}, \gamma}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2\\ \text{sub. to} \quad (\mathbf{w}^T \mathbf{x}_i) \cdot y_i \geq \gamma, \quad \forall i$

---
