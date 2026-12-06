---
title: "Week 1 - Graded Assignment 1"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 1"
type: "Graded"
mode: "Graded"
deadline: "Oct 11, 2026 11:59 PM IST"
questions: 11
question_types: {"Multiple choice (select all that apply)": 2, "Single choice": 4, "Typed answer (numeric / short text)": 5}
answer_key: true
qid: "MLT W1 #030"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=47"
---

# Week 1 - Graded Assignment 1

**Course:** Sep 2026 - MLT · **Week:** Week 1 · **Type:** Graded · **Questions:** 11

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 1
Note to Learners

The projection is treated as a vector in all the questions. If we wish to talk about the length of the projection, then that would be mentioned explicitly. Likewise, the residue after the projection is also treated as a vector. If we wish to talk about the length of the residue, that would be mentioned explicitly.

## MLT W1 #030 Q1 — Question 1 / 11 (0.5 marks) — Multiple choice (select all that apply)

Consider a point $\mathbf{x} = \begin{bmatrix}1\\-1\end{bmatrix}$ and a line passing through the origin which is represented by the vector $\mathbf{w} = \begin{bmatrix}3\\3\end{bmatrix}$. What can you say about the following quantities? (MSQ)

(1) the projection of $\mathbf{x}$ onto the line

(2) the residue

![screenshot of Q1](screenshots/q01.png)

- **A.** The residue is equal to the zero vector.
- **B.** The residue is equal to the vector $\mathbf{x}$.
- **C.** The projection is the zero vector.
- **D.** The projection is equal to the vector $\mathbf{x}$.

**Correct answer:** B, C

---

## Shared context

The information below is common to Questions 2 to 5

Common data for questions (2) to (5)

Consider a point $P$ and a line $L$ that passes through the origin $O$. The point $R$ lies on the line.

![image](images/6298813675339776.png)

We use the following notation:

$\mathbf{w} = \overrightarrow{OR}\\ \mathbf{x} = \overrightarrow{OP}$

## MLT W1 #030 Q2 — Question 2 / 11 (1 mark) — Single choice

Consider the following statements:

Statement-1: The projection of $\mathbf{x}$ on the line $L$ is given by $(\mathbf{x}^T \mathbf{w}) \mathbf{w}$

Statement-2: The projection of $\mathbf{x}$ on the line $L$ is given by $(\mathbf{x}^T \mathbf{w}) \mathbf{x}$

Statement-3: The projection of $\mathbf{x}$ on the line $L$ is given by $(\mathbf{x}^T \mathbf{x}) \mathbf{w}$

Statement-4: The projection of $\mathbf{x}$ on the line $L$ is given by $\mathbf{w}^T \mathbf{x}$

Which of the above statements is true?

![screenshot of Q2](screenshots/q02.png)

- **A.** Statement-1
- **B.** Statement-2
- **C.** Statement-3
- **D.** Statement-4
- **E.** None of these statements are true.

**Correct answer:** E

---

## MLT W1 #030 Q3 — Question 3 / 11 (1 mark) — Typed answer (numeric / short text)

Find the length of the projection of $\mathbf{x}$ on the line $L$. Enter your answer correct to two decimal places.

![screenshot of Q3](screenshots/q03.png)


**Correct answer:** range: 4.9 – 5.0

---

## MLT W1 #030 Q4 — Question 4 / 11 (1 mark) — Single choice

Find the residue after projecting $\mathbf{x}$ on the line $L$.

![screenshot of Q4](screenshots/q04.png)

- **A.** $\begin{bmatrix} 3.5\\ 3.5 \end{bmatrix}$
- **B.** $\begin{bmatrix} -1.5\\ 1.5 \end{bmatrix}$
- **C.** $\begin{bmatrix} 2\\ 5 \end{bmatrix}$
- **D.** $\begin{bmatrix} 1\\ 4 \end{bmatrix}$

**Correct answer:** B

---

## MLT W1 #030 Q5 — Question 5 / 11 (1 mark) — Typed answer (numeric / short text)

Find the reconstruction error for this point. Enter your answer correct to two decimal places.

![screenshot of Q5](screenshots/q05.png)


