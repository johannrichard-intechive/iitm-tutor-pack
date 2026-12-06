# Sep 2026 - MLT — Week 02

Images are referenced by path inside the pack; upload the week's images or screenshots alongside this file if a question depends on a figure.

# Lessons

# 2.1 Issues with PCA

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=50

**Video:** https://www.youtube.com/watch?v=sgU4zbO-W4M

Objectives

Objectives not available for this lesson

Video Transcript
Auto-scroll
English

Transcript not available for the selected language.


# 2.2 Time-complexity issue with PCA

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=52

**Video:** https://www.youtube.com/watch?v=pwpDf2_Pytk

Objectives

Objectives not available for this lesson

Video Transcript
Auto-scroll
English

Transcript not available for the selected language.


# 2.3 Feature Transformation

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=54

**Video:** https://www.youtube.com/watch?v=zcxnCyVSh70

Objectives

Objectives not available for this lesson

Video Transcript
Auto-scroll
English

Transcript not available for the selected language.


# 2.4 Kernel Functions

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=56

**Video:** https://www.youtube.com/watch?v=G6rMGLhw3IQ

Objectives

Objectives not available for this lesson

Video Transcript
Auto-scroll
English

Transcript not available for the selected language.


# 2.5 Kernel PCA

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=58

**Video:** https://www.youtube.com/watch?v=K46tdjqxM0w

Objectives

Objectives not available for this lesson

Video Transcript
Auto-scroll
English

Transcript not available for the selected language.


# Tutorial Session - Week 2

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=60

**Video:** https://www.youtube.com/watch?v=Qs8dVQzu43I

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# Worksheets


# AQ2.1: Activity Questions 1 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W2 #033 Q1 — Question 1 / 4 (1 mark) — Single choice

Which principal component captures the most variance in the dataset?

​ OR

Along which principal component do the projected data points have the highest variance?

![screenshot of Q1](courses/MLT_cs2007/week_02/worksheets/033_AQ2.1_Activity_Questions_1_-_Not_Graded/screenshots/q01.png)

- **A.** First component
- **B.** The last component along which data points have non-zero projections.
- **C.** $d^{th}$ component where $d$ is the number of features.
- **D.** Can not be determined.

---

## MLT W2 #033 Q2 — Question 2 / 4 (1 mark) — Single choice

What will be the time complexity of running PCA using covariance matrix on a dataset containing $n$ examples in $d$-dimensional space?

![screenshot of Q2](courses/MLT_cs2007/week_02/worksheets/033_AQ2.1_Activity_Questions_1_-_Not_Graded/screenshots/q02.png)

- **A.** $O(n^2)$
- **B.** $O(d^2)$
- **C.** $O(n^3)$
- **D.** $O(d^3)$

---

## MLT W2 #033 Q3 — Question 3 / 4 (1 mark) — Multiple choice (select all that apply)

Which of the following may be the issues with PCA?

![screenshot of Q3](courses/MLT_cs2007/week_02/worksheets/033_AQ2.1_Activity_Questions_1_-_Not_Graded/screenshots/q03.png)

- **A.** When the number of features becomes large, the time complexity of PCA goes high.
- **B.** When the number of examples becomes large, the time complexity of PCA goes high.
- **C.** Features in the dataset have non-linear relationships.
- **D.** Features in the dataset have linear relationships.

---

## MLT W2 #033 Q4 — Question 4 / 4 (1 mark) — Single choice

PCA algorithm is run on the Yale face dataset discussed in the lecture to get the principal components. Now, these principal components were used to represent a dog image. Which of the following number of principal components should be ideal for a better representation?

![screenshot of Q4](courses/MLT_cs2007/week_02/worksheets/033_AQ2.1_Activity_Questions_1_-_Not_Graded/screenshots/q04.png)

- **A.** 2
- **B.** 10
- **C.** 20
- **D.** 200

---



# AQ2.2: Activity Questions 2 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W2 #035 Q1 — Question 1 / 4 (1 mark) — Single choice

The $k^{th}$ principal component $w_k$ can be written as a linear combination of data points that is $w_k = X\alpha_k$, where $X$ is the data matrix of shape $d\times n$ and $\alpha_k \in \mathbb{R}^n$. Let $K = X^TX$. Which of the following expressions must be satisfied by the $\alpha_k$?

![screenshot of Q1](courses/MLT_cs2007/week_02/worksheets/035_AQ2.2_Activity_Questions_2_-_Not_Graded/screenshots/q01.png)

- **A.** $\alpha_k^T\alpha_k = 1$
- **B.** $\alpha_k^TK\alpha_k = 1$
- **C.** $\alpha_k^T\alpha_k = KK^T$
- **D.** $\alpha_k\alpha_k^T = K^TK$

