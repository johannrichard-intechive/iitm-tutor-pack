---
title: "Week 4 - Graded Assignment 4"
course: "Sep 2026 - ML Foundations"
course_code: "ns_26t3_cs2004"
week: "Week 4"
type: "Graded"
mode: "Graded"
deadline: "Nov 01, 2026 11:59 PM IST"
questions: 20
question_types: {"Multiple choice (select all that apply)": 9, "Single choice": 11}
answer_key: true
qid: "ML W4 #081"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=107"
---

# Week 4 - Graded Assignment 4

**Course:** Sep 2026 - ML Foundations · **Week:** Week 4 · **Type:** Graded · **Questions:** 20

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 4

Let $P_S$ be a projection matrix that projects vectors in $\mathbb{R}^{5}$ onto a subspace $S$ of dimension $3$. Let $S^{\perp}$ be the set of all vectors in $\mathbb{R}^{5}$ orthogonal to $S$.

## ML W4 #081 Q1 — Question 1 / 20 (1 mark) — Multiple choice (select all that apply)

If $u$ is a non-zero vector in $S$, then which of the following is true?

![screenshot of Q1](screenshots/q01.png)

- **A.** $P_Su = u$
- **B.** $u$ is an eigenvector of $P_S$ with eigenvalue $0$.
- **C.** $P_Su = 0$
- **D.** $u$ is an eigenvector of $P_S$ with eigenvalue $1$.

**Correct answer:** A, D

---

## ML W4 #081 Q2 — Question 2 / 20 (1 mark) — Multiple choice (select all that apply)

If $v$ is a non-zero vector in $S^{\perp}$, then which of the following is true?

![screenshot of Q2](screenshots/q02.png)

- **A.** $P_Sv = v$
- **B.** $v$ is an eigenvector of $P_S$ with eigenvalue $0$.
- **C.** $v$ is an eigenvector of $P_S$ with eigenvalue $1$.
- **D.** $P_Sv = 0$

**Correct answer:** B, D

---

## ML W4 #081 Q3 — Question 3 / 20 (1 mark) — Single choice

Is the following statement true or false?

$S^{\perp}$ is the nullspace of $P_S$

![screenshot of Q3](screenshots/q03.png)

- **A.** False
- **B.** True

**Correct answer:** B

---

## ML W4 #081 Q4 — Question 4 / 20 (1 mark) — Single choice

Is the following statement true or false?

$P_S$ is not diagonalizable.

![screenshot of Q4](screenshots/q04.png)

- **A.** False
- **B.** True

**Correct answer:** A

---

## ML W4 #081 Q5 — Question 5 / 20 (1 mark) — Single choice

Consider the following statements regarding a real symmetric matrix A

The eigenvalues of A are always real.
The eigenvalues of A may be imaginary.
The eigenvectors corresponding to different eigenvalues of A are linearly independent.
The eigenvectors corresponding to different eigenvalues of A are not linearly independent.
A is orthogonally diagonalizable.
A is not diagonalizable.

Which of the above statements are true?

![screenshot of Q5](screenshots/q05.png)

- **A.** 2, 4 and 6
- **B.** 1, 3 and 5
- **C.** 1, 4 and 5
- **D.** 2, 3 and 5

**Correct answer:** B

---

## ML W4 #081 Q6 — Question 6 / 20 (1 mark) — Multiple choice (select all that apply)

Let $A$ be a square matrix of order $n$. $(\lambda_1, u_1)$ and $(\lambda_2, u_2)$ are eigenvalue-eigenvector pairs of $A$. Which of the following is/are true?

![screenshot of Q6](screenshots/q06.png)

- **A.** $A u_1 = \lambda_2 u_2$
- **B.** If $u_1, u_2$ are linearly independent, then $\lambda_1 \neq \lambda_2$
- **C.** $u_1, u_2$ are linearly independent even if $\lambda_1 = \lambda_2$.
- **D.** If $\lambda_1 \neq \lambda_2$, then $u_1, u_2$ are linearly independent.

**Correct answer:** D

---

## ML W4 #081 Q7 — Question 7 / 20 (1 mark) — Single choice

Which of the following is true for a square matrix of order $3$ with eigenvalues $\lambda_1 = -1, \lambda_2 = 2, \lambda_3 = 3$?

![screenshot of Q7](screenshots/q07.png)