**Correct answer:** range: 4.4 – 4.6

---

## MLT W1 #030 Q6 — Question 6 / 11 (1 mark) — Single choice

Consider the following images of points in 2D space. The red line segments in one of the images represent the lengths of the residues after projecting the points on the line $L$. Which image is it?

Image-1

![image](images/5127610117914624.png)

Image-2

![image](images/5062729939288064.png)

![screenshot of Q6](screenshots/q06.png)

- **A.** Image-1
- **B.** Image-2

**Correct answer:** B

---

## MLT W1 #030 Q7 — Question 7 / 11 (1 mark) — Typed answer (numeric / short text)

Consider a dataset that has $1000$ samples, where each sample belongs to $\mathbb{R}^{30}$. PCA is run on this dataset and the top $4$ principal components are retained, the rest being discarded. If it takes one unit of memory to store a real number, find the percentage decrease in storage space of the dataset by moving to its compressed representation. Enter your answer correct to two decimal places; it should lie in the range $[0, 100]$.

![screenshot of Q7](screenshots/q07.png)


**Correct answer:** range: 86.2 – 86.35

---

## Shared context

The information below is common to Questions 8 to 9

Common Data for questions (8) to (9)

Consider a dataset that has $8$ points all of which belong to $\mathbb{R}^2$:

![image](images/6703197462724608.png)

## MLT W1 #030 Q8 — Question 8 / 11 (1 mark) — Single choice

Find the covariance matrix of this dataset.

![screenshot of Q8](screenshots/q08.png)

- **A.** $\begin{bmatrix} 4.5 & -0.5\\ -0.5 & 0.25 \end{bmatrix}$
- **B.** $\begin{bmatrix} 36 & -4\\ -4 & 2 \end{bmatrix}$
- **C.** $\begin{bmatrix} 1 & 0\\ 0 & 1 \end{bmatrix}$
- **D.** $\begin{bmatrix} 1 & 1\\ 1 & 1 \end{bmatrix}$

**Correct answer:** A

---

## MLT W1 #030 Q9 — Question 9 / 11 (1 mark) — Typed answer (numeric / short text)

If PCA is run on this dataset, find the variance of the dataset along the first principal component. The eigenvectors of the covariance matrix are given below:

$\begin{bmatrix} -0.993\\ 0.115 \end{bmatrix},\quad \begin{bmatrix} -0.115\\ -0.993 \end{bmatrix}$

Recall that the first principal component is the most important. Enter your answer correct to two decimal places.

Note: Do not try to round off or drop decimal places in the intermediate computations. If a number has 4 places after the decimal, use all of them.

![screenshot of Q9](screenshots/q09.png)


**Correct answer:** range: 4.5 – 4.6

---

## MLT W1 #030 Q10 — Question 10 / 11 (1 mark) — Typed answer (numeric / short text)

Consider a dataset of $100$ points all of which lie in $\mathbb{R}^{5}$. The eigenvalues of the covariance matrix are given below:

$3.2,\quad 1.5,\quad 0.2,\quad 0.01,\quad 0.001$

If we run the PCA algorithm on this dataset and retain the top-$k$ principal components, what is a good choice of $k$? Use the heuristic that was discussed in the lectures.

![screenshot of Q10](screenshots/q10.png)


**Correct answer:** 2

---

## MLT W1 #030 Q11 — Question 11 / 11 (1 mark) — Multiple choice (select all that apply)

PCA is run on a dataset that has $2$ features. The resulting principal components are $\mathbf{w}_1$ and $\mathbf{w}_2$. We represent the points in 2D space in terms of this new coordinate system made up of the principal components. The first coordinate corresponds to $\mathbf{w}_1$ and the second to $\mathbf{w}_2$. In such a scenario, what would be the sign of the coordinates for the points $P$ and $Q$?

![image](images/6253510024757248.png)

![screenshot of Q11](screenshots/q11.png)

- **A.** $P: (-ve, -ve)$
- **B.** $P: (-ve, +ve)$
- **C.** $Q: (+ve, +ve)$
- **D.** $Q: (+ve, -ve)$

**Correct answer:** B, D

---
