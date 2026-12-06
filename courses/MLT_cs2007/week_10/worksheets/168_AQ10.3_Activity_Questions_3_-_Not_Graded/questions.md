---
title: "AQ10.3: Activity Questions 3 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 10"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 8
question_types: {"Single choice": 6, "Code / long answer": 1, "Multiple choice (select all that apply)": 1}
answer_key: false
qid: "MLT W10 #168"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=194"
---

# AQ10.3: Activity Questions 3 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Type:** Activity Questions · **Questions:** 8

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W10 #168 Q1 — Question 1 / 8 (1 mark) — Single choice

Consider the following optimization problem involving the variable $\mathbf{w} = [w_1\quad w_2\quad w_3]^T$:

$\min \limits_{\mathbf{w}}\quad 3w_1 + 2w_2 - 5 w_3^2\\\\ \text{sub. to} \quad w_1^2 + w_2^2 + w_3^2\geq 1$

What is the Lagrangian corresponding to this? Use the standard form of the optimization problem mentioned in the lecture.

![screenshot of Q1](screenshots/q01.png)

- **A.** $L(\mathbf{w}, \alpha) = 3w_1 + 2w_2 -5w_3^2 + \alpha(w_1^2 + w_2^2 + w_3^2)$
- **B.** $L(\mathbf{w}, \alpha) = 3w_1 + 2w_2 -5w_3^2 + \alpha(w_1^2 + w_2^2 + w_3^2 - 1)$
- **C.** $L(\mathbf{w}, \alpha) = 3w_1 + 2w_2 -5w_3^2 + \alpha(1 - w_1^2 - w_2^2 - w_3^2)$
- **D.** $L(\mathbf{w}, \alpha) = 3w_1 + 2w_2 - 5w_3^2$

---

## MLT W10 #168 Q2 — Question 2 / 8 (1 mark) — Single choice

Consider the following optimization problem involving the variable $\mathbf{w} = [w_1\quad w_2]^T$:

$\min \limits_{\mathbf{w}}\quad w_1^2 - 3 w_2\\\\ \text{sub. to} \quad w_1 + 7w_2 \leq 5$

It is given that for a fixed $\mathbf{w}^{\prime} = [w_1^{\prime} \quad w_2^{\prime}]^T$, the following relationship holds:

$w_1^{\prime} + 7 w_2^{\prime} > 5$

What is the output of the following expression? Here, $L(\mathbf{w}^{\prime}, \alpha)$ is the Lagrangian function for this optimization problem evaluated at $\mathbf{w}^{\prime}$.

$\max \limits_{\alpha \geq 0}\quad L(\mathbf{w}^{\prime}, \alpha)$

![screenshot of Q2](screenshots/q02.png)

- **A.** $(w_1^{\prime})^2 - 3 (w_2^{\prime})$
- **B.** $0$
- **C.** $- \infty$
- **D.** $\infty$

---

## MLT W10 #168 Q3 — Question 3 / 8 (1 mark) — Single choice

Consider the following optimization problem involving the variable $\mathbf{w} = [w_1\quad w_2]^T$:

$\min \limits_{\mathbf{w}}\quad 5w_1 + 8w_2\\\\ \text{sub. to} \quad (w_1 - 2)^2 + (w_2 - 5)^2 \leq 100$

If $\mathbf{w}^{\prime}$ is any point inside or on the circle of radius $10$ centered at $(2, 5)$, what is the value of the following expression? Here, $L(\mathbf{w}^{\prime}, \alpha)$ is the Lagrangian function for this optimization problem evaluated at $\mathbf{w}^{\prime}$.

$\max \limits_{\alpha \geq 0}\quad L(\mathbf{w}^{\prime}, \alpha)$

![screenshot of Q3](screenshots/q03.png)

- **A.** $-\infty$
- **B.** $\infty$
- **C.** $5 w_1^{\prime} + 8 w_2^{\prime}$
- **D.** $0$

---

