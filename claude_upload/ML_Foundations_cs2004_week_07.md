# Sep 2026 - ML Foundations — Week 07

Images are referenced by path inside the pack; upload the week's images or screenshots alongside this file if a question depends on a figure.

# Lessons

# L7.1: Principal Component Analysis

**Course:** Sep 2026 - ML Foundations · **Week:** Week 7 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=143

**Video:** https://www.youtube.com/watch?v=K5vOOARxVyU

Objectives
Learning Outcomes:

Learn about future selection
Central ideas of principal component analysis
Derivation of the PCA algorithm, reconstruction error and variance of the projected data

Video Transcript

Transcript not available for this lesson.


# L7.2: Principal Component Analysis (Contd.)

**Course:** Sep 2026 - ML Foundations · **Week:** Week 7 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=145

**Video:** https://www.youtube.com/watch?v=TDlSb1-QhhA

Objectives
Learning Outcomes:

Principal component analysis derivation continued
Example problem on projecting data in one dimension

Video Transcript

Transcript not available for this lesson.


# L7.3: PCA as maximizing variance

**Course:** Sep 2026 - ML Foundations · **Week:** Week 7 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=147

**Video:** https://www.youtube.com/watch?v=BHovu_rftQA

Objectives
Learning Outcomes:

Using PCA for maximizing variance of the projected data
Principal directions and principal components
Example problem and solution

Video Transcript

Transcript not available for this lesson.


# L7.4: PCA in higher dimensions

**Course:** Sep 2026 - ML Foundations · **Week:** Week 7 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=149

**Video:** https://www.youtube.com/watch?v=d0Ch0S1hAs8

Objectives
Learning Outcomes:
Reformulate the problem of finding eigenvectors in the higher dimension
PCA in higher dimensions

Video Transcript

Transcript not available for this lesson.


# Tutorial 7.1 Principal Component Analysis

**Course:** Sep 2026 - ML Foundations · **Week:** Week 7 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=151

**Video:** https://www.youtube.com/watch?v=XrDPtTvuYz4

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# Worksheets


# AQ7.1: Activity Questions 1 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Week:** Week 7 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## ML W7 #109 Q1 — Question 1 / 4 (1 mark) — Single choice

Which of the following statements is/are true regarding PCA?

The data is projected onto a lower dimensional subspace.
The reconstruction error is minimised.
The variance of the projected data is maximised.

![screenshot of Q1](courses/ML_Foundations_cs2004/week_07/worksheets/109_AQ7.1_Activity_Questions_1_-_Not_Graded/screenshots/q01.png)

- **A.** 1 and 2
- **B.** 2 and 3
- **C.** 1, 2 and 3
- **D.** only 2

---

## ML W7 #109 Q2 — Question 2 / 4 (1 mark) — Single choice

For orthonormal vectors $u_1$ and $u_2$, $||3u_1 + 4u_2||^2$ is equal to

![screenshot of Q2](courses/ML_Foundations_cs2004/week_07/worksheets/109_AQ7.1_Activity_Questions_1_-_Not_Graded/screenshots/q02.png)

- **A.** 16
- **B.** 25
- **C.** 5
- **D.** 7

---

## ML W7 #109 Q3 — Question 3 / 4 (1 mark) — Multiple choice (select all that apply)

An $n\times n$ matrix $A$ has $n$ distinct eigenvalues. Which of the following could be valid statements about $A$.

![screenshot of Q3](courses/ML_Foundations_cs2004/week_07/worksheets/109_AQ7.1_Activity_Questions_1_-_Not_Graded/screenshots/q03.png)

- **A.** $A$ is diagonalizable.
- **B.** $A$ has linearly independent eigenvectors say $x_1, x_2, ..., x_n$.
- **C.** Eigenvector matrix $X = \begin{bmatrix} x_1 & x_2 & \dots & x_n \end{bmatrix}$ is an invertible matrix.
- **D.** None of these.

---

## ML W7 #109 Q4 — Question 4 / 4 (1 mark) — Multiple choice (select all that apply)

Given $A = MCM^{-1}$, if $\lambda$ and $x$ are the eigenvalue and the corresponding eigenvector of $C$ respectively, which of the following are true statements about $A$?

![screenshot of Q4](courses/ML_Foundations_cs2004/week_07/worksheets/109_AQ7.1_Activity_Questions_1_-_Not_Graded/screenshots/q04.png)