- **A.** The determinant is $4$ and trace is $-6$.
- **B.** The determinant is $-6$ and trace is $4$.
- **C.** The determinant is $4$ and trace is $-4$.
- **D.** The determinant is $6$ and trace is $-4$.

**Correct answer:** B

---

## ML W4 #081 Q8 — Question 8 / 20 (1 mark) — Single choice

The characteristic polynomial for the matrix $A$= $\begin{bmatrix} 1 & 1 \\ 1 & 3 \\ \end{bmatrix}$ is

![screenshot of Q8](screenshots/q08.png)

- **A.** $\lambda^2+4\lambda+2$
- **B.** $\lambda^2-4\lambda$
- **C.** $\lambda^2-4\lambda+1$
- **D.** $\lambda^2-4\lambda+2$
- **E.** $\lambda^2-4\lambda-2$

**Correct answer:** D

---

## ML W4 #081 Q9 — Question 9 / 20 (1 mark) — Single choice

The eigenvalues of matrix $A$= $\begin{bmatrix} 1 & 1 \\ 2 & 3\\ \end{bmatrix}$ are

![screenshot of Q9](screenshots/q09.png)

- **A.** $\sqrt5,-\sqrt5$
- **B.** $2+\sqrt3,2-\sqrt3$
- **C.** $\sqrt3,-\sqrt3$
- **D.** 0,1

**Correct answer:** B

---

## ML W4 #081 Q10 — Question 10 / 20 (2 marks) — Single choice

If the eigenvalues of a matrix $A$ are $0, -1$ and $5$, then the eigenvalues of $A^3$ are

![screenshot of Q10](screenshots/q10.png)

- **A.** $0, -1$ and $125$
- **B.** $0, -1$ and $5$
- **C.** $0, 1$ and $-125$
- **D.** $0, 1$ and $-5$

**Correct answer:** A

---

## ML W4 #081 Q11 — Question 11 / 20 (1 mark) — Single choice

$F_n$ is the $n^{\text{th}}$ term of the Fibonacci sequence with $F_0 = 0, F_1 = 1$. $F_{110}$ is approximately equal to which of the following quantities?

![screenshot of Q11](screenshots/q11.png)

- **A.** $\cfrac{1}{\sqrt 5}\left(\cfrac{1-\sqrt 5}{2}\right)^{110}$
- **B.** $-\cfrac{1}{\sqrt 5}\left(\cfrac{1+\sqrt 5}{2}\right)^{110}$
- **C.** $\cfrac{1}{\sqrt 5}\left(\cfrac{1+\sqrt 5}{2}\right)^{-110}$
- **D.** $\cfrac{1}{\sqrt 5}\left(\cfrac{1+\sqrt 5}{2}\right)^{110}$

**Correct answer:** D

---

## ML W4 #081 Q12 — Question 12 / 20 (1 mark) — Multiple choice (select all that apply)

Let $A$ be a square matrix of order $n$. Which of the following statements is/are true?

![screenshot of Q12](screenshots/q12.png)

- **A.** If $u$ is an eigenvector of $A$, then so are all the non-zero multiples of $u$.
- **B.** If $A$ is invertible and $\lambda$ is an eigenvalue of $A$ with eigenvector $v$, then $\cfrac{1}{\lambda}$ is an eigenvalue of $A^{-1}$ with eigenvector $\cfrac{1}{v}$.
- **C.** If $A$ is invertible and $\lambda$ is an eigenvalue of $A$ with eigenvector $v$, then $\cfrac{1}{\lambda}$ is an eigenvalue of $A^{-1}$ with eigenvector $v$.
- **D.** If one of the eigenvalues of $A$ is zero, then $|A| \neq 0$.
- **E.** If $0$ is an eigenvalue of $A$, then $A$ is not invertible.

**Correct answer:** A, C, E

---

## ML W4 #081 Q13 — Question 13 / 20 (2 marks) — Multiple choice (select all that apply)

The eigenvalues of the matrix $\begin{bmatrix} 1 & 2 \\ 2 & 4\\ \end{bmatrix}$ are

![screenshot of Q13](screenshots/q13.png)

- **A.** 0
- **B.** 2
- **C.** 3
- **D.** 5

**Correct answer:** A, D

---

## ML W4 #081 Q14 — Question 14 / 20 (2 marks) — Multiple choice (select all that apply)

