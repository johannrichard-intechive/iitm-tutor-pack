---
title: "AQ2.2: Activity Questions 2 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 2"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 4
question_types: {"Single choice": 4}
answer_key: false
qid: "MLT W2 #035"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=53"
---

# AQ2.2: Activity Questions 2 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W2 #035 Q1 — Question 1 / 4 (1 mark) — Single choice

The $k^{th}$ principal component $w_k$ can be written as a linear combination of data points that is $w_k = X\alpha_k$, where $X$ is the data matrix of shape $d\times n$ and $\alpha_k \in \mathbb{R}^n$. Let $K = X^TX$. Which of the following expressions must be satisfied by the $\alpha_k$?

![screenshot of Q1](screenshots/q01.png)

- **A.** $\alpha_k^T\alpha_k = 1$
- **B.** $\alpha_k^TK\alpha_k = 1$
- **C.** $\alpha_k^T\alpha_k = KK^T$
- **D.** $\alpha_k\alpha_k^T = K^TK$

---

## MLT W2 #035 Q2 — Question 2 / 4 (1 mark) — Single choice

Consider a matrix $X$ of shape $d \times n$ containing $n$ examples belonging to $d$-dimensional space with $d>n$. Which of the following statements is/are correct?

Statement 1: All the eigenvalues of $XX^T$ and $X^TX$ are the same.

Statement 2: In general, the number of eigenvalues of $XX^T$ is always less than the number of eigenvalues of $X^TX$.

![screenshot of Q2](screenshots/q02.png)

- **A.** Only statement 1 is correct.
- **B.** Only statement 2 is correct.
- **C.** Both statements are correct.
- **D.** Both statements are incorrect.

---

## MLT W2 #035 Q3 — Question 3 / 4 (1 mark) — Single choice

What is the time complexity of computing Eigen decomposition of $K_{n\times n} = X^TX$?

![screenshot of Q3](screenshots/q03.png)

- **A.** $O(n^2)$
- **B.** $O(d^2)$
- **C.** $O(n^3)$
- **D.** $O(d^3)$

---

## MLT W2 #035 Q4 — Question 4 / 4 (1 mark) — Single choice

Let $X$ be the data matrix of shape $d \times n$ with $d>n$. The eigenvector corresponding to the largest eigenvalue $\lambda$ of $X^TX$ is $\alpha_1$. What will be the first principal component of the dataset?

![screenshot of Q4](screenshots/q04.png)

- **A.** $\alpha_1$
- **B.** $\dfrac{\alpha_1}{\sqrt{\lambda}}$
- **C.** $X\alpha_1$
- **D.** $\dfrac{X\alpha_1}{\sqrt{\lambda}}$

---