- **A.** $C^k$ has eigenvalue = $\lambda$, eigen vector = $x$
- **B.** $C^k$ has eigenvalue = $\lambda^k$, eigen vector = $x$
- **C.** $A$ has eigenvalue = $\lambda$, eigen vector = $M^{-1}x$
- **D.** $A$ has eigenvalue = $\lambda$, eigen vector = $Mx$

---



# AQ7.2: Activity Questions 2 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Week:** Week 7 · **Type:** Activity Questions · **Questions:** 5

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## ML W7 #111 Q1 — Question 1 / 5 (1 mark) — Single choice

For the data set $D=\Bigg\{\begin{bmatrix} 1\\-1 \end{bmatrix},\begin{bmatrix} 1\\1 \end{bmatrix},\begin{bmatrix} -1\\-1 \end{bmatrix}\Bigg\}$, the mean, $\bar{x}$ is

![screenshot of Q1](courses/ML_Foundations_cs2004/week_07/worksheets/111_AQ7.2_Activity_Questions_2_-_Not_Graded/screenshots/q01.png)

- **A.** $\begin{bmatrix} \frac{1}{3}\\ \frac{-1}{3} \end{bmatrix}$
- **B.** $\begin{bmatrix} \frac{1}{3}\\ \frac{1}{3} \end{bmatrix}$
- **C.** $\begin{bmatrix} \frac{-1}{3}\\ \frac{-1}{3} \end{bmatrix}$
- **D.** $\begin{bmatrix} 1\\ 1 \end{bmatrix}$

---

## ML W7 #111 Q2 — Question 2 / 5 (1 mark) — Single choice

For the data set $D=\Bigg\{\begin{bmatrix} 1\\-1 \end{bmatrix},\begin{bmatrix} 1\\1 \end{bmatrix},\begin{bmatrix} -1\\-1 \end{bmatrix}\Bigg\}$, the matrix, $C=\frac{1}{n}\sum_{i=1}^{n} (x_i-\bar x)(x_i-\bar x)^T $ is

![screenshot of Q2](courses/ML_Foundations_cs2004/week_07/worksheets/111_AQ7.2_Activity_Questions_2_-_Not_Graded/screenshots/q02.png)

- **A.** $\begin{bmatrix} \frac{8}{9} & \frac{16}{9}\\ \frac{16}{9} & \frac{16}{9} \end{bmatrix}$
- **B.** $\begin{bmatrix} \frac{8}{9} & \frac{4}{9}\\ \frac{4}{9} & \frac{8}{9} \end{bmatrix}$
- **C.** $\begin{bmatrix} \frac{8}{27} & \frac{16}{9}\\ \frac{16}{9} & \frac{16}{9} \end{bmatrix}$
- **D.** $\begin{bmatrix} \frac{8}{9} & \frac{16}{9}\\ \frac{16}{27} & \frac{16}{27} \end{bmatrix}$

---

## ML W7 #111 Q3 — Question 3 / 5 (1 mark) — Multiple choice (select all that apply)

Which of the following is applicable to PCA?

![screenshot of Q3](courses/ML_Foundations_cs2004/week_07/worksheets/111_AQ7.2_Activity_Questions_2_-_Not_Graded/screenshots/q03.png)

- **A.** Project data in the lower dimension so that reconstruction error is minimized.
- **B.** Project data in the lower dimension so that reconstruction error is maximized.
- **C.** Project data in the lower dimension so that variance of the projected data is maximized.
- **D.** Project data in the lower dimension so that variance of the projected data is minimized.

---

## ML W7 #111 Q4 — Question 4 / 5 (1 mark) — Single choice

For the data set $D=\Bigg\{\begin{bmatrix} 1\\0 \end{bmatrix},\begin{bmatrix} 0\\1 \end{bmatrix},\begin{bmatrix} -1\\-1 \end{bmatrix}\Bigg\}$, the projected data using PCA in one dimension is

![screenshot of Q4](courses/ML_Foundations_cs2004/week_07/worksheets/111_AQ7.2_Activity_Questions_2_-_Not_Graded/screenshots/q04.png)