---

## MLT W2 #035 Q2 — Question 2 / 4 (1 mark) — Single choice

Consider a matrix $X$ of shape $d \times n$ containing $n$ examples belonging to $d$-dimensional space with $d>n$. Which of the following statements is/are correct?

Statement 1: All the eigenvalues of $XX^T$ and $X^TX$ are the same.

Statement 2: In general, the number of eigenvalues of $XX^T$ is always less than the number of eigenvalues of $X^TX$.

![screenshot of Q2](courses/MLT_cs2007/week_02/worksheets/035_AQ2.2_Activity_Questions_2_-_Not_Graded/screenshots/q02.png)

- **A.** Only statement 1 is correct.
- **B.** Only statement 2 is correct.
- **C.** Both statements are correct.
- **D.** Both statements are incorrect.

---

## MLT W2 #035 Q3 — Question 3 / 4 (1 mark) — Single choice

What is the time complexity of computing Eigen decomposition of $K_{n\times n} = X^TX$?

![screenshot of Q3](courses/MLT_cs2007/week_02/worksheets/035_AQ2.2_Activity_Questions_2_-_Not_Graded/screenshots/q03.png)

- **A.** $O(n^2)$
- **B.** $O(d^2)$
- **C.** $O(n^3)$
- **D.** $O(d^3)$

---

## MLT W2 #035 Q4 — Question 4 / 4 (1 mark) — Single choice

Let $X$ be the data matrix of shape $d \times n$ with $d>n$. The eigenvector corresponding to the largest eigenvalue $\lambda$ of $X^TX$ is $\alpha_1$. What will be the first principal component of the dataset?

![screenshot of Q4](courses/MLT_cs2007/week_02/worksheets/035_AQ2.2_Activity_Questions_2_-_Not_Graded/screenshots/q04.png)

- **A.** $\alpha_1$
- **B.** $\dfrac{\alpha_1}{\sqrt{\lambda}}$
- **C.** $X\alpha_1$
- **D.** $\dfrac{X\alpha_1}{\sqrt{\lambda}}$

---



# AQ2.3: Activity Questions 3 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Type:** Activity Questions · **Questions:** 5

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W2 #037 Q1 — Question 1 / 5 (1 mark) — Single choice

Consider 100 data points lying uniformly (distances between neighbors are the same) on a circle with the center at the origin. Along which of the following lines, the data points will have the least reconstruction error?

![screenshot of Q1](courses/MLT_cs2007/week_02/worksheets/037_AQ2.3_Activity_Questions_3_-_Not_Graded/screenshots/q01.png)

- **A.** $x$-axis
- **B.** $y$-axis
- **C.** $y=x$
- **D.** Can not be determined using the given information.

---

## MLT W2 #037 Q2 — Question 2 / 5 (1 mark) — Single choice

Consider the data points $x_i~; i = 1, 2, ...n$ lying on a circle given by $(f_1-a)^2+(f_2-b)^2=r^2$, where $a, ~b$ and $r$ are the integers and $f_1, f_2$ are the two features of the data points. Consider a point $u = [a^2+b^2-r^2, 1, 1, 0, -2a, -2b] \in \mathbb{R}^6$. Which of the following transformations $\phi$ will result in $\phi(x_i)^Tu = 0$ for all $i$?

![screenshot of Q2](courses/MLT_cs2007/week_02/worksheets/037_AQ2.3_Activity_Questions_3_-_Not_Graded/screenshots/q02.png)

- **A.** $[f_1, f_2] \rightarrow [1,~ f_1^2,~ f_2^2,~ f_1,~f_2,~ f_1f_2] $
- **B.** $[f_1, f_2] \rightarrow [f_1^2,~ f_2^2,~ f_1f_2,~ f_1,~f_2,~ 1] $
- **C.** $[f_1, f_2] \rightarrow [1,~ f_1^2,~ f_2^2,~ f_1f_2,~ f_1,~f_2] $
- **D.** $[f_1, f_2] \rightarrow [f_1^2,~ f_2^2,~ f_1f_2,~ f_1,~f_2] $

---

## MLT W2 #037 Q3 — Question 3 / 5 (1 mark) — Single choice

Consider the data points $x_i~; i = 1, 2, ...n$ lying on a curve given by $4(f_1-a)-(f_2-b)^2=0$, where $a$ and $b$ are the integers. Consider a point $u = [-4a-b^2, -1, 4, 2b] \in \mathbb{R}^4$. Which of the following transformations $\phi$ will result in $\phi(x_i)^Tu = 0$ for all $i$?

![screenshot of Q3](courses/MLT_cs2007/week_02/worksheets/037_AQ2.3_Activity_Questions_3_-_Not_Graded/screenshots/q03.png)

