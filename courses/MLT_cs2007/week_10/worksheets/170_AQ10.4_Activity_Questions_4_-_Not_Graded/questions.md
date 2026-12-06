---
title: "AQ10.4: Activity Questions 4 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 10"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 9
question_types: {"Single choice": 5, "Multiple choice (select all that apply)": 4}
answer_key: false
qid: "MLT W10 #170"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=196"
---

# AQ10.4: Activity Questions 4 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Type:** Activity Questions · **Questions:** 9

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W10 #170 Q1 — Question 1 / 9 (1 mark) — Single choice

Consider:

S1: $f(\mathbf{w}) = \mathbf{w}^T \mathbf{w}$ is a convex function

S2: $g_i(\mathbf{w}) = 1 - (\mathbf{w}^T \mathbf{x}_i) y_i$ is a convex function

![screenshot of Q1](screenshots/q01.png)

- **A.** S1 is true but S2 is false
- **B.** S1 is false but S2 is true
- **C.** Both S1 and S2 are true
- **D.** Both S1 and S2 are false

---

## MLT W10 #170 Q2 — Question 2 / 9 (1 mark) — Multiple choice (select all that apply)

Consider:

$\min \limits_{\mathbf{w}} \quad \cfrac{1}{2} \cdot \mathbf{||w||}^2\\\\ \text{sub. to}\quad (\mathbf{w}^T \mathbf{x}_i)y_i \geq 1, \quad 1 \leq i \leq n$

Select all formulations equivalent to this.

![screenshot of Q2](screenshots/q02.png)

- **A.** $\min \limits_{\mathbf{w}} \left[ \max \limits_{\boldsymbol{\alpha} \geq 0}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2 + \sum \limits_{i = 1}^{n} \alpha_i \cdot \left[1 - (\mathbf{w}^T \mathbf{x}_i)y_i \right] \right]$
- **B.** $\max \limits_{\mathbf{w}} \left[ \min \limits_{\boldsymbol{\alpha} \geq 0}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2 + \sum \limits_{i = 1}^{n} \alpha_i \cdot \left[1 - (\mathbf{w}^T \mathbf{x}_i)y_i \right] \right]$
- **C.** $\max \limits_{\boldsymbol{\alpha} \geq 0} \left[ \min \limits_{\mathbf{w}}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2 + \sum \limits_{i = 1}^{n} \alpha_i \cdot \left[1 - (\mathbf{w}^T \mathbf{x}_i)y_i \right] \right]$
- **D.** $\min \limits_{\boldsymbol{\alpha} \geq 0} \left[ \max \limits_{\mathbf{w}}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2 + \sum \limits_{i = 1}^{n} \alpha_i \cdot \left[1 - (\mathbf{w}^T \mathbf{x}_i)y_i \right] \right]$

---

## MLT W10 #170 Q3 — Question 3 / 9 (1 mark) — Single choice

Is the following statement true or false?

For a given $\boldsymbol{\alpha}$, the $\mathbf{w}_{\boldsymbol{\alpha}}^{*}$ is a linear combination of the data-points.

![screenshot of Q3](screenshots/q03.png)

- **A.** True
- **B.** False

---

## MLT W10 #170 Q4 — Question 4 / 9 (1 mark) — Single choice

Show that the following expressions for $\mathbf{w}^{*}_{\boldsymbol{\alpha}} $ are equivalent:

Expression-1

$\sum \limits_{i = 1}^{n} \alpha_i \mathbf{x_i} y_i$

Expression-2

$\begin{bmatrix} \Large\vert & & \Large\vert\\ \mathbf{x}_1 & \cdots & \mathbf{x}_n\\ \Large\vert & & \Large\vert\\ \end{bmatrix} \begin{bmatrix} y_1 & & \large{0}\\ & \ddots &\\ \large{0} & & y_n \end{bmatrix} \begin{bmatrix} \alpha_1\\ \large\vdots\\ \alpha_n \end{bmatrix}$

Were you able to prove this?

![screenshot of Q4](screenshots/q04.png)

- **A.** Yes
- **B.** No

---

## MLT W10 #170 Q5 — Question 5 / 9 (1 mark) — Single choice

Show that the objective function of the dual has the form:

$\boldsymbol{\alpha}^T \mathbf{1} - \cfrac{1}{2} \cdot \boldsymbol{\alpha}^T(\mathbf{Y}^T \mathbf{X}^T \mathbf{X} \mathbf{Y}) \boldsymbol{\alpha}$

Were you able to derive this?

![screenshot of Q5](screenshots/q05.png)

- **A.** Yes
- **B.** No

---

## MLT W10 #170 Q6 — Question 6 / 9 (1 mark) — Multiple choice (select all that apply)

Which of the following statements about the matrix $\mathbf{Y}^T \mathbf{X}^T \mathbf{X} \mathbf{Y}$ are true?

![screenshot of Q6](screenshots/q06.png)

- **A.** It has dimensions is $n \times n$
- **B.** It has dimensions $d \times d$
- **C.** It is a symmetric matrix, but we cannot comment on its positive semi-definiteness
- **D.** It is a symmetric, positive semi-definite matrix

---

## MLT W10 #170 Q7 — Question 7 / 9 (1 mark) — Multiple choice (select all that apply)

What is the dimensionality of the space over which you are searching in the case of the primal and dual problems?

![screenshot of Q7](screenshots/q07.png)

- **A.** The search space has dimension $d$ for the primal problem.
- **B.** The search space has dimension $n$ for the primal problem.
- **C.** The search space has dimension $d$ for the dual problem.
- **D.** The search space has dimension $n$ for the dual problem.

---

## MLT W10 #170 Q8 — Question 8 / 9 (1 mark) — Single choice

In which of the following scenarios is solving the dual problem using gradient based techniques computationally more advantageous?

![screenshot of Q8](screenshots/q08.png)

- **A.** $n \gg d$
- **B.** $n \ll d$

---

## MLT W10 #170 Q9 — Question 9 / 9 (1 mark) — Multiple choice (select all that apply)

Consider the expression for optimal $\mathbf{w}^{*}$:

$\mathbf{w}^{*} = \sum \limits_{i = 1}^{n} \alpha_i^{*} \mathbf{x}_i y_i$

Which of the statements given below are true?

![screenshot of Q9](screenshots/q09.png)

- **A.** $\alpha_i^{*}$ encodes the importance of the $i^{th}$ data-point in forming the weight vector
- **B.** $\alpha_i^{*}$ is strictly positive for all $i$
- **C.** $\alpha_i^{*}$ is non-negative for all $i$

---
