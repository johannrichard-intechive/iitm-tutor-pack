---
title: "Week 6 - Graded Assignment 6"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 6"
type: "Graded"
mode: "Graded"
deadline: "Nov 18, 2026 11:59 PM IST"
questions: 9
question_types: {"Single choice": 8, "Multiple choice (select all that apply)": 1}
answer_key: true
qid: "MLT W6 #116"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=138"
---

# Week 6 - Graded Assignment 6

**Course:** Sep 2026 - MLT · **Week:** Week 6 · **Type:** Graded · **Questions:** 9

**Answer key:** included (from the portal's Review page)

## MLT W6 #116 Q1 — Question 1 / 9 (1 mark) — Single choice

Assume that for a certain linear regression problem involving 4 features, the following weight vectors produce an equal amount of mean square error:

$w_1$ = [2, 2, 3, 1]

$w_2$ = [1, 1, 3, 1]

$w_3$ = [3, 2, 4, 1]

$w_4$ = [1, 2, 1, 1]

Which of the weight vector is likely to be chosen by ridge regression?

![screenshot of Q1](screenshots/q01.png)

- **A.** $w_1$
- **B.** $w_2$
- **C.** $w_3$
- **D.** $w_4$

**Correct answer:** D

---

## MLT W6 #116 Q2 — Question 2 / 9 (1 mark) — Single choice

Assuming that in the constrained version of ridge regression optimization problem, following are the weight vectors to be considered, along with the mean squared error (MSE) produced by each:

$w_1$ = [2, 2, 3, 1], MSE = 5

$w_2$ = [1, 1, 3, 1], MSE = 3

$w_3$ = [3, 2, 4, 1], MSE = 1

$w_4$ = [1, 2, 1, 2], MSE = 9

If the value of $\theta$ is 12, which of the following weight vectors will be selected as the final weight vector by ridge regression?

Note: $\theta$ is as per lectures. That is, $|||w||^2 \leq \theta$

![screenshot of Q2](screenshots/q02.png)

- **A.** $w_1$
- **B.** $w_2$
- **C.** $w_3$
- **D.** $w_4$

**Correct answer:** B

---

## MLT W6 #116 Q3 — Question 3 / 9 (1 mark) — Single choice

Consider the following piece-wise function as shown in the image:

$y(x) = \begin{cases} x^2 & x\leq 0 \\ 2x & 0\leq x\leq 2 \\ 4x-4 & 2\leq x \end{cases}$

![image](images/4632754589270016.png)

How many sub-gradients are possible at points $a_1$, $a_2$, $a_3$ and $a_4$?

![screenshot of Q3](screenshots/q03.png)

- **A.** $a_1: Many, a_2: One, a_3: Many, a_4: One$
- **B.** $a_1: One, a_2: Many, a_3: Many, a_4: One$
- **C.** $a_1: One, a_2: Many, a_3: One, a_4: Many$
- **D.** $a_1: Many, a_2: One, a_3: One, a_4: Many$

**Correct answer:** C

---

## MLT W6 #116 Q4 — Question 4 / 9 (1 mark) — Single choice

For a data set with 1000 data points and 50 features, 10-fold cross-validation will perform validation of how many models?

![screenshot of Q4](screenshots/q04.png)

- **A.** 10
- **B.** 50
- **C.** 1000
- **D.** 500

**Correct answer:** A

---

## MLT W6 #116 Q5 — Question 5 / 9 (1 mark) — Single choice

For a data set with 1000 data points and 50 features, assume that you keep 80% of the data for training and remaining 20% of the data for validation during k-fold cross-validation. How many models will be validated during cross-validation?

![screenshot of Q5](screenshots/q05.png)

- **A.** 80
- **B.** 20
- **C.** 5
- **D.** 4

**Correct answer:** C

---

## MLT W6 #116 Q6 — Question 6 / 9 (1 mark) — Single choice

For a data set with 1000 data points and 50 features, how many models will be trained during Leave-One-Out cross-validation?

![screenshot of Q6](screenshots/q06.png)

- **A.** 1000
- **B.** 50
- **C.** 5000
- **D.** 20

**Correct answer:** A

---

## MLT W6 #116 Q7 — Question 7 / 9 (1 mark) — Multiple choice (select all that apply)

The mean squared error of $\hat{w}_{ML}$ will be small if

![screenshot of Q7](screenshots/q07.png)

- **A.** The eigenvalues of $XX^T$ are small.
- **B.** The eigenvalues of $(XX^T)^{-1}$ are large.
- **C.** The eigenvalues of $XX^T$ are large.
- **D.** The eigenvalues of $(XX^T)^{-1}$ are small.

**Correct answer:** C, D

---

## MLT W6 #116 Q8 — Question 8 / 9 (1 mark) — Single choice

The eigenvalues of a $3 \times 3$ matrix $A$ are 2, 5 and 1. What will be the eigenvalues of the matrix $A^{-1}$

![screenshot of Q8](screenshots/q08.png)

- **A.** 4, 25, 1
- **B.** 2, 5, 1
- **C.** 0.5, 0.2, 1
- **D.** 0.6, 0.9, 0.1

**Correct answer:** C

---

## MLT W6 #116 Q9 — Question 9 / 9 (1 mark) — Single choice

Let the training data be $\{(x_i, y_i)\}_{i=1}^n$ with $x_i \in \mathbb{R}^d$ and $y_i \in \mathbb{R}$. Consider the regularized least-squares (ridge) estimator, defined for a fixed $\lambda > 0$ as:

$$\widehat{w}_R = \arg\min_{w \in \mathbb{R}^d} \; \frac{1}{2}\sum_{i=1}^n \left(w^{\mathsf{T}}x_i - y_i\right)^2 \;+\; \frac{\lambda}{2}\|w\|^2 .$$

To obtain $\widehat{w}_{MAP}$, we use the following prior and likelihood:

Prior: $w \sim \mathcal{N}(\mathbf{0}, \sigma^2 I)$, where $w \in \mathbb{R}^d$, $\mathbf{0} \in \mathbb{R}^d$ is the zero vector, $I \in \mathbb{R}^{d\times d}$ is the identity matrix, and $\sigma^2 > 0$ is the variance of the prior on the weights.
Likelihood: Conditional on $w$, the labels are mutually independent, with:
$$y_i \mid x_i, w \;\sim\; \mathcal{N}\left(w^{\mathsf{T}}x_i,\ 1\right), \qquad i = 1,\dots,n.$$

Let $\widehat{w}_{MAP}$ denote the maximum a posteriori estimate of $w$. For which value of $\lambda$ do the two optimization problems become identical (equivalently, for which $\lambda$ does $\widehat{w}_R = \widehat{w}_{MAP}$ hold for every dataset)?

![screenshot of Q9](screenshots/q09.png)

- **A.** $$\lambda = \sigma^2$$
- **B.** $$\lambda = \dfrac{1}{\sigma^2}$$
- **C.** $$\lambda = \dfrac{1}{2\sigma^2}$$
- **D.** $\lambda = 1$

**Correct answer:** B

---