- **A.** $[f_1, f_2] \rightarrow [1,~ f_2^2,~ f_1,~f_2] $
- **B.** $[f_1, f_2] \rightarrow [1,,~ f_1^2, f_2^2,~ f_1] $
- **C.** $[f_1, f_2] \rightarrow [f_1^2,~ f_2^2,~ f_1f_2,~ f_1] $
- **D.** $[f_1, f_2] \rightarrow [1,~ f_2^2,~ f^2_1,~f_2] $

---

## MLT W2 #037 Q4 — Question 4 / 5 (1 mark) — Single choice

If we transform the $d$-dimensional feature space to a higher $D$-dimensional space, which of the following issues may arise with the standard PCA on transformed data points?

![screenshot of Q4](courses/MLT_cs2007/week_02/worksheets/037_AQ2.3_Activity_Questions_3_-_Not_Graded/screenshots/q04.png)

- **A.** $D$ may become larger than the number of data points.
- **B.** $D$ may be less than the number of data points.

---

## MLT W2 #037 Q5 — Question 5 / 5 (1 mark) — Code / long answer

Assume that the data points lying in three-dimensional space (3 features) have been transformed into the higher dimensional space so that it captures all the cubic relationships between all the three features. What will be the dimension of transformed space?

![screenshot of Q5](courses/MLT_cs2007/week_02/worksheets/037_AQ2.3_Activity_Questions_3_-_Not_Graded/screenshots/q05.png)


Your answer

Only numeric input is accepted for this question.

---



# AQ2.4: Activity Questions 4 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Type:** Activity Questions · **Questions:** 7

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W2 #039 Q1 — Question 1 / 7 (1 mark) — Single choice

let $\phi$ be the transformation that maps $n$ $d$-dimensional data points to $D$-dimensional data points. What will the covariance matrix shape be in the transformed feature space?

![screenshot of Q1](courses/MLT_cs2007/week_02/worksheets/039_AQ2.4_Activity_Questions_4_-_Not_Graded/screenshots/q01.png)

- **A.** $n \times n$
- **B.** $d \times d$
- **C.** $D \times D$
- **D.** $n \times D$

---

## MLT W2 #039 Q2 — Question 2 / 7 (1 mark) — Single choice

What is the $ij^{th}$ element of the matrix $K$ in the transformed space if the transformation mapping is $\phi$?

![screenshot of Q2](courses/MLT_cs2007/week_02/worksheets/039_AQ2.4_Activity_Questions_4_-_Not_Graded/screenshots/q02.png)

- **A.** $x_i^Tx_j$
- **B.** $\phi(x_i)^T\phi(x_j)$
- **C.** $\phi(x_i)\phi(x_j)^T$
- **D.** $\phi(x_i)\phi(x_j)$

---

## MLT W2 #039 Q3 — Question 3 / 7 (1 mark) — Single choice

A transformation $\phi$ is given by

$ \phi: \mathbb{R}^2 \rightarrow \mathbb{R}^6\\ \phi([a, b]^T) = [a^2,~b^2, ~1, \sqrt{2}ab,~ \sqrt{2}a,~ \sqrt{2}b ]^T$

Which of the following expressions will be the same as $\phi(x_1)^T\phi(x_2)$, where $x_1, x_2 \in \mathbb{R}^2$?

![screenshot of Q3](courses/MLT_cs2007/week_02/worksheets/039_AQ2.4_Activity_Questions_4_-_Not_Graded/screenshots/q03.png)

- **A.** $(x_1^Tx_2)^2+1$
- **B.** $(x_1^Tx_2)+1$
- **C.** $(x_1x_2+1)^2$
- **D.** $(x_1^Tx_2+1)^2$

---

## MLT W2 #039 Q4 — Question 4 / 7 (1 mark) — Single choice

How would you argue that the kernel function should be symmetric?

![screenshot of Q4](courses/MLT_cs2007/week_02/worksheets/039_AQ2.4_Activity_Questions_4_-_Not_Graded/screenshots/q04.png)

- **A.** A kernel function is a dot product of two vectors and the dot product is commutative.
- **B.** A kernel function is a dot product of two vectors and the dot product is Associative.
- **C.** Non-zero eigenvalues of the matrices $\phi(X)^T\phi(X)$ and $\phi(X)\phi(X)^T$ are always the same.
- **D.** A function must always be symmetric.

---

## MLT W2 #039 Q5 — Question 5 / 7 (1 mark) — Single choice

A function $k:\mathbb{R}^d\times \mathbb{R}^d\rightarrow \mathbb{R} $ is called a valid kernel function if

