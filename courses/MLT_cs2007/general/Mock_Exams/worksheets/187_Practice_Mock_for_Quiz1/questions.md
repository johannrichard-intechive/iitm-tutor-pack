---
title: "Practice Mock for Quiz1"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Mock Exams"
type: "Practice"
mode: "Practice"
deadline: "Nov 15, 2026 11:59 PM IST"
questions: 12
question_types: {"Typed answer (numeric / short text)": 4, "Single choice": 6, "Multiple choice (select all that apply)": 2}
answer_key: true
qid: "MLT W0 #187"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=278"
---

# Practice Mock for Quiz1

**Course:** Sep 2026 - MLT · **Week:** Mock Exams · **Type:** Practice · **Questions:** 12

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 2
Common data for Q1, Q2:
Upon performing standard PCA on a centered dataset in $\mathbb{R}^{3}$, we get the principal components to be:
$ \mathbf{w}_1 = \begin{bmatrix} 1\\ 0\\ 0 \end{bmatrix},\quad \mathbf{w}_2 = \begin{bmatrix} 0\\ 1\\ 0 \end{bmatrix},\quad \mathbf{w}_3 = \begin{bmatrix} 0\\ 0\\ 1 \end{bmatrix} $
$\mathbf{C}$ is the covariance matrix of the centered dataset. The off-diagonal entries are hidden from your view:
$ \mathbf{C} = \begin{bmatrix} 15 & a & b\\ a & 9 & c\\ b & c & 3 \end{bmatrix} $
$\begin{bmatrix}x_1 \quad x_2 \quad x_3\end{bmatrix}^T$ denotes a data-point. Here, $x_1, x_2, x_3$ are the three features.
**Note**: The word standard indicates that no kernel has been used.
Upon performing standard PCA on a centered dataset in $\mathbb{R}^{3}$, we get the principal components to be: $ \mathbf{w}_1 = \begin{bmatrix} 1\\ 0\\ 0 \end{bmatrix},\quad \mathbf{w}_2 = \begin{bmatrix} 0\\ 1\\ 0 \end{bmatrix},\quad \mathbf{w}_3 = \begin{bmatrix} 0\\ 0\\ 1 \end{bmatrix} $
$\mathbf{C}$ is the covariance matrix of the centered dataset. The off-diagonal entries are hidden from your view:
$ \mathbf{C} = \begin{bmatrix} 15 & a & b\\ a & 9 & c\\ b & c & 3 \end{bmatrix} $ $\begin{bmatrix}x_1 \quad x_2 \quad x_3\end{bmatrix}^T$ denotes a data-point. Here, $x_1, x_2, x_3$ are the three features.
**Note**: The word standard indicates that no kernel has been used.

## MLT W0 #187 Q1 — Question 1 / 12 (3 marks) — Typed answer (numeric / short text)

What is the variance along the first principal component?

![screenshot of Q1](screenshots/q01.png)


**Correct answer:** 15

---

## MLT W0 #187 Q2 — Question 2 / 12 (3 marks) — Single choice

The off-diagonal elements of $C$ correspond to the covariance between a pair of features $(x_i, x_j)$ with $i \ne j$. Which of the following statements about the features of this dataset is true?

![screenshot of Q2](screenshots/q02.png)

- **A.** Each pair of features has a strong positive correlation. For instance, if $x_1$ increases, then $x_2$ also increases.
- **B.** Each pair of features has a strong negative correlation. For instance, if $x_1$ increases, then $x_2$ decreases.
- **C.** Each pair of features is uncorrelated. For instance, if $x_1$ increases, we can say nothing about the trend of $x_2$.
- **D.** Unless we know the exact values of the off-diagonal elements $a, b$ and $c$, we can’t comment about the correlation among features.

**Correct answer:** C

---

## Shared context

The information below is common to Questions 3 to 12
Common data for Q1, Q2:
Upon performing standard PCA on a centered dataset in $\mathbb{R}^{3}$, we get the principal components to be:
$ \mathbf{w}_1 = \begin{bmatrix} 1\\ 0\\ 0 \end{bmatrix},\quad \mathbf{w}_2 = \begin{bmatrix} 0\\ 1\\ 0 \end{bmatrix},\quad \mathbf{w}_3 = \begin{bmatrix} 0\\ 0\\ 1 \end{bmatrix} $
$\mathbf{C}$ is the covariance matrix of the centered dataset. The off-diagonal entries are hidden from your view:
$ \mathbf{C} = \begin{bmatrix} 15 & a & b\\ a & 9 & c\\ b & c & 3 \end{bmatrix} $
$\begin{bmatrix}x_1 \quad x_2 \quad x_3\end{bmatrix}^T$ denotes a data-point. Here, $x_1, x_2, x_3$ are the three features.
**Note**: The word standard indicates that no kernel has been used.

