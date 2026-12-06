---
title: "AQ1.4: Activity Questions 4 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 1"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 6
question_types: {"Single choice": 4, "Multiple choice (select all that apply)": 2}
answer_key: false
qid: "MLT W1 #021"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=38"
---

# AQ1.4: Activity Questions 4 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 1 · **Type:** Activity Questions · **Questions:** 6

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W1 #021 Q1 — Question 1 / 6 (1 mark) — Single choice

Consider the following dataset and two lines $L_1$ and $L_2$:

![image](images/5162595042459648.png)

Which of the two lines is a good choice for a compressed representation of the dataset and why?

![screenshot of Q1](screenshots/q01.png)

- **A.** $L_1$, as it gives a better compression ratio
- **B.** $L_2$, as it gives a better compression ratio
- **C.** $L_1$, as it gives a smaller reconstruction error
- **D.** $L_2$, as it gives a smaller reconstruction error

---

## MLT W1 #021 Q2 — Question 2 / 6 (1 mark) — Multiple choice (select all that apply)

Which of the following expressions is the reconstruction error for a dataset of $n$ points, with respect to a line passing through the origin represented by the vector $\mathbf{w}$. Note that $||\mathbf{w}|| = 1$. (MSQ)

![screenshot of Q2](screenshots/q02.png)

- **A.** $\cfrac{1}{n} \sum \limits_{i = 1}^{n} || \mathbf{x}_i - (\mathbf{x}_i^T \mathbf{w}) \mathbf{w}||^2$
- **B.** $\cfrac{1}{n} \sum \limits_{i = 1}^{n} \left [\mathbf{x}_i - (\mathbf{x}_i^T \mathbf{w}) \mathbf{w} \right]^T \left[ \mathbf{x}_i - (\mathbf{x}_i^T \mathbf{w}) \mathbf{w} \right]$
- **C.** $\cfrac{1}{n} \sum \limits_{i = 1}^{n} \left[ \mathbf{x}_i^T \mathbf{x}_i - (\mathbf{x}_i^T \mathbf{w})^2 \right]$
- **D.** $\cfrac{1}{n} \sum \limits_{i = 1}^{n} (\mathbf{x}_i^T \mathbf{w}) ^2$
- **E.** $\cfrac{1}{n} \sum \limits_{i = 1}^{n} || \mathbf{x}_i ||^2$

---

## MLT W1 #021 Q3 — Question 3 / 6 (1 mark) — Single choice

Is the following statement true or false?

The reconstruction error is always a non-negative scalar quantity.

![screenshot of Q3](screenshots/q03.png)

- **A.** True
- **B.** False

---

## MLT W1 #021 Q4 — Question 4 / 6 (1 mark) — Multiple choice (select all that apply)

Select all formulations of the optimization problem that are equivalent to the one given below:

$\min \limits_{\mathbf{w}, ||\mathbf{w}|| = 1} \quad \cfrac{1}{n} \sum \limits_{i = 1}^{n} -(\mathbf{x}_i^T \mathbf{w})^2$

![screenshot of Q4](screenshots/q04.png)

- **A.** $\max \limits_{\mathbf{w}, ||\mathbf{w}|| = 1} \quad \cfrac{1}{n} \sum \limits_{i = 1}^{n} (\mathbf{x}_i^T \mathbf{w})^2$
- **B.** $\max \limits_{\mathbf{w}, ||\mathbf{w}|| = 1} \quad \mathbf{w}^T \left[ \cfrac{1}{n}\sum \limits_{i = 1}^{n} \mathbf{x}_i \mathbf{x}_i^T \right] \mathbf{w}$
- **C.** $\min \limits_{\mathbf{w}, ||\mathbf{w}|| = 1} \quad \cfrac{1}{n} \sum \limits_{i = 1}^{n} (\mathbf{x}_i^T \mathbf{w})^2$
- **D.** $\max \limits_{\mathbf{w}, ||\mathbf{w}|| = 1} \quad \cfrac{1}{n} \sum \limits_{i = 1}^{n} -(\mathbf{x}_i^T \mathbf{w})^2$

---

## MLT W1 #021 Q5 — Question 5 / 6 (1 mark) — Single choice

Given a dataset of $n$ points in $\mathbb{R}^{d}$, what is the dimension of the covariance matrix?

![screenshot of Q5](screenshots/q05.png)

- **A.** $n \times n$
- **B.** $d \times d$
- **C.** $n \times d$
- **D.** $d \times n$

---

## MLT W1 #021 Q6 — Question 6 / 6 (1 mark) — Single choice

What is the optimal value of $\mathbf{w}$ for the optimization problem posed towards the end of the lecture?

![screenshot of Q6](screenshots/q06.png)

- **A.** It is the eigenvector corresponding to the minimum eigenvalue of the covariance matrix.
- **B.** It could be any one of the eigenvectors of the covariance matrix. That is, every eigenvector is a solution of the optimization problem.
- **C.** It is the eigenvector corresponding to the maximum eigenvalue of the covariance matrix.

---