Which of the following vectors is/are the eigenvectors of the matrix $\begin{bmatrix} 1 & 2 \\ 2 & 4\\ \end{bmatrix}$?

![screenshot of Q14](screenshots/q14.png)

- **A.** $\begin{bmatrix} 1\\1\end{bmatrix}$
- **B.** $\begin{bmatrix} -2\\1\end{bmatrix}$
- **C.** $\begin{bmatrix} 1\\-2\end{bmatrix}$
- **D.** $\begin{bmatrix} 1\\2\end{bmatrix}$

**Correct answer:** B, D

---

## ML W4 #081 Q15 — Question 15 / 20 (3 marks) — Multiple choice (select all that apply)

Suppose that $A, P$ are $3 \times 3$ matrices, and $P$ is an invertible matrix. If $P^{-1}AP=\begin{bmatrix} -1 & 0 & 3\\ 0 & 3 & 8\\ 0 & 0 & 4\\ \end{bmatrix}$, then the eigenvalues of the matrix $A^2$ are

![screenshot of Q15](screenshots/q15.png)

- **A.** 9
- **B.** 16
- **C.** 1
- **D.** 12

**Correct answer:** A, B, C

---

## ML W4 #081 Q16 — Question 16 / 20 (2 marks) — Single choice

The best second degree polynomial that fits the data set

$ \begin{array}{c|c} x & y \\ \hline 0 & 0 \\ 1.3 & 1.5\\ 4 & 1.2\\ \end{array} $

is

![screenshot of Q16](screenshots/q16.png)

- **A.** $1.35x^2+0.3x$
- **B.** $-0.316x^2+1.56x$
- **C.** $1.25x^2+0.45x$
- **D.** $-0.25x^2+0.5$

**Correct answer:** B

---

## ML W4 #081 Q17 — Question 17 / 20 (1 mark) — Multiple choice (select all that apply)

Which of the following is/are true?

![screenshot of Q17](screenshots/q17.png)

- **A.** Every square matrix is diagonalizable.
- **B.** If a square matrix of order $n$ has $n$ distinct eigenvalues, then it is diagonalizable.
- **C.** Only symmetric matrices are diagonalizable.
- **D.** If a square matrix of order $n$ is diagonalizable, then it has $n$ distinct eigenvalues.
- **E.** Every diagonal matrix is diagonalizable.

**Correct answer:** B, E

---

## ML W4 #081 Q18 — Question 18 / 20 (1 mark) — Single choice

Consider the following matrices:
$$ \begin{equation*} \begin{aligned} A & =\begin{bmatrix} 1 & 1\\ 0 & 1 \end{bmatrix}\\ & \\ B & =\begin{bmatrix} 2 & 0 & 0\\ 0 & 0 & 1\\ 0 & 1 & 0 \end{bmatrix} \end{aligned} \end{equation*} $$
Which of the following is true?

![screenshot of Q18](screenshots/q18.png)

- **A.** $A$ is diagonalizable, $B$ is not diagonalizable.
- **B.** $A$ is not diagonalizable, $B$ is diagonalizable.
- **C.** Neither $A$ nor $B$ is diagonalizable
- **D.** Both $A$ and $B$ are diagonalizable.

**Correct answer:** B

---

## ML W4 #081 Q19 — Question 19 / 20 (1 mark) — Multiple choice (select all that apply)

If $A$ is a diagonalizable matrix of order $n$, which of the following is/are true?

![screenshot of Q19](screenshots/q19.png)

- **A.** $A$ is invertible.
- **B.** There is a basis for $\mathbb{R}^{n}$ that is made up of eigenvectors of $A$.
- **C.** There exists an invertible matrix $P$ of order $n$ and a diagonal matrix $D$ of order $n$ such that $AP=PD$.
- **D.** $A^{2}$ is a diagonalizable matrix.

**Correct answer:** B, C, D

---

## ML W4 #081 Q20 — Question 20 / 20 (1 mark) — Single choice

Is the following matrix diagonalizable?
$$ \begin{bmatrix} 5 & 1 & -1\\ 1 & 3 & -1\\ 2 & 0 & 2 \end{bmatrix} $$

![screenshot of Q20](screenshots/q20.png)

- **A.** Yes
- **B.** No

**Correct answer:** B

---