## MLT W0 #187 Q3 — Question 3 / 12 (3 marks) — Single choice

Let $k : \mathbb{R} \times \mathbb{R} \to \mathbb{R}$ be a valid kernel. Is $x_1x_2k(x_1, x_2)$ a valid kernel? Here, $x_1, x_2 \in \mathbb{R}$?

![screenshot of Q3](screenshots/q03.png)

- **A.** Yes
- **B.** No

**Correct answer:** A

---

## MLT W0 #187 Q4 — Question 4 / 12 (4 marks) — Single choice

Consider that we introduce negative marking in this exam. After getting the results, you observe that eight of your friends $f_1, \ldots, f_8$ have scored the following marks respectively:
{5, 6, -2, -3, 1, 7, -4, -1}.
You want to cluster your friends into two groups based on their marks by using the Lloyd’s algorithm.
You initialize the algorithm by keeping the first four friends, i.e., $f_{1}, f_{2}, f_{3}, f_{4}$ in cluster 1 $(C_{1})$ and the last four friends, i.e., $f_{5}, f_{6}, f_{7}, f_{8}$ in cluster 2 $(C_{2})$.
How would the clusters look like after executing one step of Lloyd’s algorithm?

![screenshot of Q4](screenshots/q04.png)

- **A.** $C_{1}: (f_{1}, f_{2}, f_{3}, f_{4}), C_{2}: (f_{5}, f_{6}, f_{7}, f_{8})$
- **B.** $C_{1}: (f_{1}, f_{2}, f_{5}, f_{6}), C_{2}: (f_{3}, f_{4}, f_{7}, f_{8})$
- **C.** $C_{1}: (f_{1}, f_{2}, f_{6}), C_{2}: (f_{3}, f_{4}, f_{5}, f_{7}, f_{8})$
- **D.** $C_{1}: (f_{2}, f_{4}, f_{6}), C_{2}: (f_{1}, f_{3}, f_{5}, f_{7}, f_{8})$

**Correct answer:** C

---

## MLT W0 #187 Q5 — Question 5 / 12 (3 marks) — Single choice

Let $X$ be the data matrix of shape $(d, n)$ and $y$ be the corresponding label vector. A linear regression model of the form $\hat{y}_i = w^T x_i$ is fit using the squared error on the same dataset. If the solution $w^*$ to the optimization problem is orthogonal to the subspace spanned by the data points (columns of matrix $X$), what will be the squared error?

![screenshot of Q5](screenshots/q05.png)

- **A.** 0
- **B.** 1
- **C.** $\|y\|^2$
- **D.** Insufficient information to answer

**Correct answer:** C

---

## MLT W0 #187 Q6 — Question 6 / 12 (3 marks) — Single choice

Which of the following regression model will certainly achieve zero training error on a given training dataset where the error is defined as the sum of squared error? Assume that $x_i\ \epsilon\ \mathbb{R^{d}}$ is the $i^{th}$ data point and $y_i\ \epsilon\ \mathbb{R} $ is the corresponding label.

![screenshot of Q6](screenshots/q06.png)

- **A.** $h(x_i)$ = $\bar{y}$ $\forall i$, where $\bar{y}$ is the average of all the labels.
- **B.** $h(x_i) = w^{T} x_{i}$ $\forall i$, where $w \epsilon\ \mathbb{R}^{d}$
- **C.** $h(x_i)$ = $c$ where $c$ is a constant.
- **D.** $h(x_i) = y_i$ $ \forall i$

**Correct answer:** D

---

## MLT W0 #187 Q7 — Question 7 / 12 (3 marks) — Multiple choice (select all that apply)

A clustering of 200 data points in $\mathbb{R}^2$ was done using Lloyd’s algorithm with $K = 3$. You are told that the points $[1,1]^T$, $[4,1]^T$, and $[3,3]^T$ are in the same cluster. Which of the following points will definitely lie in the same cluster?(If there are any ties with this cluster, they should be assigned exclusively to this cluster.)

![screenshot of Q7](screenshots/q07.png)

- **A.** $[4, 2]^T$
- **B.** $[3, 2]^T$
- **C.** $[0, 0]^T$
- **D.** $[2, 2]^T$