![screenshot of Q5](courses/MLT_cs2007/week_02/worksheets/039_AQ2.4_Activity_Questions_4_-_Not_Graded/screenshots/q05.png)

- **A.** $\exists$ a function $\phi: \mathbb{R} \rightarrow \mathbb{R}$ such that $k(x_1, x_2) = \phi(x_1^Tx_2)$ for all $x_1, x_2 \in \mathbb{R}^d$
- **B.** $\exists$ a function $\phi: \mathbb{R}^d \rightarrow \mathbb{R}$ such that $k(x_1, x_2) = \phi(x_1x_2^T)$ for all $x_1, x_2 \in \mathbb{R}^d$
- **C.** $\exists$ a function $\phi: \mathbb{R}^d \rightarrow \mathbb{R}^D$ such that $k(x_1, x_2) = \phi(x_1)^T\phi(x_2)$ for all $x_1, x_2 \in \mathbb{R}^d$
- **D.** $\exists$ a function $\phi: \mathbb{R}^d \rightarrow \mathbb{R}$ such that $k(x_1, x_2) = \phi(x_1)+\phi(x_2)$ for all $x_1, x_2 \in \mathbb{R}^d$

---

## MLT W2 #039 Q6 — Question 6 / 7 (1 mark) — Multiple choice (select all that apply)

What are the necessary and sufficient conditions for a function $k:\mathbb{R}^d\times \mathbb{R}^d\rightarrow \mathbb{R}$ to be a valid kernel?

![screenshot of Q6](courses/MLT_cs2007/week_02/worksheets/039_AQ2.4_Activity_Questions_4_-_Not_Graded/screenshots/q06.png)

- **A.** $k$ is symmetric that is $k(x_i, x_j) = k(x_j, x_i)$.
- **B.** $k$ is a constant function that is $k(x_i, x_j) = c$ for some constant $c$.
- **C.** The matrix $K \in \mathbb{R}^n\times \mathbb{R}^n$, where $k_{ij} = k(x_i, x_j)$, is positive definite.
- **D.** The matrix $K \in \mathbb{R}^n\times \mathbb{R}^n$, where $k_{ij} = k(x_i, x_j)$, is positive semi-definite.

---

## MLT W2 #039 Q7 — Question 7 / 7 (1 mark) — Single choice

The dimension of the transformed feature vectors $\phi$ whose dot product the kernel function computes, can be infinite.

![screenshot of Q7](courses/MLT_cs2007/week_02/worksheets/039_AQ2.4_Activity_Questions_4_-_Not_Graded/screenshots/q07.png)

- **A.** True
- **B.** False

---



# AQ2.5: Activity Questions 5 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Type:** Activity Questions · **Questions:** 5

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W2 #041 Q1 — Question 1 / 5 (1 mark) — Single choice

Consider that 1000 data points belonging to $d$-dimensional space have a non-linear relationship. We apply kernel PCA to reduce the dimension of the data points and take the first $k$ principal components. Can the value of $k$ be larger than $d$?

![screenshot of Q1](courses/MLT_cs2007/week_02/worksheets/041_AQ2.5_Activity_Questions_5_-_Not_Graded/screenshots/q01.png)

- **A.** Yes
- **B.** No

---

## MLT W2 #041 Q2 — Question 2 / 5 (1 mark) — Single choice

Why finding principal components (eigenvectors) in kernel PCA is not appreciated?

![screenshot of Q2](courses/MLT_cs2007/week_02/worksheets/041_AQ2.5_Activity_Questions_5_-_Not_Graded/screenshots/q02.png)

- **A.** It requires finding the transformation map $\phi$ and therefore, defeats the purpose of not finding $\phi$.
- **B.** It cannot be calculated as $\phi$ can never be found.
- **C.** Principal components in kernel PCA do not capture the variance of the data.

---

## MLT W2 #041 Q3 — Question 3 / 5 (1 mark) — Single choice

Assume that we have a centered dataset. We apply a transformation $\phi$ on the same dataset. Is the dataset necessarily centered after applying $\phi$?

![screenshot of Q3](courses/MLT_cs2007/week_02/worksheets/041_AQ2.5_Activity_Questions_5_-_Not_Graded/screenshots/q03.png)

- **A.** Yes
- **B.** No

---

## MLT W2 #041 Q4 — Question 4 / 5 (1 mark) — Multiple choice (select all that apply)

What is the $ij^{th}$ element of the matrix $K$ in which the features are transformed to the higher dimensional space using a valid kernel $k$?

![screenshot of Q4](courses/MLT_cs2007/week_02/worksheets/041_AQ2.5_Activity_Questions_5_-_Not_Graded/screenshots/q04.png)