- **A.** $\Bigg\{\begin{bmatrix} \frac{1}{2}\\\frac{1}{2} \end{bmatrix},\begin{bmatrix} \frac{1}{2}\\\frac{1}{2} \end{bmatrix},\begin{bmatrix} -1\\-1 \end{bmatrix}\Bigg\}$
- **B.** $\Bigg\{\begin{bmatrix} \frac{1}{2}\\\frac{1}{2} \end{bmatrix},\begin{bmatrix} \frac{-1}{2}\\\frac{1}{2} \end{bmatrix},\begin{bmatrix} -1\\-1 \end{bmatrix}\Bigg\}$
- **C.** $\Bigg\{\begin{bmatrix} \frac{-1}{2}\\\frac{1}{2} \end{bmatrix},\begin{bmatrix} \frac{1}{2}\\\frac{1}{2} \end{bmatrix},\begin{bmatrix} -1\\-1 \end{bmatrix}\Bigg\}$
- **D.** $\Bigg\{\begin{bmatrix} \frac{-1}{2}\\\frac{1}{2} \end{bmatrix},\begin{bmatrix} \frac{-1}{2}\\\frac{1}{2} \end{bmatrix},\begin{bmatrix} -1\\-1 \end{bmatrix}\Bigg\}$

---

## ML W7 #111 Q5 — Question 5 / 5 (1 mark) — Single choice

For the data set $D=\Bigg\{\begin{bmatrix} 1\\0 \end{bmatrix},\begin{bmatrix} 0\\1 \end{bmatrix},\begin{bmatrix} -1\\-1 \end{bmatrix}\Bigg\}$, the mean squared reconstruction error for PCA in one dimension is:

![screenshot of Q5](courses/ML_Foundations_cs2004/week_07/worksheets/111_AQ7.2_Activity_Questions_2_-_Not_Graded/screenshots/q05.png)

- **A.** 0
- **B.** 0.33
- **C.** 0.67

---



# AQ7.3: Activity Questions 3 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Week:** Week 7 · **Type:** Activity Questions · **Questions:** 3

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## ML W7 #113 Q1 — Question 1 / 3 (1 mark) — Single choice

The projection of a data point $x \in \mathbb{R}^{n}$ onto a line passing through the vector $u \in \mathbb{R}^{n}$ with $\|u\| = 1$ is given by

![screenshot of Q1](courses/ML_Foundations_cs2004/week_07/worksheets/113_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q01.png)

- **A.** $(x^Tu)(u)$
- **B.** $(xu^T)(u) $
- **C.** $(u^T u)x$
- **D.** $(xu^T)(u^T)$

---

## ML W7 #113 Q2 — Question 2 / 3 (1 mark) — Single choice

For a data set $D = \{x_1,x_2,.....\}$ that is centered around $\bar x$, the projected variance along $u$ is

![screenshot of Q2](courses/ML_Foundations_cs2004/week_07/worksheets/113_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q02.png)

- **A.** $\frac{1}{n} \sum_{i=1}^{n} (x_i^Tu-\bar x^Tu)^2 $
- **B.** $\frac{1}{n} \sum_{i=1}^{n} (x_i^Tu+\bar x^Tu)^2 $
- **C.** $\frac{1}{n} \sum_{i=1}^{n} (x_i^Tu-\bar x^Tu) $
- **D.** $\frac{1}{n} \sum_{i=1}^{n} (x_i^Tu+\bar x^Tu) $

---

## ML W7 #113 Q3 — Question 3 / 3 (1 mark) — Single choice

Consider $X$, an $n\times n$ matrix whose columns represent a set of $n$ data-points in $\mathbb{R}^{n}$. Select the most appropriate statement about the rank of the matrix given below:
$$C = \frac{1}{n} \sum \limits_{i=1}^{n} (x_i - \bar{x}) (x_i - \bar{x})^T$$
where $\bar{x}$ is the mean of the data-points (columns).

![screenshot of Q3](courses/ML_Foundations_cs2004/week_07/worksheets/113_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q03.png)

- **A.** $\text{rank}(C) < n$
- **B.** $\text{rank}(C) \le n$
- **C.** $\text{rank}(C) > n$
- **D.** $\text{rank}(C) = n$

---



# AQ7.4: Activity Questions 4 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Week:** Week 7 · **Type:** Activity Questions · **Questions:** 3

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## ML W7 #115 Q1 — Question 1 / 3 (1 mark) — Single choice

If $u$ is an eigenvector of a matrix $XX^T$, then

![screenshot of Q1](courses/ML_Foundations_cs2004/week_07/worksheets/115_AQ7.4_Activity_Questions_4_-_Not_Graded/screenshots/q01.png)

- **A.** $Xu$ is an eigenvector of $X^TX$.
- **B.** $X^Tu$ is an eigenvector of $X^TX$.
- **C.** $uX$ is an eigenvector of $X^TX$.
- **D.** None of these.

---

## ML W7 #115 Q2 — Question 2 / 3 (1 mark) — Single choice