## MLT W10 #168 Q4 — Question 4 / 8 (1 mark) — Code / long answer

In the previous question, what is the value of $\alpha$ that will maximize the Lagrangian if the point $\mathbf{w}^{\prime}$ lies strictly in the interior of the circle?

![screenshot of Q4](screenshots/q04.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #168 Q5 — Question 5 / 8 (1 mark) — Single choice

Consider the following optimization problem involving the variable $\mathbf{w} = [w_1\quad w_2\quad w_3]^T$:

$\min \limits_{\mathbf{w}}\quad 3w_1 + 2w_2 - 5 w_3^2\\\\ \text{sub. to} \quad w_1^2 + w_2^2 + w_3^2\geq 1$

This is equivalent to which of the following formulations?

![screenshot of Q5](screenshots/q05.png)

- **A.** $\min \limits_{\mathbf{w}} \quad 3w_1 + 2w_2 - 5w_3^2 + \alpha(1 - w_1^2 - w_2^2 - w_3^2) $
- **B.** $\max \limits_{\alpha \geq 0} \quad 3w_1 + 2w_2 - 5w_3^2 + \alpha(1 - w_1^2 - w_2^2 - w_3^2)$
- **C.** $\min \limits_{\mathbf{w}} \left[ \max \limits_{\alpha \geq 0} \quad 3w_1 + 2w_2 - 5w_3^2 + \alpha(1 - w_1^2 - w_2^2 - w_3^2) \right]$
- **D.** $\min \limits_{\mathbf{w}} \left[ \min \limits_{\alpha \geq 0} \quad 3w_1 + 2w_2 - 5w_3^2 + \alpha(1 - w_1^2 - w_2^2 - w_3^2) \right]$

---

## MLT W10 #168 Q6 — Question 6 / 8 (1 mark) — Multiple choice (select all that apply)

Consider the following formulations:

Formulation-1

$\min \limits_{\mathbf{w}} \quad f(\mathbf{w})\\\\ \text{sub. to}\quad g(\mathbf{w}) \leq 0$

Formulation-2

$\min \limits_{\mathbf{w}} \left[ \max \limits_{\alpha \geq 0} \quad f(\mathbf{w}) + \alpha \cdot g(\mathbf{w}) \right]$

Formulation-3

$\max \limits_{\alpha \geq 0} \left[\min \limits_{\mathbf{w}} \quad f(\mathbf{w}) + \alpha \cdot g(\mathbf{w}) \right]$

![screenshot of Q6](screenshots/q06.png)

- **A.** Formulations 1 and 2 are always equivalent
- **B.** Formulations 2 and 3 are always equivalent
- **C.** Formulations 2 and 3 are equivalent only if $f$ and $g$ are convex functions
- **D.** All three formulations are always equivalent

---

## MLT W10 #168 Q7 — Question 7 / 8 (1 mark) — Single choice

What is the Lagrangian for the following optimization problem with $n$ constraints?

$\min \limits_{\mathbf{w}} \quad f(\mathbf{w})\\\\ \text{sub. to}\quad g_i(\mathbf{w}) \leq 0, \quad 1 \leq i \leq n$

![screenshot of Q7](screenshots/q07.png)

- **A.** $L(\mathbf{w}, \alpha) = f(\mathbf{w}) + \alpha \sum \limits_{i = 1}^{n} g_i(\mathbf{w})$
- **B.** $L(\mathbf{w}, \boldsymbol{\alpha}) = f(\mathbf{w}) + \sum \limits_{i = 1}^{n} \alpha_i \cdot g_i(\mathbf{w})$

---

## MLT W10 #168 Q8 — Question 8 / 8 (1 mark) — Single choice

Is the following statement true or false?

In the case of multiple constraints, while formulating the min-max problem in terms of the Lagrangian, the multiplier $\alpha_i$ corresponding to each constraint should be greater than or equal to zero.

![screenshot of Q8](screenshots/q08.png)

- **A.** True
- **B.** False

---