- **A.** $k(x_i^Tx_j)$
- **B.** $k(x_i, x_j)$
- **C.** $k(x_j, x_i)$
- **D.** $k(x_j^Tx_i)$

---

## MLT W2 #041 Q5 — Question 5 / 5 (1 mark) — Single choice

Consider that kernel PCA was applied to two-dimensional data points. If $w_k$ is the $k^{th}$ principal component, what will be the projection of the point $x_i$ on $w_k$, where $x_i \in \mathbb{R}^2$? Let $\phi$ be the mapping that transforms the data points into the higher dimension.

![screenshot of Q5](courses/MLT_cs2007/week_02/worksheets/041_AQ2.5_Activity_Questions_5_-_Not_Graded/screenshots/q05.png)

- **A.** $x_i^Tw_k$
- **B.** $w_k^Tx_i$
- **C.** $\phi(x_i)^Tw_k$
- **D.** $\phi(x_i)w_k^T$

---



# Practice assignment 2 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Type:** Practice · **Questions:** 10

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W2 #043 Q1 — Question 1 / 10 (1 mark) — Single choice

Assume that $w_k;~ k = 1, 2, ... d$ are $d$ principal components corresponding to nonzero eigenvalues of the $d$-dimensional centered data points $x_i;~ i = 1, 2,..., n$.

Statement 1: each $x_i$ can be written as a linear combination of $w_ks$.

Statement 2: each $w_k$ can be written as a linear combination of $x_is$.

![screenshot of Q1](courses/MLT_cs2007/week_02/worksheets/043_Practice_assignment_2_-_Not_Graded/screenshots/q01.png)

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

![screenshot of Q2](courses/MLT_cs2007/week_02/worksheets/043_Practice_assignment_2_-_Not_Graded/screenshots/q02.png)

- **A.** $(x_1x_2+1)^3$
- **B.** $(x_2x_1+1)^3$
- **C.** $(x_1x_2+1)^4$
- **D.** $\phi(x_2)^T\phi(x_1)$

---

## MLT W2 #043 Q3 — Question 3 / 10 (1 mark) — Single choice

Let $C$ be the covariance matrix of $n$ data points in $d$-dimensional space. Assume that the data points are mean-centered. If $2, 5,$ and $7$ are the only non-zero eigenvalues of $C$, what will be the non-zero eigenvalues of $X^TX$, where $X$ is the matrix of shape $(d, n)$ containing the data points?

![screenshot of Q3](courses/MLT_cs2007/week_02/worksheets/043_Practice_assignment_2_-_Not_Graded/screenshots/q03.png)

- **A.** $2, 5, 7$
- **B.** $2d, 5d, 7d$
- **C.** $2n, 5n, 7n$
- **D.** Can not be determined

---

## MLT W2 #043 Q4 — Question 4 / 10 (1 mark) — Single choice

Common Data for Questions 4 & 5

Consider an image dataset matrix $X$ of shape $(d, n)$ with $d>n$. The $kth$ principal component of the dataset can be written as $w_k = \alpha_1x_1 + \alpha_2x_2+...+ \alpha_nx_n$, where, the vector $x_i$ is the $ith$ data point. The $k^{th}$ largest eigenvalue and the corresponding eigenvector of $X^TX$ are $4$ and $[\frac{1}{\sqrt{51}}, \frac{3}{\sqrt{51}}, \frac{4}{\sqrt{51}}, \frac{5}{\sqrt{51}}]^T$, respectively.

What will be the value of $\alpha_1$?

![screenshot of Q4](courses/MLT_cs2007/week_02/worksheets/043_Practice_assignment_2_-_Not_Graded/screenshots/q04.png)

- **A.** 4
- **B.** $\dfrac{1}{\sqrt{51}}$
- **C.** $\dfrac{1}{2\sqrt{51}}$
- **D.** $[\frac{1}{\sqrt{51}}, \frac{3}{\sqrt{51}}, \frac{4}{\sqrt{51}}, \frac{5}{\sqrt{51}}]^T$
- **E.** $[\frac{1}{2\sqrt{51}}, \frac{3}{2\sqrt{51}}, \frac{4}{2\sqrt{51}}, \frac{5}{2\sqrt{51}}]^T$

---

## MLT W2 #043 Q5 — Question 5 / 10 (1 mark) — Code / long answer

What will be the $k^{th}$ largest eigenvalue of the covariance matrix $\dfrac{1}{4}XX^T $?

Note that $n=4$ as the length of the eigenvector of $X^TX$ is 4.