In PCA, to minimize the reconstruction error for k-dimensional projection of m-dimensional data where $ k < m$

![screenshot of Q2](courses/ML_Foundations_cs2004/week_07/worksheets/115_AQ7.4_Activity_Questions_4_-_Not_Graded/screenshots/q02.png)

- **A.** Select eigenvectors corresponding to top k eigenvalues
- **B.** Select eigenvectors corresponding to least k eigenvalues
- **C.** Select remaining eigenvectors discarding eigenvectors corresponding to top k eigenvalues
- **D.** Select remaining eigenvectors discarding eigenvectors corresponding to least k eigenvalues

---

## ML W7 #115 Q3 — Question 3 / 3 (1 mark) — Multiple choice (select all that apply)

Which of the following is/are true about principal component analysis? Assume no two eigen vectors of the covariance matrix $C = \frac{1}{n} \Sigma_{i=1}^{n} (x_i - \bar{x}) (x_i - \bar{x})^T$ where $x_i, i=1,2,\ldots,n$ represent data points, have the same eigenvalue.

![screenshot of Q3](courses/ML_Foundations_cs2004/week_07/worksheets/115_AQ7.4_Activity_Questions_4_-_Not_Graded/screenshots/q03.png)

- **A.** Appending a 1 to the end of every data point does not change the results of performing PCA (except that the useful principal component vectors have an extra 0 at the end, and there’s one extra useless component with eigenvalue zero).
- **B.** If you perform a 90 degree clockwise rotation of the data points before performing PCA, the largest eigenvalue does not change.
- **C.** If you perform a 90 degree clockwise rotation of the data points before performing PCA, the variance along each eigen vectors does not change.
- **D.** None of these.

---



# Practice Assignment 7 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Week:** Week 7 · **Type:** Practice · **Questions:** 6

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## ML W7 #117 Q1 — Question 1 / 6 (1 mark) — Single choice

Questions 1-6 are based on common data.

Consider the data points $x_1, x_2, x_3$ to answer the following questions.

$x_1 = \begin{bmatrix} 0 \\ 2 \end{bmatrix}$,
$x_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$,
$x_3 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$

![screenshot of Q1](courses/ML_Foundations_cs2004/week_07/worksheets/117_Practice_Assignment_7_-_Not_Graded/screenshots/q01.png)

- **A.** $\begin{bmatrix} 0 \\ 0 \end{bmatrix}$
- **B.** $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$
- **C.** $\begin{bmatrix} 0 \\ 1 \end{bmatrix}$
- **D.** $\begin{bmatrix} 0.5 \\ 0.5 \end{bmatrix}$

---

## ML W7 #117 Q2 — Question 2 / 6 (1 mark) — Single choice

Questions 1-6 are based on common data.

Consider the data points $x_1, x_2, x_3$ to answer the following questions.

$x_1 = \begin{bmatrix} 0 \\ 2 \end{bmatrix}$,
$x_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$,
$x_3 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$

![screenshot of Q2](courses/ML_Foundations_cs2004/week_07/worksheets/117_Practice_Assignment_7_-_Not_Graded/screenshots/q02.png)

- **A.** $\begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$
- **B.** $\begin{bmatrix} 0.5 & 0.5 \\ 0.5 & 0.5 \end{bmatrix}$
- **C.** $\begin{bmatrix} 0.67 & -0.67 \\ -0.67 & 0.67 \end{bmatrix}$
- **D.** $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$

---

## ML W7 #117 Q3 — Question 3 / 6 (1 mark) — Single choice

Questions 1-6 are based on common data.

Consider the data points $x_1, x_2, x_3$ to answer the following questions.

$x_1 = \begin{bmatrix} 0 \\ 2 \end{bmatrix}$,
$x_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$,
$x_3 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$

![screenshot of Q3](courses/ML_Foundations_cs2004/week_07/worksheets/117_Practice_Assignment_7_-_Not_Graded/screenshots/q03.png)

- **A.** 0.5, 0.5
- **B.** 1, 1
- **C.** $\dfrac{4}{3}$, 0
- **D.** 0, 0

---

## ML W7 #117 Q4 — Question 4 / 6 (1 mark) — Single choice

Questions 1-6 are based on common data.

Consider the data points $x_1, x_2, x_3$ to answer the following questions.

$x_1 = \begin{bmatrix} 0 \\ 2 \end{bmatrix}$,
$x_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$,
$x_3 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$

