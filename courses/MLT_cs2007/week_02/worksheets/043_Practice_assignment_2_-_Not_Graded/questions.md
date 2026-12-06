---
title: "Practice assignment 2 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 2"
type: "Practice"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 10
question_types: {"Single choice": 7, "Multiple choice (select all that apply)": 1, "Code / long answer": 2}
answer_key: false
qid: "MLT W2 #043"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=61"
---

# Practice assignment 2 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Type:** Practice · **Questions:** 10

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W2 #043 Q1 — Question 1 / 10 (1 mark) — Single choice

Assume that $w_k;~ k = 1, 2, ... d$ are $d$ principal components corresponding to nonzero eigenvalues of the $d$-dimensional centered data points $x_i;~ i = 1, 2,..., n$.

Statement 1: each $x_i$ can be written as a linear combination of $w_ks$.

Statement 2: each $w_k$ can be written as a linear combination of $x_is$.

![screenshot of Q1](screenshots/q01.png)

- **A.** Statement 1 is correct but statement 2 is incorrect.
- **B.** Statement 1 is incorrect but statement 2 is correct.
- **C.** Both statements are correct.
- **D.** Both statements are incorrect.

---

## MLT W2 #043 Q2 — Question 2 / 10 (1 mark) — Multiple choice (select all that apply)

A transformation mapping $\phi$ is defined as

$\phi: \mathbb{R}\rightarrow \mathbb{R}^4\\ \phi(x) = [x^3, \sqrt{3}x^2, \sqrt{3}x, 1]^T$

Which of the following options are the same as $\phi(x_1)^T\phi(x_2)$ for two points $x_1, x_2 \in \mathbb{R}$?

Hint: Rather than doing the calculation, try to figure out the appropriate kernel function.

![screenshot of Q2](screenshots/q02.png)

- **A.** $(x_1x_2+1)^3$
- **B.** $(x_2x_1+1)^3$
- **C.** $(x_1x_2+1)^4$
- **D.** $\phi(x_2)^T\phi(x_1)$

---

## MLT W2 #043 Q3 — Question 3 / 10 (1 mark) — Single choice

Let $C$ be the covariance matrix of $n$ data points in $d$-dimensional space. Assume that the data points are mean-centered. If $2, 5,$ and $7$ are the only non-zero eigenvalues of $C$, what will be the non-zero eigenvalues of $X^TX$, where $X$ is the matrix of shape $(d, n)$ containing the data points?

![screenshot of Q3](screenshots/q03.png)

- **A.** $2, 5, 7$
- **B.** $2d, 5d, 7d$
- **C.** $2n, 5n, 7n$
- **D.** Can not be determined

---

## MLT W2 #043 Q4 — Question 4 / 10 (1 mark) — Single choice

Common Data for Questions 4 & 5

Consider an image dataset matrix $X$ of shape $(d, n)$ with $d>n$. The $kth$ principal component of the dataset can be written as $w_k = \alpha_1x_1 + \alpha_2x_2+...+ \alpha_nx_n$, where, the vector $x_i$ is the $ith$ data point. The $k^{th}$ largest eigenvalue and the corresponding eigenvector of $X^TX$ are $4$ and $[\frac{1}{\sqrt{51}}, \frac{3}{\sqrt{51}}, \frac{4}{\sqrt{51}}, \frac{5}{\sqrt{51}}]^T$, respectively.

What will be the value of $\alpha_1$?

![screenshot of Q4](screenshots/q04.png)

- **A.** 4
- **B.** $\dfrac{1}{\sqrt{51}}$
- **C.** $\dfrac{1}{2\sqrt{51}}$
- **D.** $[\frac{1}{\sqrt{51}}, \frac{3}{\sqrt{51}}, \frac{4}{\sqrt{51}}, \frac{5}{\sqrt{51}}]^T$
- **E.** $[\frac{1}{2\sqrt{51}}, \frac{3}{2\sqrt{51}}, \frac{4}{2\sqrt{51}}, \frac{5}{2\sqrt{51}}]^T$

---

## MLT W2 #043 Q5 — Question 5 / 10 (1 mark) — Code / long answer

What will be the $k^{th}$ largest eigenvalue of the covariance matrix $\dfrac{1}{4}XX^T $?

Note that $n=4$ as the length of the eigenvector of $X^TX$ is 4.

![screenshot of Q5](screenshots/q05.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W2 #043 Q6 — Question 6 / 10 (1 mark) — Single choice

A function $k$ is defined as

$k: \mathbb{R}^2 \times \mathbb{R}^2 \rightarrow \mathbb{R}\\ k ([x_1, x_2]^T, [y_1, y_2]^T) =x_1^2y_1^2+ x_2^2y_2^2$

Is $k$ a valid kernel?

Hint: Try to find out the appropriate $\phi$.

![screenshot of Q6](screenshots/q06.png)

- **A.** Yes
- **B.** No

---

## MLT W2 #043 Q7 — Question 7 / 10 (1 mark) — Single choice

A dataset of 1000 second-hand cars has four features: kilometers driven ($x_1$), mileage $(x_2)$, the present price of the car $(x_3)$, and the selling price $(x_4)$. The selling price seems to have the following relationship (approximate) with the other three features.

$x_4 = x_1^2x_3+2x_2$

If we want to project the dataset into a lower dimensional space, which of the following task would be most appropriate?

![screenshot of Q7](screenshots/q07.png)

- **A.** Standard PCA
- **B.** Kernel PCA with a polynomial kernel of degree 2
- **C.** Kernel PCA with a polynomial kernel of degree 3
- **D.** Kernel PCA with a polynomial kernel of degree 4

---

## MLT W2 #043 Q8 — Question 8 / 10 (1 mark) — Single choice

Abhishek runs a kernel PCA on a dataset containing $n$ examples with $d$ features. Which of the following strategy he should follow to center the data points?

strategy 1: First center the dataset using the mean and then apply the kernel.

Strategy 2: First apply the kernel and then center the matrix.

![screenshot of Q8](screenshots/q08.png)

- **A.** Strategy 1
- **B.** Strategy 2
- **C.** Both strategies are the same

---

## MLT W2 #043 Q9 — Question 9 / 10 (1 mark) — Code / long answer

A dataset containing 1000 points in 3-dimensional space is run through the kernel PCA with the polynomial kernel of degree $p$. If the transformed dataset lives in a ten-dimensional space, what will be the value of $p$?

![screenshot of Q9](screenshots/q09.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W2 #043 Q10 — Question 10 / 10 (1 mark) — Single choice

A dataset containing 1000 examples in 10-dimensional space is projected into other dimension space using kernel PCA with the following kernel.

$k(x_1, x_2) = \exp\left(\dfrac{-||x_1-x_2||^2}{4}\right)$

What will be the dimension of the projected dataset?

![screenshot of Q10](screenshots/q10.png)

- **A.** 10
- **B.** 40
- **C.** $\infty$
- **D.** Can not be determined

---