![screenshot of Q5](courses/MLT_cs2007/week_02/worksheets/043_Practice_assignment_2_-_Not_Graded/screenshots/q05.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W2 #043 Q6 — Question 6 / 10 (1 mark) — Single choice

A function $k$ is defined as

$k: \mathbb{R}^2 \times \mathbb{R}^2 \rightarrow \mathbb{R}\\ k ([x_1, x_2]^T, [y_1, y_2]^T) =x_1^2y_1^2+ x_2^2y_2^2$

Is $k$ a valid kernel?

Hint: Try to find out the appropriate $\phi$.

![screenshot of Q6](courses/MLT_cs2007/week_02/worksheets/043_Practice_assignment_2_-_Not_Graded/screenshots/q06.png)

- **A.** Yes
- **B.** No

---

## MLT W2 #043 Q7 — Question 7 / 10 (1 mark) — Single choice

A dataset of 1000 second-hand cars has four features: kilometers driven ($x_1$), mileage $(x_2)$, the present price of the car $(x_3)$, and the selling price $(x_4)$. The selling price seems to have the following relationship (approximate) with the other three features.

$x_4 = x_1^2x_3+2x_2$

If we want to project the dataset into a lower dimensional space, which of the following task would be most appropriate?

![screenshot of Q7](courses/MLT_cs2007/week_02/worksheets/043_Practice_assignment_2_-_Not_Graded/screenshots/q07.png)

- **A.** Standard PCA
- **B.** Kernel PCA with a polynomial kernel of degree 2
- **C.** Kernel PCA with a polynomial kernel of degree 3
- **D.** Kernel PCA with a polynomial kernel of degree 4

---

## MLT W2 #043 Q8 — Question 8 / 10 (1 mark) — Single choice

Abhishek runs a kernel PCA on a dataset containing $n$ examples with $d$ features. Which of the following strategy he should follow to center the data points?

strategy 1: First center the dataset using the mean and then apply the kernel.

Strategy 2: First apply the kernel and then center the matrix.

![screenshot of Q8](courses/MLT_cs2007/week_02/worksheets/043_Practice_assignment_2_-_Not_Graded/screenshots/q08.png)

- **A.** Strategy 1
- **B.** Strategy 2
- **C.** Both strategies are the same

---

## MLT W2 #043 Q9 — Question 9 / 10 (1 mark) — Code / long answer

A dataset containing 1000 points in 3-dimensional space is run through the kernel PCA with the polynomial kernel of degree $p$. If the transformed dataset lives in a ten-dimensional space, what will be the value of $p$?

![screenshot of Q9](courses/MLT_cs2007/week_02/worksheets/043_Practice_assignment_2_-_Not_Graded/screenshots/q09.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W2 #043 Q10 — Question 10 / 10 (1 mark) — Single choice

A dataset containing 1000 examples in 10-dimensional space is projected into other dimension space using kernel PCA with the following kernel.

$k(x_1, x_2) = \exp\left(\dfrac{-||x_1-x_2||^2}{4}\right)$

What will be the dimension of the projected dataset?

![screenshot of Q10](courses/MLT_cs2007/week_02/worksheets/043_Practice_assignment_2_-_Not_Graded/screenshots/q10.png)

- **A.** 10
- **B.** 40
- **C.** $\infty$
- **D.** Can not be determined

---



# Week 2 - Graded Assignment 2

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Type:** Graded · **Questions:** 10

**Answer key:** included (from the portal's Review page)

## MLT W2 #044 Q1 — Question 1 / 10 (1 mark) — Single choice

Common Data for Questions 1 & 2

A function $k$ is defined as follows.

$ k: \mathbb{R}^d \times \mathbb{R}^d \rightarrow \mathbb{R}\\ k(x_1, x_2) = x_1^Tx_2$

Is $k$ a valid kernel?

![screenshot of Q1](courses/MLT_cs2007/week_02/worksheets/044_Week_2_-_Graded_Assignment_2/screenshots/q01.png)

- **A.** Yes
- **B.** No

**Correct answer:** A

---

## MLT W2 #044 Q2 — Question 2 / 10 (1 mark) — Single choice

If $k$ is the valid kernel, we apply it to the three-dimensional dataset to run the kernel PCA. Select the correct options.

![screenshot of Q2](courses/MLT_cs2007/week_02/worksheets/044_Week_2_-_Graded_Assignment_2/screenshots/q02.png)

- **A.** We cannot run the PCA as $k$ is not a valid kernel.
- **B.** It will be the same as PCA with no kernel.
- **C.** It will be the same as the polynomial transformation of degree 2 and then run the PCA.
- **D.** It will be the same as the polynomial transformation of degree 3 and then run the PCA.

**Correct answer:** B

---

## MLT W2 #044 Q3 — Question 3 / 10 (1 mark) — Multiple choice (select all that apply)

Consider ten data points lying on a curve of degree two in a two-dimensional space. We run a kernel PCA with a polynomial kernel of degree two on the same data points. Choose the correct options.

![screenshot of Q3](courses/MLT_cs2007/week_02/worksheets/044_Week_2_-_Graded_Assignment_2/screenshots/q03.png)

- **A.** The transformed data points will lie on a 5-dimensional subspace of $\mathbb{R}^6$.
- **B.** The transformed data points will lie on a 6-dimensional subspace of $\mathbb{R}^{10}$
- **C.** There will be some $w\in \mathbb{R}^6$ that all of the data points are orthogonal to.
- **D.** There will be some $w\in \mathbb{R}^{10}$ that all of the data points are orthogonal to.

**Correct answer:** A, C

---

## MLT W2 #044 Q4 — Question 4 / 10 (1 mark) — Multiple choice (select all that apply)

Which of the following matrices can not be appropriate matrix $K =X^TX$ for some data matrix $X$?

![screenshot of Q4](courses/MLT_cs2007/week_02/worksheets/044_Week_2_-_Graded_Assignment_2/screenshots/q04.png)

- **A.** $\begin{bmatrix} 1 & 8\\ 8 & -1 \end{bmatrix}$
- **B.** $\begin{bmatrix} 1 & 8\\ 8 & 1 \end{bmatrix}$
- **C.** $\begin{bmatrix} 1 & 8\\ -8 & 1 \end{bmatrix}$
- **D.** $\begin{bmatrix} 1 & 0\\ 0 & 1 \end{bmatrix}$

**Correct answer:** A, B, C

---

## MLT W2 #044 Q5 — Question 5 / 10 (1 mark) — Single choice

A function $k$ is defined as

$k: \mathbb{R}^2 \times \mathbb{R}^2 \rightarrow \mathbb{R}\\ k(x_1, x_2) = (x_1^Tx_2)^2$

Is $k$ a valid kernel?

![screenshot of Q5](courses/MLT_cs2007/week_02/worksheets/044_Week_2_-_Graded_Assignment_2/screenshots/q05.png)

- **A.** Yes
- **B.** No

**Correct answer:** A

---

## MLT W2 #044 Q6 — Question 6 / 10 (1 mark) — Single choice

Kernel PCA was run on the four data points $[1, 2]^T, [2, 3]^T, [2, -3]^T,$ and $[4, 4]^T$ with the polynomial kernel of degree 2. What will be the shape of the matrix $K$? Notations are used as per lectures.

![screenshot of Q6](courses/MLT_cs2007/week_02/worksheets/044_Week_2_-_Graded_Assignment_2/screenshots/q06.png)

- **A.** $2 \times 2$
- **B.** $4 \times 4$
- **C.** $6 \times 6$
- **D.** None of the above

**Correct answer:** B

---

## MLT W2 #044 Q7 — Question 7 / 10 (1 mark) — Single choice

Find the element at the index $(2, 3)$ of the matrix $K$ defined in Question 6. Take the points in the same order.

![screenshot of Q7](courses/MLT_cs2007/week_02/worksheets/044_Week_2_-_Graded_Assignment_2/screenshots/q07.png)

- **A.** $-4$
- **B.** $16$
- **C.** $13$
- **D.** $196$

**Correct answer:** B

---

## MLT W2 #044 Q8 — Question 8 / 10 (1 mark) — Typed answer (numeric / short text)

A dataset containing 200 examples in four-dimensional space has been transformed into higher dimensional space using the polynomial kernel of degree two. What will be the dimension of transformed feature space?

![screenshot of Q8](courses/MLT_cs2007/week_02/worksheets/044_Week_2_-_Graded_Assignment_2/screenshots/q08.png)


**Correct answer:** 15

---

## MLT W2 #044 Q9 — Question 9 / 10 (1 mark) — Single choice

Let $x_1, x_2, ..., x_n$ be $d$-dimensional data points $(d >n)$ and $X$ be the matrix of shape $d\times n$ containing the data points. The $k^{th}$ largest eigenvalue and corresponding unit eigenvector of $X^TX$ is $\lambda$ and $\alpha_k$, respectively. What will be the projection of $x_i$ on the $k^{th}$ principal component?

![screenshot of Q9](courses/MLT_cs2007/week_02/worksheets/044_Week_2_-_Graded_Assignment_2/screenshots/q09.png)

- **A.** $x_i^T\alpha_k$
- **B.** $\dfrac{x_i^T\alpha_k}{\lambda}$
- **C.** $\dfrac{x_i^TX\alpha_k}{\sqrt{\lambda}}$
- **D.** $\dfrac{x_i^TX\alpha_k}{\sqrt{n\lambda}}$

**Correct answer:** C

---

## MLT W2 #044 Q10 — Question 10 / 10 (1 mark) — Single choice

Let $k_1$ and $k_2$ be two valid kernels. Is $3k_1+5k_2$ a valid kernel?

![screenshot of Q10](courses/MLT_cs2007/week_02/worksheets/044_Week_2_-_Graded_Assignment_2/screenshots/q10.png)

- **A.** Yes
- **B.** No

**Correct answer:** A

---



# Week 2 - Programming Assignment 2

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Type:** Programming · **Questions:** 7

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 7
This assignment will be considered for the Bonus marks. Please check the grading document for more details.

Instructions:

(0) This assignment will not be considered for grading.

(1) Google colab for this assignment: link

(2) Click on "Copy to Drive", the button that appears just below the taskbar, to make a copy of this notebook in your drive. If you continue working with this notebook, changes will not be saved.

(3) For questions that involve plotting, just enter 0 as the answer in the portal.

(4) For numerical questions, there are two parts. The first part expects you to compute some quantity, say a parameter of a machine learning model. The second part will require you to convert this quantity (if it is not a scalar) into a scalar so that it can be entered as the answer on the portal to the corresponding NAT question.

## MLT W2 #045 Q1 — Question 1 / 7 (1 mark) — Typed answer (numeric / short text)

Plot the dataset using matplotlib.

![screenshot of Q1](courses/MLT_cs2007/week_02/worksheets/045_Week_2_-_Programming_Assignment_2/screenshots/q01.png)


**Correct answer:** 0

---

## MLT W2 #045 Q2 — Question 2 / 7 (1 mark) — Typed answer (numeric / short text)

How many samples are there in the dataset?

![screenshot of Q2](courses/MLT_cs2007/week_02/worksheets/045_Week_2_-_Programming_Assignment_2/screenshots/q02.png)


**Correct answer:** 1000

---

## MLT W2 #045 Q3 — Question 3 / 7 (1 mark) — Typed answer (numeric / short text)

How many features are there in the dataset?

![screenshot of Q3](courses/MLT_cs2007/week_02/worksheets/045_Week_2_-_Programming_Assignment_2/screenshots/q03.png)


**Correct answer:** 2

---

## MLT W2 #045 Q4 — Question 4 / 7 (1 mark) — Typed answer (numeric / short text)

Find the kernalmatrix $K$ using the polynomial kernel with degree 2 .

Conversion

Enter the following quantity as your answer correct to two decimal places:

$\cfrac{1}{n} \sqrt{\sum \limits_{i = 1}^{n} \sum \limits_{j = 1}^{n} (K_{ij}^{\prime})^2}$

![screenshot of Q4](courses/MLT_cs2007/week_02/worksheets/045_Week_2_-_Programming_Assignment_2/screenshots/q04.png)


**Correct answer:** range: 2.0 – 2.15

---

## MLT W2 #045 Q5 — Question 5 / 7 (1 mark) — Typed answer (numeric / short text)

Find the kernalmatrix $K$Gaussian kernel with parameter $\sigma = 2$

Conversion

Enter the following quantity as your answer correct to two decimal places:

$\cfrac{1}{n} \sqrt{\sum \limits_{i = 1}^{n} \sum \limits_{j = 1}^{n} (K_{ij})^2}$

![screenshot of Q5](courses/MLT_cs2007/week_02/worksheets/045_Week_2_-_Programming_Assignment_2/screenshots/q05.png)


**Correct answer:** range: 0.7 – 0.9

---

## MLT W2 #045 Q6 — Question 6 / 7 (1 mark) — Typed answer (numeric / short text)

Find the kernalmatrix $K$ obtained in problem 4. Call this centered matrix $KC$ .

Conversion

Enter the following quantity as your answer correct to two decimal places:

$\cfrac{1}{n} \sqrt{\sum \limits_{i = 1}^{n} \sum \limits_{j = 1}^{n} KC_{ij}^2}$

![screenshot of Q6](courses/MLT_cs2007/week_02/worksheets/045_Week_2_-_Programming_Assignment_2/screenshots/q06.png)


**Correct answer:** range: 1.4 – 1.5

---

## MLT W2 #045 Q7 — Question 7 / 7 (1 mark) — Typed answer (numeric / short text)

Find the kernalmatrix $K$ obtained in problem 4. Call this centered matrix $KC$ .

Conversion

Enter the following quantity as your answer correct to two decimal places:

$\dfrac{1}{n}\sum_{i = 1}^{n} |\alpha_i| + \dfrac{1}{n}\sum_{i = 1}^{n} |\beta_i|$

![screenshot of Q7](courses/MLT_cs2007/week_02/worksheets/045_Week_2_-_Programming_Assignment_2/screenshots/q07.png)


**Correct answer:** range: 1.6 – 1.9

---