![screenshot of Q4](courses/ML_Foundations_cs2004/week_07/worksheets/117_Practice_Assignment_7_-_Not_Graded/screenshots/q04.png)

- **A.** $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$
- **B.** $\begin{bmatrix} 0.5 & 0.5 \\ 1 & 1 \end{bmatrix}$
- **C.** $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$
- **D.** $\begin{bmatrix} -0.707 & 0.707 \\ 0.707 & 0.707 \end{bmatrix}$

---

## ML W7 #117 Q5 — Question 5 / 6 (1 mark) — Single choice

Questions 1-6 are based on common data.

Consider the data points $x_1, x_2, x_3$ to answer the following questions.

$x_1 = \begin{bmatrix} 0 \\ 2 \end{bmatrix}$,
$x_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$,
$x_3 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$

![screenshot of Q5](courses/ML_Foundations_cs2004/week_07/worksheets/117_Practice_Assignment_7_-_Not_Graded/screenshots/q05.png)

- **A.** $z_1^{\prime} = \begin{bmatrix} 1 \\ 1\end{bmatrix}$, $z_2^{\prime} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$, $z_3^{\prime} = \begin{bmatrix} 1 \\ 1\end{bmatrix}$
- **B.** $z_1^{\prime} = \begin{bmatrix} 0.5 \\ 0.5 \end{bmatrix}$, $z_2^{\prime} = \begin{bmatrix} 0 \\ 0\end{bmatrix}$, $z_3^{\prime} = \begin{bmatrix} -0.5 \\ -0.5 \end{bmatrix}$
- **C.** $z_1^{\prime} = \begin{bmatrix} 0 \\ 2\end{bmatrix}$, $z_2^{\prime} = \begin{bmatrix} 1 \\ 1\end{bmatrix}$, $z_3^{\prime} = \begin{bmatrix} 2 \\ 0\end{bmatrix}$
- **D.** $z_1^{\prime} = \begin{bmatrix} -1 \\ 1\end{bmatrix}$, $z_2^{\prime} = \begin{bmatrix} 0 \\ 0\end{bmatrix}$, $z_3^{\prime} = \begin{bmatrix} 1 \\ -1\end{bmatrix}$

---

## ML W7 #117 Q6 — Question 6 / 6 (1 mark) — Single choice

Questions 1-6 are based on common data.

Consider the data points $x_1, x_2, x_3$ to answer the following questions.

$x_1 = \begin{bmatrix} 0 \\ 2 \end{bmatrix}$,
$x_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$,
$x_3 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$

![screenshot of Q6](courses/ML_Foundations_cs2004/week_07/worksheets/117_Practice_Assignment_7_-_Not_Graded/screenshots/q06.png)

- **A.** 1
- **B.** 0
- **C.** 10
- **D.** 20

---



# Graded Assignment 7

**Course:** Sep 2026 - ML Foundations · **Week:** Week 7 · **Type:** Graded · **Questions:** 20

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 6
Questions 1-6 are based on common data

Consider these data points to answer the following

questions: $x_1 = \begin{bmatrix} 0 \\ 1 \\ 2 \end{bmatrix}$, $x_2 = \begin{bmatrix} 1 \\ 1 \\ 1\end{bmatrix}$, $x_3 = \begin{bmatrix} 2 \\ 1 \\ 0 \end{bmatrix}$

## ML W7 #118 Q1 — Question 1 / 20 (1 mark) — Single choice

The mean vector of the data points $x_1, x_2, x_3$, denoted by $\bar{x}$, is

![screenshot of Q1](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q01.png)

- **A.** $\begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}$
- **B.** $\begin{bmatrix} 1 \\ 1 \\ 1\end{bmatrix}$
- **C.** $\begin{bmatrix} 0.9 \\ 0.6 \\ 0.3\end{bmatrix}$
- **D.** $\begin{bmatrix} 0.5 \\ 0.5 \\ 0.5 \end{bmatrix}$

**Correct answer:** B

---

## ML W7 #118 Q2 — Question 2 / 20 (2 marks) — Single choice

The covariance matrix $C = \cfrac{1}{n} \large \sum \limits_{i=1}^{n} (x_i - \bar{x}) (x_i - \bar{x})^T$ of the data points $x_1, x_2, x_3$ is

![screenshot of Q2](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q02.png)

