---
title: "AQ10.5: Activity Questions 5 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 10"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 10
question_types: {"Multiple choice (select all that apply)": 3, "Single choice": 5, "Code / long answer": 2}
answer_key: false
qid: "MLT W10 #172"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=198"
---

# AQ10.5: Activity Questions 5 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Type:** Activity Questions · **Questions:** 10

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W10 #172 Q1 — Question 1 / 10 (1 mark) — Multiple choice (select all that apply)

Consider the primal problem:

$\min \limits_{\mathbf{w}}\ \left[ \max \limits_{\alpha \geq 0}\ f(\mathbf{w}) + \alpha g(\mathbf{w}) \right]$

If $\mathbf{w}^*$ is the primal solution, which of the following statements are true?

![screenshot of Q1](screenshots/q01.png)

- **A.** The optimal value of the objective function is $f(\mathbf{w}^*)$
- **B.** Insufficient information to determine the optimal value of the objective function; we also need to know the value of $\alpha$
- **C.** $g(\mathbf{w}^{*}) = 0$
- **D.** $g(\mathbf{w}^{*}) > 0$
- **E.** $g(\mathbf{w}^{*}) \leq 0$

---

## MLT W10 #172 Q2 — Question 2 / 10 (1 mark) — Multiple choice (select all that apply)

Consider the dual problem:

$\max \limits_{\alpha \geq 0} \ \left[ \min \limits_{\mathbf{w}} \ f(\mathbf{w}) + \alpha g(\mathbf{w}) \right]$

If $\alpha^*$ is the dual solution, which of the following statements are true?

![screenshot of Q2](screenshots/q02.png)

- **A.** The optimal value of the objective function is $f(\mathbf{w}) + \alpha g(\mathbf{w})$, where $\mathbf{w}$ is an arbitrary vector in $\mathbb{R}^{d}$
- **B.** The optimal value of the objective function is $\min \limits_{\mathbf{w}} \ f(\mathbf{w}) + \alpha g(\mathbf{w})$, where $\alpha$ is some arbitrary real number greater than zero
- **C.** The optimal value of the objective function is $\min \limits_{\mathbf{w}} \ f(\mathbf{w}) + \alpha^{*} g(\mathbf{w})$
- **D.** $\alpha^{*} \geq 0$

---

## MLT W10 #172 Q3 — Question 3 / 10 (1 mark) — Single choice

If $\mathbf{w}^{*}$ and $\alpha^{*}$ are optimal for the primal and dual problems, then which of the following represents the complementary slackness condition?

![screenshot of Q3](screenshots/q03.png)

- **A.** $g(\mathbf{w}^{*}) \leq 0$
- **B.** $\alpha^{*} \geq 0$
- **C.** $\alpha^{*} g(\mathbf{w}^{*}) = 0$

---

## MLT W10 #172 Q4 — Question 4 / 10 (1 mark) — Multiple choice (select all that apply)

Using the complementary slackness condition satisfied by the primal and dual solutions $\mathbf{w}^*$ and $\alpha^{*}$, select all true statements concerning the following optimization problem.

$\min \limits_{\mathbf{w}}\ L(\mathbf{w}, \alpha^{*})$

Here, $L(\mathbf{w}, \alpha^{*})$ is the Lagrangian evaluated at some $\mathbf{w} \in \mathbb{R}^{d}$ and $\alpha^{*}$.

![screenshot of Q4](screenshots/q04.png)

- **A.** $f(\mathbf{w}^{*}) = \min \limits_{\mathbf{w}}\ L(\mathbf{w}, \alpha^{*})$
- **B.** $L(\mathbf{w}^{*}, \alpha^{*}) = f(\mathbf{w}^{*})$
- **C.** $\mathbf{w}^{*}$ solves the given optimization problem
- **D.** $\nabla_{\mathbf{w}} L(\mathbf{w}, \alpha^{*})\ |_{\mathbf{w}^*} = 0$

---

## MLT W10 #172 Q5 — Question 5 / 10 (1 mark) — Single choice

In the context of SVMs, if $\alpha_i^{*} > 0$ for the $i^{th}$ data-point, which of the following statements is true?

![screenshot of Q5](screenshots/q05.png)

- **A.** $\mathbf{w^{*}}^T \mathbf{x}_i = 1$
- **B.** $\mathbf{w^{*}}^T \mathbf{x}_i = -1$
- **C.** $(\mathbf{w^{*}}^T \mathbf{x}_i)y_i = 1$

---

## MLT W10 #172 Q6 — Question 6 / 10 (1 mark) — Code / long answer

Consider the following set:

$M = \{i\ |\ (\mathbf{w^{*}}^T \mathbf{x}_i)y_i > 1 \}$

In words, $M$ has the set of indices of the data-points for which $(\mathbf{w^{*}}^T \mathbf{x}_i) y_i > 1$. What is the value of the following expression?

$\sum \limits_{i \in M} \alpha_i^{*}$

![screenshot of Q6](screenshots/q06.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #172 Q7 — Question 7 / 10 (1 mark) — Code / long answer

How many points lie in the region between the two supporting planes $\mathbf{w^{*}}^{T} \mathbf{x} = -1$ and $\mathbf{w^{*}}^T \mathbf{x} = 1$? Note that we are not talking about the points that lie on the supporting planes.

![screenshot of Q7](screenshots/q07.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #172 Q8 — Question 8 / 10 (1 mark) — Single choice

An SVM has been trained for a binary classification problem with linearly separable data. The optimal solution of the dual is given by $\boldsymbol{\alpha}^{*}$. What is the predicted label for a test-point $\mathbf{x}_{\text{test}}$?

![screenshot of Q8](screenshots/q08.png)

- **A.** $\sum \limits_{i = 1}^{n} \alpha_i^{*} (\mathbf{x}_i^T \mathbf{x}_{\text{test}}) y_i$
- **B.** $\text{sign}\left( \sum \limits_{i = 1}^{n} \alpha_i^{*} \cdot (\mathbf{x}_i^T \mathbf{x}_{\text{test}}) \cdot y_i \right)$

---

## MLT W10 #172 Q9 — Question 9 / 10 (1 mark) — Single choice

A kernel-SVM has been trained for a binary classification problem with kernel $k: \mathbb{R}^{d \times d} \rightarrow \mathbb{R}$. The optimal solution of the dual is given by $\boldsymbol{\alpha}^{*}$. What is the predicted label for a test-point $\mathbf{x}_{\text{test}}$?

![screenshot of Q9](screenshots/q09.png)

- **A.** $\sum \limits_{i = 1}^{n} \alpha_i^{*} (\mathbf{x}_i^T \mathbf{x}_{\text{test}}) y_i$
- **B.** $\sum \limits_{i = 1}^{n} \alpha_i^{*} \cdot k(\mathbf{x}_i, \mathbf{x}_{\text{test}}) \cdot y_i$
- **C.** $\text{sign}\left( \sum \limits_{i = 1}^{n} \alpha_i^{*} \cdot k(\mathbf{x}_i, \mathbf{x}_{\text{test}}) \cdot y_i \right)$

---

## MLT W10 #172 Q10 — Question 10 / 10 (1 mark) — Single choice

Is the following statement true or false?

Kernel-SVM is the right solution to overcome the problem of outlliers in a dataset that is otherwise linearly separable.

![screenshot of Q10](screenshots/q10.png)

- **A.** True
- **B.** False

---