**Correct answer:** B, D

---

## MLT W0 #187 Q8 — Question 8 / 12 (3 marks) — Typed answer (numeric / short text)

When PCA applied to a dataset in $\mathbb{R}^5$, eigenvalues of covariance matrix are 10, 15, 9, 0, 0 and corresponding eigen vectors are$[\frac{1}{\sqrt{2}} \ \frac{1}{\sqrt{2}}, 0 , 0 , 0]^T, [-\frac{1}{\sqrt{2}} \ \frac{1}{\sqrt{2}}, 0 , 0 , 0]^T,[0 , 0 , 1 , 0 , 0]^T,[0 , 0 , 0 , \frac{1}{\sqrt{2}} , -\frac{1}{\sqrt{2}}]^T, [0 , 0 , 0 , \frac{1}{\sqrt{2}} , \frac{1}{\sqrt{2}}]^T$. When we reconstruct the point $[1, 2, 3, 0, 0]^T$ using the first three principal components, then what is the reconstruction error?

![screenshot of Q8](screenshots/q08.png)


**Correct answer:** 0

---

## MLT W0 #187 Q9 — Question 9 / 12 (4 marks) — Typed answer (numeric / short text)

Suppose you have been given a task of estimating the conversion rate of google click of new online advertisement campaign. You have collected data from a limited sample of 50 users, where 12 of them have converted. You want to use Bayesian estimation with a prior distribution to provide a more robust estimate of the conversion rate. Assume you have prior information and you decide to use a beta distribution as your prior. You choose a beta distribution with parameters $\alpha$= 3 and $\beta$ = 4 to capture your prior beliefs. Calculate the posterior mean. Enter the answer correct to two decimal places.

![screenshot of Q9](screenshots/q09.png)


**Correct answer:** range: 0.20 – 0.30

---

## MLT W0 #187 Q10 — Question 10 / 12 (4 marks) — Single choice

Consider the following dataset with two features.
                                   ![image](images/5568972130877440.png)

Which of the following properties does the solution $w$ satisfy that fits the linear regression model $y = w^{T} x$?

![screenshot of Q10](screenshots/q10.png)

- **A.** $w$ $\epsilon$ $S$ where S = $\{u = [u1, u2]^ T\in \mathbb{R}^2 : u_1 = u_2\}$
- **B.** $w$ $\epsilon$ $S$ where S = $\{u = [u1, u2]^ T\in \mathbb{R}^2 : u_1 = -u_2\}$
- **C.** $w$ $\epsilon$ $S$ where S = $\{u = [u1, u2]^ T\in \mathbb{R}^2 : u_1 = -2u_2\}$
- **D.** $w$ $\epsilon$ $S$ where S = $\{u = [u1, u2]^ T\in \mathbb{R}^2 : u_1 = 2u_2\}$

**Correct answer:** A

---

## MLT W0 #187 Q11 — Question 11 / 12 (4 marks) — Typed answer (numeric / short text)

Consider a GMM with two components: $ \pi_1 = 0.3,\quad \pi_2 = 0.7\\\\ \mu_1 = 0,\quad \sigma_1^2 = 1\\\\ \mu_2 = 1,\quad \sigma_2^2 = 2\\\\ $
What is the probability that the point $x = 1.2$ comes from the first component? Use the following table for your reference. Here, $\mathcal{N}(x, \mu, \sigma^2)$ is the density of the Gaussian with mean $ \mu$ and variance $\sigma^2 $ evaluated at $x$.
                                ![image](images/4667983253209088.png)
Enter your answer correct to two decimal places.

![screenshot of Q11](screenshots/q11.png)


**Correct answer:** 0.23

---

## MLT W0 #187 Q12 — Question 12 / 12 (3 marks) — Multiple choice (select all that apply)

Which of the following statements about kernel PCA is/are always true?

![screenshot of Q12](screenshots/q12.png)

- **A.** The number of principal components corresponding to nonzero eigenvalues obtained using kernel PCA on $d$ dimensional dataset cannot be more than $d$.
- **B.** For every transformation mapping $\phi: \mathbb{R}^d \rightarrow \mathbb{R}^D$, there exists a valid kernel function.
- **C.** For two valid kernels $k_1, k_2: \mathbb{R}^d \times \mathbb{R}^d \rightarrow \mathbb{R}$, $ak_1+bk_2$ is a valid kernel function. Here both $a$ and $b$ are positive real numbers.
- **D.** The output of a valid kernel function can never be a negative real number.

**Correct answer:** B, C

---