- **A.** $\begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$
- **B.** $\begin{bmatrix} 0.33 & 0 & 0.33 \\ 0 & 0 & 0 \\ 0.33 & 0 & 0.33 \end{bmatrix}$
- **C.** $\begin{bmatrix} 0.67 & 0 & -0.67 \\ 0 & 0 & 0 \\ -0.67 & 0 & 0.67 \end{bmatrix}$
- **D.** $\begin{bmatrix} 2.88 & 0 & 1.44 \\ 0 & 0 & 0 \\ 1.44 & 0 & 2.88\end{bmatrix}$

**Correct answer:** C

---

## ML W7 #118 Q3 — Question 3 / 20 (2 marks) — Single choice

The eigenvalues of the covariance matrix $C$ are: (Note: The eigenvalues should be arranged in the descending order from left to right.)

![screenshot of Q3](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q03.png)

- **A.** 2.66, 1.18, 0
- **B.** 1.22, 0.74, 0.34
- **C.** 1.33, 0, 0
- **D.** 0.56, 0.33, 0.14

**Correct answer:** C

---

## ML W7 #118 Q4 — Question 4 / 20 (2 marks) — Single choice

The eigenvectors matrix of the covariance matrix $C$ are: (Note: The eigenvectors should be arranged in the descending order of eigenvalues from left to right in the matrix.)

![screenshot of Q4](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q04.png)

- **A.** $\begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 1 \end{bmatrix}$
- **B.** $\begin{bmatrix} 0.71 & 0 & 1 \\ 0 & 0.71 & 0 \\ 0.71 & 0.71 & 0 \end{bmatrix}$
- **C.** $\begin{bmatrix} -0.71 & 0 & 0.71 \\ 0 & 1 & 0 \\ 0.71 & 0 & 0.71 \end{bmatrix}$
- **D.** $\begin{bmatrix} 0.33 & 0 & 0 \\ 0.33 & 1 & 0 \\ 0.34 & 0 & 1 \end{bmatrix}$

**Correct answer:** C

---

## ML W7 #118 Q5 — Question 5 / 20 (1 mark) — Single choice

Let us call the centered data-points $x_1^{\prime}, x_2^{\prime}, x_3^{\prime}$. The centered data-points are projected onto the one-dimensional subspace spanned by the eigenvector corresponding to the largest eigenvalue giving the points $z_1^{\prime}, z_2^{\prime}, z_3^{\prime}$. Which of the following is true?

![screenshot of Q5](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q05.png)

- **A.** $z_1^{\prime} = \begin{bmatrix} 1 \\ 1 \\ 1\end{bmatrix}$, $z_2^{\prime} = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$, $z_3^{\prime} = \begin{bmatrix} 1 \\ 1 \\ 1\end{bmatrix}$
- **B.** $z_1^{\prime} = \begin{bmatrix} 0.5 \\ 0.5 \\ 0.5 \end{bmatrix}$, $z_2^{\prime} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}$, $z_3^{\prime} = \begin{bmatrix} -0.5 \\ -0.5 \\ -0.5 \end{bmatrix}$
- **C.** $z_1^{\prime} = \begin{bmatrix} -1 \\ 0 \\ 1\end{bmatrix}$, $z_2^{\prime} = \begin{bmatrix} 0 \\ 0 \\ 0\end{bmatrix}$, $z_3^{\prime} = \begin{bmatrix} 1 \\ 0\\ -1\end{bmatrix}$
- **D.** $z_1^{\prime} = \begin{bmatrix} 0 \\ 1 \\ 2.0164 \end{bmatrix}$, $z_2^{\prime} = \begin{bmatrix} 1.0082 \\ 1 \\ 1.0082\end{bmatrix}$, $z_3^{\prime} = \begin{bmatrix} 2.0164 \\ 1 \\ 0 \end{bmatrix}$

**Correct answer:** C

---

## ML W7 #118 Q6 — Question 6 / 20 (1 mark) — Single choice

Now, add the mean of the original dataset to each of the projections $z_1^{\prime}, z_2^{\prime}, z_3^{\prime}$ to get the reconstructed data-points $z_1, z_2, z_3$.

The reconstruction error J is given by $\cfrac{1}{n} \large \sum \limits_{i=1}^{n} {\|x_i - z_i\|}^2$.

What is the reconstruction error?

![screenshot of Q6](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q06.png)

- **A.** $6.724 \times 10^{-1}$
- **B.** $0$
- **C.** $10$
- **D.** $20$

**Correct answer:** B

---

## ML W7 #118 Q7 — Question 7 / 20 (2 marks) — Multiple choice (select all that apply)

Which of the following is/are true about PCA?

![screenshot of Q7](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q07.png)

