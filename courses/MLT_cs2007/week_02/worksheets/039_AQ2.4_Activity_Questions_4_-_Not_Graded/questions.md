---
title: "AQ2.4: Activity Questions 4 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 2"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 7
question_types: {"Single choice": 6, "Multiple choice (select all that apply)": 1}
answer_key: false
qid: "MLT W2 #039"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=57"
---

# AQ2.4: Activity Questions 4 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Type:** Activity Questions · **Questions:** 7

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W2 #039 Q1 — Question 1 / 7 (1 mark) — Single choice

let $\phi$ be the transformation that maps $n$ $d$-dimensional data points to $D$-dimensional data points. What will the covariance matrix shape be in the transformed feature space?

![screenshot of Q1](screenshots/q01.png)

- **A.** $n \times n$
- **B.** $d \times d$
- **C.** $D \times D$
- **D.** $n \times D$

---

## MLT W2 #039 Q2 — Question 2 / 7 (1 mark) — Single choice

What is the $ij^{th}$ element of the matrix $K$ in the transformed space if the transformation mapping is $\phi$?

![screenshot of Q2](screenshots/q02.png)

- **A.** $x_i^Tx_j$
- **B.** $\phi(x_i)^T\phi(x_j)$
- **C.** $\phi(x_i)\phi(x_j)^T$
- **D.** $\phi(x_i)\phi(x_j)$

---

## MLT W2 #039 Q3 — Question 3 / 7 (1 mark) — Single choice

A transformation $\phi$ is given by

$ \phi: \mathbb{R}^2 \rightarrow \mathbb{R}^6\\ \phi([a, b]^T) = [a^2,~b^2, ~1, \sqrt{2}ab,~ \sqrt{2}a,~ \sqrt{2}b ]^T$

Which of the following expressions will be the same as $\phi(x_1)^T\phi(x_2)$, where $x_1, x_2 \in \mathbb{R}^2$?

![screenshot of Q3](screenshots/q03.png)

- **A.** $(x_1^Tx_2)^2+1$
- **B.** $(x_1^Tx_2)+1$
- **C.** $(x_1x_2+1)^2$
- **D.** $(x_1^Tx_2+1)^2$

---

## MLT W2 #039 Q4 — Question 4 / 7 (1 mark) — Single choice

How would you argue that the kernel function should be symmetric?

![screenshot of Q4](screenshots/q04.png)

- **A.** A kernel function is a dot product of two vectors and the dot product is commutative.
- **B.** A kernel function is a dot product of two vectors and the dot product is Associative.
- **C.** Non-zero eigenvalues of the matrices $\phi(X)^T\phi(X)$ and $\phi(X)\phi(X)^T$ are always the same.
- **D.** A function must always be symmetric.

---

## MLT W2 #039 Q5 — Question 5 / 7 (1 mark) — Single choice

A function $k:\mathbb{R}^d\times \mathbb{R}^d\rightarrow \mathbb{R} $ is called a valid kernel function if

![screenshot of Q5](screenshots/q05.png)

- **A.** $\exists$ a function $\phi: \mathbb{R} \rightarrow \mathbb{R}$ such that $k(x_1, x_2) = \phi(x_1^Tx_2)$ for all $x_1, x_2 \in \mathbb{R}^d$
- **B.** $\exists$ a function $\phi: \mathbb{R}^d \rightarrow \mathbb{R}$ such that $k(x_1, x_2) = \phi(x_1x_2^T)$ for all $x_1, x_2 \in \mathbb{R}^d$
- **C.** $\exists$ a function $\phi: \mathbb{R}^d \rightarrow \mathbb{R}^D$ such that $k(x_1, x_2) = \phi(x_1)^T\phi(x_2)$ for all $x_1, x_2 \in \mathbb{R}^d$
- **D.** $\exists$ a function $\phi: \mathbb{R}^d \rightarrow \mathbb{R}$ such that $k(x_1, x_2) = \phi(x_1)+\phi(x_2)$ for all $x_1, x_2 \in \mathbb{R}^d$

---

## MLT W2 #039 Q6 — Question 6 / 7 (1 mark) — Multiple choice (select all that apply)

What are the necessary and sufficient conditions for a function $k:\mathbb{R}^d\times \mathbb{R}^d\rightarrow \mathbb{R}$ to be a valid kernel?

![screenshot of Q6](screenshots/q06.png)

- **A.** $k$ is symmetric that is $k(x_i, x_j) = k(x_j, x_i)$.
- **B.** $k$ is a constant function that is $k(x_i, x_j) = c$ for some constant $c$.
- **C.** The matrix $K \in \mathbb{R}^n\times \mathbb{R}^n$, where $k_{ij} = k(x_i, x_j)$, is positive definite.
- **D.** The matrix $K \in \mathbb{R}^n\times \mathbb{R}^n$, where $k_{ij} = k(x_i, x_j)$, is positive semi-definite.

---

## MLT W2 #039 Q7 — Question 7 / 7 (1 mark) — Single choice

The dimension of the transformed feature vectors $\phi$ whose dot product the kernel function computes, can be infinite.

![screenshot of Q7](screenshots/q07.png)

- **A.** True
- **B.** False

---
