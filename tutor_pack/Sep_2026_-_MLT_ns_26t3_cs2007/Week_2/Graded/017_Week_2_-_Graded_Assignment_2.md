---
title: "Week 2 - Graded Assignment 2"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 2"
type: "Graded"
mode: "Graded"
deadline: "Oct 18, 2026 11:59 PM IST"
questions: 10
question_types: {"Single choice": 7, "Multiple choice (select all that apply)": 2, "Typed answer (numeric / short text)": 1}
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=62"
---

# Week 2 - Graded Assignment 2

**Course:** Sep 2026 - MLT · **Section:** Week 2 · **Type:** Graded · **Questions:** 10

## Question 1 / 10  (1 mark) — Single choice

Common Data for Questions 1 & 2

A function $k$ is defined as follows.

$ k: \mathbb{R}^d \times \mathbb{R}^d \rightarrow \mathbb{R}\\ k(x_1, x_2) = x_1^Tx_2$

Is $k$ a valid kernel?

- **A.** Yes
- **B.** No

**Correct answer:** A

---

## Question 2 / 10  (1 mark) — Single choice

If $k$ is the valid kernel, we apply it to the three-dimensional dataset to run the kernel PCA. Select the correct options.

- **A.** We cannot run the PCA as $k$ is not a valid kernel.
- **B.** It will be the same as PCA with no kernel.
- **C.** It will be the same as the polynomial transformation of degree 2 and then run the PCA.
- **D.** It will be the same as the polynomial transformation of degree 3 and then run the PCA.

**Correct answer:** B

---

## Question 3 / 10  (1 mark) — Multiple choice (select all that apply)

Consider ten data points lying on a curve of degree two in a two-dimensional space. We run a kernel PCA with a polynomial kernel of degree two on the same data points. Choose the correct options.

- **A.** The transformed data points will lie on a 5-dimensional subspace of $\mathbb{R}^6$.
- **B.** The transformed data points will lie on a 6-dimensional subspace of $\mathbb{R}^{10}$
- **C.** There will be some $w\in \mathbb{R}^6$ that all of the data points are orthogonal to.
- **D.** There will be some $w\in \mathbb{R}^{10}$ that all of the data points are orthogonal to.

**Correct answer:** A, C

---

## Question 4 / 10  (1 mark) — Multiple choice (select all that apply)

Which of the following matrices can not be appropriate matrix $K =X^TX$ for some data matrix $X$?

- **A.** $\begin{bmatrix} 1 & 8\\ 8 & -1 \end{bmatrix}$
- **B.** $\begin{bmatrix} 1 & 8\\ 8 & 1 \end{bmatrix}$
- **C.** $\begin{bmatrix} 1 & 8\\ -8 & 1 \end{bmatrix}$
- **D.** $\begin{bmatrix} 1 & 0\\ 0 & 1 \end{bmatrix}$

**Correct answer:** A, B, C

---

## Question 5 / 10  (1 mark) — Single choice

A function $k$ is defined as

$k: \mathbb{R}^2 \times \mathbb{R}^2 \rightarrow \mathbb{R}\\ k(x_1, x_2) = (x_1^Tx_2)^2$

Is $k$ a valid kernel?

- **A.** Yes
- **B.** No

**Correct answer:** A

---

## Question 6 / 10  (1 mark) — Single choice

Kernel PCA was run on the four data points $[1, 2]^T, [2, 3]^T, [2, -3]^T,$ and $[4, 4]^T$ with the polynomial kernel of degree 2. What will be the shape of the matrix $K$? Notations are used as per lectures.

- **A.** $2 \times 2$
- **B.** $4 \times 4$
- **C.** $6 \times 6$
- **D.** None of the above

**Correct answer:** B

---

## Question 7 / 10  (1 mark) — Single choice

Find the element at the index $(2, 3)$ of the matrix $K$ defined in Question 6. Take the points in the same order.

- **A.** $-4$
- **B.** $16$
- **C.** $13$
- **D.** $196$

**Correct answer:** B

---

## Question 8 / 10  (1 mark) — Typed answer (numeric / short text)

A dataset containing 200 examples in four-dimensional space has been transformed into higher dimensional space using the polynomial kernel of degree two. What will be the dimension of transformed feature space?


**Correct answer:** 15

---

## Question 9 / 10  (1 mark) — Single choice

Let $x_1, x_2, ..., x_n$ be $d$-dimensional data points $(d >n)$ and $X$ be the matrix of shape $d\times n$ containing the data points. The $k^{th}$ largest eigenvalue and corresponding unit eigenvector of $X^TX$ is $\lambda$ and $\alpha_k$, respectively. What will be the projection of $x_i$ on the $k^{th}$ principal component?

- **A.** $x_i^T\alpha_k$
- **B.** $\dfrac{x_i^T\alpha_k}{\lambda}$
- **C.** $\dfrac{x_i^TX\alpha_k}{\sqrt{\lambda}}$
- **D.** $\dfrac{x_i^TX\alpha_k}{\sqrt{n\lambda}}$

**Correct answer:** C

---

## Question 10 / 10  (1 mark) — Single choice

Let $k_1$ and $k_2$ be two valid kernels. Is $3k_1+5k_2$ a valid kernel?

- **A.** Yes
- **B.** No

**Correct answer:** A

---