- **A.** PCA is a supervised learning method
- **B.** If $v_i$ and $v_j$ are two principal components with $i \neq j$, then $v_i^{T} v_j = 0$
- **C.** PCA reduces the dimensionality of the dataset by randomly throwing away some subset of features.
- **D.** The first principal component is the direction along which the data has the maximum variance.

**Correct answer:** B, D

---

## ML W7 #118 Q8 — Question 8 / 20 (2 marks) — Single choice

Consider the following matrix:

$$A = \begin{bmatrix}1 & 1 & 2 \\1 & 2 & 1 \\2 & 1 & 1 \end{bmatrix}$$

Which of the following is NOT an eigenvector of this matrix?

![screenshot of Q8](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q08.png)

- **A.** $ \begin{bmatrix}1 \\ 1 \\ 1 \end{bmatrix} $
- **B.** $ \begin{bmatrix}1 \\ -2 \\ 1 \end{bmatrix} $
- **C.** $ \begin{bmatrix}-1 \\ 0 \\ 1 \end{bmatrix} $
- **D.** $ \begin{bmatrix}-1 \\ 1 \\ 0 \end{bmatrix} $

**Correct answer:** D

---

## ML W7 #118 Q9 — Question 9 / 20 (2 marks) — Single choice

Consider a square matrix $A$ such that $A^T = A$. A learner stated that the following three vectors are the eigenvectors of $A$ corresponding to its distinct eigenvalues $\lambda_1, \lambda_2, \lambda_3$ respectively:

$$v_1 = \begin{bmatrix}-1 \\ 1 \\ 1 \end{bmatrix}, v_2 = \begin{bmatrix}1 \\ 1 \\ 1 \end{bmatrix}, v_3 = \begin{bmatrix}1 \\ 1 \\ -1 \end{bmatrix}$$

Is the learner telling the truth?

![screenshot of Q9](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q09.png)

- **A.** Yes
- **B.** No
- **C.** Can’t say without knowing the element of $A$.
- **D.** Yes, only if all the diagonal elements of $A$ are $1$.

**Correct answer:** B

---

## ML W7 #118 Q10 — Question 10 / 20 (1 mark) — Multiple choice (select all that apply)

If $C$ is the covariance matrix of a dataset of $n$ points in $\mathbb{R}^{d}$, which of the following is/are true?

![screenshot of Q10](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q10.png)

- **A.** $C$ is a square matrix of order $d$.
- **B.** $C$ is a square matrix of order $n$.
- **C.** $C$ is positive semi-definite.
- **D.** The diagonal elements of $C$ are non-negative.

**Correct answer:** A, C, D

---

## Shared context

The information below is common to Questions 11 to 14

Consider a dataset of $100$ data-points in $\mathbb{R}^{10}$. It is given that the data-points live in a six-dimensional linear subspace of $\mathbb{R}^{10}$. Let $C$ be the covariance matrix.

## ML W7 #118 Q11 — Question 11 / 20 (1 mark) — Multiple choice (select all that apply)

Which of the following is/are true?

![screenshot of Q11](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q11.png)

- **A.** $C$ is not invertible.
- **B.** $C$ is invertible.
- **C.** Zero is one of the eigenvalues of $C$.
- **D.** None of the the eigenvalues of $C$ are zero.

**Correct answer:** A, C

---

## ML W7 #118 Q12 — Question 12 / 20 (1 mark) — Typed answer (numeric / short text)

Multiplicity of Eigenvalues: If $A$ is a symmetric matrix of order $n$ with eigenvalue $\lambda$, then its multiplicity is defined as the number of times it repeats. This notion holds for any square matrix, but with some modifications, so we will stick to this restricted definition for now.

Examples: As trivial examples, the identity matrix of order $3$ has the eigenvalue $1$ with multiplicity $3$. The diagonal matrix of order $5$ with diagonal entries $1, 3, 5, 4, 4$ has the eigenvalue $4$ with multiplicity $2$.

Back to this question. If $0$ is an eigenvalue of $C$ with multiplicity $k$, then what is the smallest value of $k$? Enter $0$ if you think zero is not an eigenvalue.

![screenshot of Q12](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q12.png)


**Correct answer:** 4

---

## ML W7 #118 Q13 — Question 13 / 20 (1 mark) — Single choice

Run PCA and retain the top six principal components and reconstruct the dataset. Note that the reconstructed data-points also live in $\mathbb{R}^{10}$. What is the reconstruction error?

![screenshot of Q13](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q13.png)

- **A.** It is strictly greater than zero.
- **B.** It is zero.
- **C.** Insufficient information to answer this question.

