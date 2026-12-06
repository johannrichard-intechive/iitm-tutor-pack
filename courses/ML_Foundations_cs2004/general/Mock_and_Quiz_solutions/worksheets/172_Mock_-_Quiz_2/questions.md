---
title: "Mock - Quiz 2"
course: "Sep 2026 - ML Foundations"
course_code: "ns_26t3_cs2004"
week: "Mock and Quiz solutions"
type: "Mock_Exams"
mode: "Practice"
deadline: "Dec 05, 2026 11:59 PM IST"
questions: 12
question_types: {"Typed answer (numeric / short text)": 5, "Multiple choice (select all that apply)": 4, "Single choice": 3}
answer_key: true
qid: "ML W0 Mock_-_Quiz_2"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=262"
---

# Mock - Quiz 2

**Course:** Sep 2026 - ML Foundations · **Week:** Mock and Quiz solutions · **Type:** Mock Exams · **Questions:** 12

**Answer key:** included (from the portal's Review page)

## ML W0 Mock_-_Quiz_2 Q1 — Question 1 / 12 (2 marks) — Typed answer (numeric / short text)

If $f(20)= 1, f'(20) = 10,$ and $ f''(20)=5$, then what is second order approximate value of $f(10)$? Enter the answer as integer.

![screenshot of Q1](screenshots/q01.png)


**Correct answer:** 151

---

## ML W0 Mock_-_Quiz_2 Q2 — Question 2 / 12 (3 marks) — Typed answer (numeric / short text)

$x_1= \begin{bmatrix} 1\\ 1 \end{bmatrix}, $ $x_2= \begin{bmatrix} 2\\ 3 \end{bmatrix}, $ $ x_3= \begin{bmatrix} 3\\ 2 \end{bmatrix} $
$C=\frac{1}{n} \sum_{i=1}^{n} (x_{i}- \overline x_{i}) (x_{i}- \overline x_{i})^{T} $
 Here $\overline{x_i} = \dfrac{x_1 + x_2 + x_3}{3}$
What is the sum of the eigenvalues of the covariance matrix $C$ corresponding to the given data points $x_1$, $x_2$, $x_3$?
Enter the answer correct to two decimals accuracy.

![screenshot of Q2](screenshots/q02.png)


**Correct answer:** range: 1.32 – 1.36

---

## ML W0 Mock_-_Quiz_2 Q3 — Question 3 / 12 (3 marks) — Multiple choice (select all that apply)

What can be the eigenvalues for a matrix that is both unitary as well as Hermitian?

![screenshot of Q3](screenshots/q03.png)

- **A.** 0
- **B.** 1
- **C.** -1
- **D.** i
- **E.** 2
- **F.** -2

**Correct answer:** B, C

---

## ML W0 Mock_-_Quiz_2 Q4 — Question 4 / 12 (3 marks) — Single choice

Consider a matrix $A = \begin{bmatrix} 2 & b\\ b & 8 \end{bmatrix}$. For what value of $b$ is the matrix $A$ positive definite?

![screenshot of Q4](screenshots/q04.png)

- **A.** b < 4
- **B.** b > −4
- **C.** b > 4 and b < −4
- **D.** −4 < b < 4

**Correct answer:** D

---

## ML W0 Mock_-_Quiz_2 Q5 — Question 5 / 12 (3 marks) — Typed answer (numeric / short text)

Consider the data points
$ x_1$ =$ \begin{bmatrix} 1\\ 2 \end{bmatrix},$$x_2$ =$ \begin{bmatrix} 0\\ 0 \end{bmatrix},$$x_3$ =$ \begin{bmatrix} 2\\ 1 \end{bmatrix}$
What is the variance of the dataset along the first principal component?

![screenshot of Q5](screenshots/q05.png)


**Correct answer:** 1

---

## ML W0 Mock_-_Quiz_2 Q6 — Question 6 / 12 (3 marks) — Typed answer (numeric / short text)

What is the value of the function $f(x_1,x_2,x_3)= x_1^2+x_2^2+x_3^2-2x_1x_2-2x_2x_3-2x_3x_1$ evaluated at the point obtained after one step of gradient descent where the current iterate is $(1, 1, 1)$? Assume $\eta =1$. Enter the answer as integer.

![screenshot of Q6](screenshots/q06.png)


**Correct answer:** -27

---

## ML W0 Mock_-_Quiz_2 Q7 — Question 7 / 12 (3 marks) — Multiple choice (select all that apply)

Given three unitary matrices A, B, and C, which of the following statements is/are true?

![screenshot of Q7](screenshots/q07.png)

- **A.** ABC is always a unitary matrix.
- **B.** A + B is a Hermitian matrix.
- **C.** AB, BC, and AC are unitary matrices.
- **D.** ABC may not be a unitary matrix.

**Correct answer:** A, C

---

## ML W0 Mock_-_Quiz_2 Q8 — Question 8 / 12 (4 marks) — Multiple choice (select all that apply)

Choose the correct option(s) with respect to a square Hermitian matrix A of order n

![screenshot of Q8](screenshots/q08.png)

- **A.** If A is a Hermitian matrix, and k is any real scalar, then kA is also a Hermitian matrix.
- **B.** For every $a_{ij} \in A, \overline{a_{ij}} = a_{ji}$ for all $(1\le i,j \le n)$.
- **C.** Every diagonal element of the matrix A is a real number.
- **D.** The determinant of A can either be real or complex.

**Correct answer:** A, B, C

---

## ML W0 Mock_-_Quiz_2 Q9 — Question 9 / 12 (4 marks) — Single choice

Find the best rank one approximation of the matrix $A = \begin{bmatrix} 2 & 0 \\ 0 & -3 \\ 0 & 0 \end{bmatrix}$.

![screenshot of Q9](screenshots/q09.png)

- **A.** $\begin{bmatrix} 4 & 0 \\ 0 & 0\\ 0 & 0 \end{bmatrix}$
- **B.** $\begin{bmatrix} 0 & 0 \\ 0 & 3 \\ 0 & 0 \end{bmatrix}$
- **C.** $\begin{bmatrix} 0 & 0 \\ 0 & -9\\ 0 & 0 \end{bmatrix}$
- **D.** $\begin{bmatrix} 0 & 0 \\ 0 & -3 \\ 0 & 0 \end{bmatrix}$

**Correct answer:** D

---

## ML W0 Mock_-_Quiz_2 Q10 — Question 10 / 12 (4 marks) — Multiple choice (select all that apply)

Let $A$ be a symmetric $n\times n$ positive definite matrix. Then which among the following statements are correct?

![screenshot of Q10](screenshots/q10.png)

- **A.** $A^{-1}$ is positive definite
- **B.** $A+B$ is positive definite, if $B$ is positive definite.
- **C.** Rank$(A) = n-1$
- **D.** $A^2$ is positive definite.

**Correct answer:** A, B, D

---

## ML W0 Mock_-_Quiz_2 Q11 — Question 11 / 12 (4 marks) — Single choice

Consider the following data points : $x_1 = \begin{bmatrix} -4 \\ 4 \end{bmatrix}$, $x_2 = \begin{bmatrix} -2 \\ 2 \end{bmatrix}$, $x_3 = \begin{bmatrix} 2 \\ -2 \end{bmatrix}$ $x_4 = \begin{bmatrix} 4 \\ -4 \end{bmatrix}$
 The projected (new) data points $x'_1, x'_2, x'_3, x'_4$ corresponding to the original points $x_1, x_2, x_3, x_4$ in one dimensional PCA is

![screenshot of Q11](screenshots/q11.png)

- **A.** $x'_1 = \begin{bmatrix} 0 \\ 2 \end{bmatrix}$, $x'_2 = \begin{bmatrix} 2 \\ 4 \end{bmatrix}$, $x'_3 = \begin{bmatrix} 4 \\ 2 \end{bmatrix}$ $x'_4 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$
- **B.** $x'_1 = \begin{bmatrix} 2 \\ 2 \end{bmatrix}$, $x'_2 = \begin{bmatrix} 4 \\ 4 \end{bmatrix}$, $x'_3 = \begin{bmatrix} 4 \\ 4 \end{bmatrix}$ $x'_4 = \begin{bmatrix} 2 \\ 2 \end{bmatrix}$
- **C.** $x'_1 = \begin{bmatrix} -4 \\ 4 \end{bmatrix}$, $x'_2 = \begin{bmatrix} -2 \\ 2 \end{bmatrix}$, $x'_3 = \begin{bmatrix} 2 \\ -2 \end{bmatrix}$ $x'_4 = \begin{bmatrix} 4 \\ -4 \end{bmatrix}$
- **D.** $x'_1 = \begin{bmatrix} -2 \\ 2 \end{bmatrix}$, $x'_2 = \begin{bmatrix} -4 \\ 4 \end{bmatrix}$, $x'_3 = \begin{bmatrix} 2 \\ -2 \end{bmatrix}$ $x'_4 = \begin{bmatrix} 4 \\ -4 \end{bmatrix}$

**Correct answer:** C

---

## ML W0 Mock_-_Quiz_2 Q12 — Question 12 / 12 (4 marks) — Typed answer (numeric / short text)

What is the maximum area of rectangle than can be inscribed in an ellipse of the equation $\dfrac{x^2}{2}+y^2=1$? Enter the answer correct to 2 decimals accuracy.

![screenshot of Q12](screenshots/q12.png)


**Correct answer:** range: 2.6 – 3

---
