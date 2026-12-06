---
title: "Mock - Quiz 1"
course: "Sep 2026 - ML Foundations"
course_code: "ns_26t3_cs2004"
week: "Mock and Quiz solutions"
type: "Mock_Exams"
mode: "Practice"
deadline: "Nov 15, 2026 11:59 PM IST"
questions: 25
question_types: {"Typed answer (numeric / short text)": 14, "Single choice": 8, "Multiple choice (select all that apply)": 3}
answer_key: true
qid: "ML W0 Mock_-_Quiz_1"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=261"
---

# Mock - Quiz 1

**Course:** Sep 2026 - ML Foundations · **Week:** Mock and Quiz solutions · **Type:** Mock Exams · **Questions:** 25

**Answer key:** included (from the portal's Review page)

## ML W0 Mock_-_Quiz_1 Q1 — Question 1 / 25 (1 mark) — Typed answer (numeric / short text)

Let the function $f(x)= \begin{cases} ax -3, & x < 2 \\ 4, & x=2 \\ 2x, & x>2 \end{cases} $ be continuous for all $x \in \mathbb{R}$. Then, find the value of $a$. Enter the answer correct to one decimal place.

![screenshot of Q1](screenshots/q01.png)


**Correct answer:** 3.5

---

## ML W0 Mock_-_Quiz_1 Q2 — Question 2 / 25 (1 mark) — Single choice

Let $f: \mathbb{R}^2 \rightarrow \mathbb{R}$, given by $f(x, y) = x^2 + y^2$. Consider the following algorithm:

$X_{n+1} = X_n -h \nabla f(X_n),~~~~ X_i \in \mathbb{R}^2, i: 1, 2, \ldots$ and h > 0,

where $h$ is the step size and $\nabla f(X_n)$ is the gradient of $f$ evaluated at $X_n$. Fix $h = 0.25$ and $X_0 = (1, 3)$, which among the following points does the algorithm converge to?

![screenshot of Q2](screenshots/q02.png)

- **A.** $(1, 3)$
- **B.** $(1/2, 1/6)$
- **C.** $(0, 0)$
- **D.** The algorithm does not converge

**Correct answer:** C

---

## ML W0 Mock_-_Quiz_1 Q3 — Question 3 / 25 (1 mark) — Typed answer (numeric / short text)

Consider the following data set

$$\begin{array}{ |c| c| } \hline x & y \\ \hline \ [1,0]\ & +1\\ \ [2,2]\ & +1 \\ \ [3,1]\ & +1 \\ \ [4,5]\ & -1\\ \ [5,4]\ & -1\\ \ [6,5]\ & -1\\ \hline \end{array}$$

If $\text{sign}(x_1 - 3x_2)$is a classifier that is used to fit the data set, what is the resultant loss? Assume that $\text{sign}(0) = 1.$ Enter your answer correct to three decimal places.

![screenshot of Q3](screenshots/q03.png)


**Correct answer:** range: 0.16 – 0.17

---

## ML W0 Mock_-_Quiz_1 Q4 — Question 4 / 25 (1 mark) — Typed answer (numeric / short text)

For the data set $(x^i,y^i)=[(1,2),(3,4),(4,3),(5,6)], i$= 1 to 4, let the regression function be $\dfrac{x^2-2}{5}$. The mean squared error loss obtained while fitting this function on the data set is

![screenshot of Q4](screenshots/q04.png)


**Correct answer:** range: 3 – 4

---

## ML W0 Mock_-_Quiz_1 Q5 — Question 5 / 25 (1 mark) — Typed answer (numeric / short text)

A probability model $p_X(x)= \begin{cases} \frac{1}{5},& \text{if } x \in [0,5]\\ 0, & \text{otherwise} \end{cases}$is obtained by the density estimation algorithm for the data points $x_1=2.5, x_2=1, x_3=3, x_4=4.5$ and $x_5=4.95$. Compute the (average) negative log likelihood loss of the model.

(Note: Use log base 10.)

![screenshot of Q5](screenshots/q05.png)


**Correct answer:** range: 0.65 – 0.75

---

## ML W0 Mock_-_Quiz_1 Q6 — Question 6 / 25 (1 mark) — Typed answer (numeric / short text)

The encoder and decoder functions expressed as $f(x)=x_1-x_2+0.5x_3$ and $g(u)=[0.3u,-u,u]$ respectively are used to reduce the dimension of the data set given below.

$ \begin{array}{ |c| } \hline x \\ \hline \ [-1,1,-1]\ \\ \ [1,2,1]\ \\ \ [1,1,-1]\ \\ \ [1,-1,2]\ \\ \ [0,1,3]\ \\ \hline \end{array}$

What is the loss obtained for the model?

![screenshot of Q6](screenshots/q06.png)


**Correct answer:** range: 4.5 – 5.5

---

## ML W0 Mock_-_Quiz_1 Q7 — Question 7 / 25 (1 mark) — Typed answer (numeric / short text)

Let

$$ g(x)=e^x(\sin x+\cos x). $$

Determine the equation of the tangent line at $x=0.5$ and use it to estimate the value of $g(0.6)$. Enter your answer correct to three decimal places.

![screenshot of Q7](screenshots/q07.png)


**Correct answer:** range: 2.51 – 2.54

---

## ML W0 Mock_-_Quiz_1 Q8 — Question 8 / 25 (1 mark) — Typed answer (numeric / short text)

The directional derivative of $f(x,y)=xy^2+3x^2$ at (1,1) in the direction of unit vector along $w=[-1,1]$ is

![screenshot of Q8](screenshots/q08.png)


**Correct answer:** range: -4 – -3

---

## Shared context

The information below is common to Questions 9 to 10

Let $A = \begin{pmatrix} 1 & -1\\ 1 & 1\\ 1 & 2 \end{pmatrix}, b = \begin{pmatrix} 1 \\ 1 \\ 3 \end{pmatrix}$

## ML W0 Mock_-_Quiz_1 Q9 — Question 9 / 25 (1 mark) — Single choice

Is the system $Ax = b$ consistent?

![screenshot of Q9](screenshots/q09.png)

- **A.** Yes
- **B.** No

**Correct answer:** B

---

## ML W0 Mock_-_Quiz_1 Q10 — Question 10 / 25 (1 mark) — Typed answer (numeric / short text)

Using the least square approximation, find the length of the projection vector $p$ of $b$ onto the column space of $A$. Enter the answer correct to two decimal places.

![screenshot of Q10](screenshots/q10.png)


**Correct answer:** range: 3.12 – 3.16

---

## ML W0 Mock_-_Quiz_1 Q11 — Question 11 / 25 (1 mark) — Multiple choice (select all that apply)

Which of the following matrices have eigenvectors as $ \begin{bmatrix} 2\\ 1\\ 2\\ \end{bmatrix}$, $\begin{bmatrix} 1\\ -2\\ 0\\ \end{bmatrix}$ $\text{and} $$\begin{bmatrix} 1\\ 0\\ -1\\ \end{bmatrix}$?

![screenshot of Q11](screenshots/q11.png)

- **A.** $\begin{bmatrix} 3 & 2 & 4\\ 2 & 0 & 2\\ 4 & 2 & 3\\ \end{bmatrix}$
- **B.** $\begin{bmatrix} 6 & 4 & 8\\ 4 & 0 & 4\\ 8 & 4 & 6\\ \end{bmatrix}$
- **C.** $\begin{bmatrix} 2 & 1 & 4\\ 4 & 0 & 4\\ 8 & 4 & 6\\ \end{bmatrix}$
- **D.** $\begin{bmatrix} 3 & 1 & 0\\ 2 & 0 & 2\\ 4 & 2 & 3\\ \end{bmatrix}$

**Correct answer:** A, B

---

## ML W0 Mock_-_Quiz_1 Q12 — Question 12 / 25 (1 mark) — Multiple choice (select all that apply)

Let the matrix $A \in \mathbb{R}^{d\times d}$ be diagonalizable, then which of the following statements is/are true for $A$?

![screenshot of Q12](screenshots/q12.png)

- **A.** $A$ must be symmetric.
- **B.** We can find a basis of eigenvectors for $\mathbb{R}^d$.
- **C.** We can find an orthonormal basis of eigenvectors for $\mathbb{R}^d$.
- **D.** $A$can have some repeated eigenvalues but it must have a sufficient number of linearly independent eigenvectors.

**Correct answer:** B, D

---

## ML W0 Mock_-_Quiz_1 Q13 — Question 13 / 25 (1 mark) — Typed answer (numeric / short text)

The length of error vector obtained by projecting $u= \begin{bmatrix} -1 \\ 4 \\ 2 \\ \end{bmatrix}$ onto $v= \begin{bmatrix} 1 \\ 2 \\ 3 \\ \end{bmatrix}$ is

![screenshot of Q13](screenshots/q13.png)


**Correct answer:** range: 2.5 – 3.5

---

## ML W0 Mock_-_Quiz_1 Q14 — Question 14 / 25 (1 mark) — Typed answer (numeric / short text)

Consider a line with zero slope and y-intercept of 2. The sum of squared residuals obtained when this line is used to fit the following data set is

$ \begin{array}{ |c| c| } \hline x & y \\ \hline \ 1\ & 2\\ \ 2\ & 4 \\ \ 3\ & 1 \\ \ 4\ & 3\\ \hline \end{array}$

![screenshot of Q14](screenshots/q14.png)


**Correct answer:** 6

---

## ML W0 Mock_-_Quiz_1 Q15 — Question 15 / 25 (1 mark) — Typed answer (numeric / short text)

If the matrix $A = \begin{bmatrix} 1 & 2 & 2 & 4 & 6\\ 1 & 2 & 3 & 6 & 9\\ 0 & 0 & 1 & 2 & 3\\ \end{bmatrix}$ is reduced to its triangular echelon form, the number of free variables is

![screenshot of Q15](screenshots/q15.png)


**Correct answer:** 3

---

## Shared context

The information below is common to Questions 16 to 18

Let $S$ be the set of all $2\times 2$ matrices $A$, such that, two entries in $A$ are equal to $1$ and the other two are $0$. For example,

$$\begin{bmatrix} 1 & 0\\ 1 & 0 \end{bmatrix} ,\begin{bmatrix} 0 & 1\\ 1 & 0 \end{bmatrix} \in S$$
but

$$\begin{bmatrix} 1 & 1\\ 1 & 0 \end{bmatrix}, \begin{bmatrix} 0 & 1\\ 0 & 0 \end{bmatrix}, \begin{bmatrix} 1 & 1\\ 2 & 0 \end{bmatrix} \notin S$$
.

## ML W0 Mock_-_Quiz_1 Q16 — Question 16 / 25 (1 mark) — Typed answer (numeric / short text)

Find the cardinality of $S$ or the number of elements in $S$.

![screenshot of Q16](screenshots/q16.png)


**Correct answer:** 6

---

## ML W0 Mock_-_Quiz_1 Q17 — Question 17 / 25 (1 mark) — Single choice

Which of the following is true?

![screenshot of Q17](screenshots/q17.png)

- **A.** Every matrix in $S$ is diagonalizable.
- **B.** None of the matrices in $S$ are diagonalizable.
- **C.** There exists at least one matrix in $S$ that is not diagonalizable.

**Correct answer:** A

---

## ML W0 Mock_-_Quiz_1 Q18 — Question 18 / 25 (1 mark) — Single choice

With the help of the previous question (or otherwise), determine if the following statement is true or false. If a square matrix $A$ is diagonalizable, then $A$ is invertible.

![screenshot of Q18](screenshots/q18.png)

- **A.** True
- **B.** False

**Correct answer:** B

---

## ML W0 Mock_-_Quiz_1 Q19 — Question 19 / 25 (1 mark) — Typed answer (numeric / short text)

A row stochastic matrix is a square matrix with non-negative entries in which the sum of the entries in every row is equal to $1$. If $\lambda$ is a common eigenvalue every row stochastic matrix, then enter the value of $\lambda$.

![screenshot of Q19](screenshots/q19.png)


**Correct answer:** 1

---

## Shared context

The information below is common to Questions 20 to 21

Consider the matrix $\displaystyle A$ given below:

$$ \begin{equation*} A=\begin{bmatrix} \cos \theta & -\sin \theta \\ \sin \theta & \cos \theta \end{bmatrix} \end{equation*} $$

where $0 < \theta < 180^{\circ}$.

## ML W0 Mock_-_Quiz_1 Q20 — Question 20 / 25 (1 mark) — Multiple choice (select all that apply)

Which of the following is/are true?

![screenshot of Q20](screenshots/q20.png)

- **A.** $\displaystyle A$ is an orthogonal matrix.
- **B.** $\displaystyle A$ is invertible.
- **C.** $\displaystyle A$ is symmetric

**Correct answer:** A, B

---

## ML W0 Mock_-_Quiz_1 Q21 — Question 21 / 25 (1 mark) — Single choice

Which of the following is true?

![screenshot of Q21](screenshots/q21.png)

- **A.** $\displaystyle A$ does not have real eigenvalues.
- **B.** $\displaystyle A$ has two distinct real eigenvalues.
- **C.** $A$ has two real eigenvalues, not necessarily distinct.

**Correct answer:** A

---

## Shared context

The information below is common to Questions 22 to 24
Consider $ A= \cfrac{1}{4} \begin{bmatrix} 3 && -1\\ -1 && 3 \end{bmatrix}$.

## ML W0 Mock_-_Quiz_1 Q22 — Question 22 / 25 (1 mark) — Single choice

Which of the following are the eigenvalues of $ A$?

![screenshot of Q22](screenshots/q22.png)

- **A.** $1, \cfrac{1}{2}$
- **B.** $ \cfrac{3}{2},0$
- **C.** $ 2, \cfrac{-1}{2}$

**Correct answer:** A

---

## ML W0 Mock_-_Quiz_1 Q23 — Question 23 / 25 (1 mark) — Single choice

Consider the eigenvalue decomposition of $ A$ given by $ A=QDQ^{T}$, where $ Q$ is orthogonal and the diagonal elements of $D$ are arranged in decreasing order on the main diagonal. Which of the following could be $ Q$?

![screenshot of Q23](screenshots/q23.png)

- **A.** $ \cfrac{1}{\sqrt{2}} \begin{bmatrix} 1 && 1\\ -1 && 1 \end{bmatrix}$
- **B.** $ \begin{bmatrix} 1 && -1\\ 1 && 1 \end{bmatrix}$
- **C.** $ \cfrac{1}{5} \begin{bmatrix} 3 && -4\\ 4 && 3 \end{bmatrix}$

**Correct answer:** A

---

## ML W0 Mock_-_Quiz_1 Q24 — Question 24 / 25 (1 mark) — Single choice

Two $2 \times 2$ matrices $X$ and $Y$ are approximately equal if $|X_{ij} - Y_{ij}| \approx 0$, for all $1 \leq i, j \leq 2$, that is, the difference between every pair of corresponding elements is close to zero. Which of the following could be approximately equal to $ A^{1000}$? Choose the most appropriate answer.

![screenshot of Q24](screenshots/q24.png)

- **A.** $ \cfrac{1}{2} \begin{bmatrix} 1 && -1\\ -1 && 1 \end{bmatrix}$
- **B.** $\cfrac{1}{2} \begin{bmatrix} 2 && 0\\ 0 && 1 \end{bmatrix}$
- **C.** $ \begin{bmatrix} 1 && 1\\ 1 && 1 \end{bmatrix}$

**Correct answer:** A

---

## ML W0 Mock_-_Quiz_1 Q25 — Question 25 / 25 (1 mark) — Typed answer (numeric / short text)

Suppose $A$ is a square matrix of order three with eigenvalues $1, 2, 4$. What is the trace of $A^2$?

![screenshot of Q25](screenshots/q25.png)


**Correct answer:** 21

---