**Correct answer:** B

---

## ML W7 #118 Q14 — Question 14 / 20 (1 mark) — Multiple choice (select all that apply)

Arrange the principal components in the decreasing order of their eigenvalues. If $w_{8}$ is the eight principal component with eigenvalue $\lambda_8$, what is $w_{8}^{T} C w_{8}$?

![screenshot of Q14](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q14.png)

- **A.** It is equal to $0$.
- **B.** It is some real number strictly greater than zero.
- **C.** It is the variance of the dataset along the direction $w_8$.
- **D.** It is the variance of the dataset along the direction $e_8$, where $e_8$ is the vector $(0, 0, 0, 0, 0, 0, 0, 1, 0, 0)$.
- **E.** It is equal to $\lambda_8$.

**Correct answer:** A, C, E

---

## Shared context

The information below is common to Questions 15 to 20

Let $C$ be the covariance matrix of a dataset in $\mathbb{R}^{d}$ whose eigenvalues are $\lambda_1, \dots, \lambda_d$ with corresponding unit-norm eigenvectors $w_1, \dots, w_d$ respectively. The vectors $\{w_1, \dots, w_d\}$form an orthonormal basis for $\mathbb{R}^{d}$. It is also given that $\lambda_1 \geqslant \lambda_2 \geqslant \cdots \geqslant \lambda_d$. The rank of $C$ is $r$. For this set of problems it is useful to keep in mind that $C$is symmetric.

## ML W7 #118 Q15 — Question 15 / 20 (1 mark) — Single choice

Consider the two equations given below:

$C = \lambda_1 w_1 w_1^T + \cdots + \lambda_d w_d w_d^T$
$C = \lambda_1 w_1^Tw_1 + \cdots \lambda_d w_d^Tw_d$

![screenshot of Q15](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q15.png)

- **A.** Only (1) is correct.
- **B.** Only (2) is correct.
- **C.** Both (1) and (2) are correct.
- **D.** Neither (1) nor (2) is correct.

**Correct answer:** A

---

## ML W7 #118 Q16 — Question 16 / 20 (1 mark) — Single choice

Is the following equation true or false?

$C = \lambda_1 w_1 w_1^T + \cdots + \lambda_r w_r w_r^T$

![screenshot of Q16](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q16.png)

- **A.** True
- **B.** False

**Correct answer:** A

---

## ML W7 #118 Q17 — Question 17 / 20 (1 mark) — Single choice

Let $x$ be a vector in $\mathbb{R}^{d}$. Consider the two statements given below.

$x = (w_1^Tx) w_1 + \cdots + (w_d^Tx) w_d$
There exist scalars $\alpha_1, \dots, \alpha_d$ such that $x = \alpha_1 w_1 + \cdots \alpha_d w_d$.

![screenshot of Q17](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q17.png)

- **A.** Only (1) is true.
- **B.** Only (2) is true.
- **C.** Both (1) and (2) are true.
- **D.** Neither (1) nor (2) is true.

**Correct answer:** C

---

## ML W7 #118 Q18 — Question 18 / 20 (1 mark) — Multiple choice (select all that apply)

Which of the following is/are true?

![screenshot of Q18](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q18.png)

- **A.** $x^TCx = (w_1^Tx)w_1 + \cdots + (w_d^Tx)w_d$
- **B.** $x^TCx = (w_1^Tx)^2 + \dots + (w_d^Tx)^2$
- **C.** $x^TCx = (w_1^Tx)^2 \lambda_1 + \cdots (w_d^Tx)^2 \lambda_d$
- **D.** $x^TCx = (w_1^Tx)^2 \lambda_1 + \cdots (w_r^Tx)^2 \lambda_r$

**Correct answer:** C, D

---

## ML W7 #118 Q19 — Question 19 / 20 (1 mark) — Single choice

What is the maximum value that $x^TCx$ can take if $x$ is a unit-norm vector?

![screenshot of Q19](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q19.png)

- **A.** $\lambda_1$
- **B.** $\lambda_d$

**Correct answer:** A

---

## ML W7 #118 Q20 — Question 20 / 20 (1 mark) — Single choice

What is the minimum value that $x^TCx$ can take if $x$ is a unit-norm vector?

![screenshot of Q20](courses/ML_Foundations_cs2004/week_07/worksheets/118_Graded_Assignment_7/screenshots/q20.png)

- **A.** $\lambda_1$
- **B.** $\lambda_d$

**Correct answer:** B

---

