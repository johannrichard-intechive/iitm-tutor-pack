---
title: "Quiz 1 | Mock"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Mock Exams"
type: "Mock_Exams"
mode: "Practice"
deadline: "Nov 15, 2026 11:59 PM IST"
questions: 21
question_types: {"Single choice": 8, "Multiple choice (select all that apply)": 2, "Typed answer (numeric / short text)": 11}
answer_key: true
qid: "MLT W0 #186"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=277"
---

# Quiz 1 | Mock

**Course:** Sep 2026 - MLT · **Week:** Mock Exams · **Type:** Mock Exams · **Questions:** 21

**Answer key:** included (from the portal's Review page)

## MLT W0 #186 Q1 — Question 1 / 21 (6 marks) — Single choice

Consider the following kernel:

$\begin{aligned} k: R^2 \times R^2 \rightarrow R\\ k(x, y) = (x^Ty)^2 \end{aligned}$

Which of the following transformation mapping $\phi$ may correspond to the kernel $k$?

![screenshot of Q1](screenshots/q01.png)

- **A.** $\phi([x_1, x_2]^T) = [x_1, x_1x_2, x_2]^T $
- **B.** $\phi([x_1, x_2]^T) = [x_1^2, x_1+x_2, x_2^2]^T $
- **C.** $\phi([x_1, x_2]^T) = [x_1, \sqrt{2}x_1^2x_2^2, x_2]^T $
- **D.** $\phi([x_1, x_2]^T) = [x_1^2, \sqrt{2}x_1x_2, x_2^2]^T $

**Correct answer:** D

---

## MLT W0 #186 Q2 — Question 2 / 21 (6 marks) — Single choice

A function $k$ is defined as

$k: \mathbb{R} \times \mathbb{R} \rightarrow \mathbb{R}\\ k(x_1, x_2) = x_1x_2 +x_1^2x_2^2+x_1^3x_2+1$

Is $k$ a valid kernel?

![screenshot of Q2](screenshots/q02.png)

- **A.** Yes
- **B.** No

**Correct answer:** B

---

## MLT W0 #186 Q3 — Question 3 / 21 (6 marks) — Single choice

Let $X$ be a data matrix of shape $(d, n)$ for a centered dataset. The first principal component of the dataset is $\left[\dfrac{1}{2}, \dfrac{\sqrt{3}}{2}\right]^T$. What will the scalar proxy of the point $[1, 2]^T$ be on the first principal component?

![screenshot of Q3](screenshots/q03.png)

- **A.** $ 1+2\sqrt{3}$
- **B.** $ \dfrac{1+2\sqrt{3}}{2}$
- **C.** $ \dfrac{1+2\sqrt{3}}{4}$
- **D.** $ \dfrac{1+2\sqrt{3}}{\sqrt{5}}$

**Correct answer:** B

---

## MLT W0 #186 Q4 — Question 4 / 21 (5 marks) — Single choice

Consider the following data set:

$\left\{ x_1 = \begin{bmatrix} 0 \\ 2 \end{bmatrix}, x_2 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}, x_3 = \begin{bmatrix} 0 \\ 0 \end{bmatrix}, x_4 = \begin{bmatrix} 0 \\ -2 \end{bmatrix}, x_5 = \begin{bmatrix} -2 \\ 0 \end{bmatrix}, x_6 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}, x_7 = \begin{bmatrix} 0 \\ -1 \end{bmatrix} \right\}$

For $k = 3$, assume that the following cluster assignment is given to us which shows the clusters assigned to all data points but $x_3$ :

$z = \{1, 2, \textbf{?}, 3, 2, 1, 3\}$

What should be the cluster assigned to the data point $x_3$?

![screenshot of Q4](screenshots/q04.png)

- **A.** 1
- **B.** 2
- **C.** 3

**Correct answer:** B

---

## MLT W0 #186 Q5 — Question 5 / 21 (6 marks) — Single choice

Consider the scenario where you observe that 8 of your friends {$f_1 , . . . , f_8$} have scored the following marks in a quiz: {6, 3, −5, −4, 2, −3, 5, −2} respectively.

Which of the cluster initializations given below will result in clusters where your friends with positive marks are in one cluster and the rest are in another after executing one step of the Lloyd’s algorithm?

$I_1: z_1= z_2 = z_3 = z_4 = z_5 = z_6 = z_7 = 2~\text{and}~ z_8 = 1$ $I_2: z_1 = 1, z_2= z_3 = z_4 = z_5 = z_6 = z_7 = z_8 = 2$

![screenshot of Q5](screenshots/q05.png)

- **A.** $I_1$: No, $I_2$: No
- **B.** $I_1$: Yes, $I_2$: Yes
- **C.** $I_1$: Yes, $I_2$: No
- **D.** $I_1$: No, $I_2$: Yes
- **E.** Insufficient Information

**Correct answer:** C

---

## MLT W0 #186 Q6 — Question 6 / 21 (5 marks) — Single choice

Consider the data points shown in the following image:

![image](images/6569289349857280.png)

Consider that in the initialization step of K-means with $k = 2$, the data points $x_1$ and $x_6$ got selected as initial cluster centers. That is, $\mu_1^0 = (0, 0)$ and $\mu_2^0 = (3,0)$. As per these cluster centers, the data points were then assigned to either cluster 1 or cluster 2. After this assignment, what will be the value of the objective function ($Obj$)? Further, as per the assignment of data points, the cluster centers will be re-computed for the next iteration. What will be the value of $\mu_1^1$ and $\mu_2^1$?

![screenshot of Q6](screenshots/q06.png)

- **A.** $Obj = 17$, $\mu_1^1 = (1, 0)$, $\mu_2^1 = (3.33, 0)$
- **B.** $Obj = 17$, $\mu_1^1 = (1,0)$, $\mu_2^1 = (3, 0)$
- **C.** $Obj = 7$, $\mu_1^1 = (0, 0)$, $\mu_2^1 = (3.33, 0)$
- **D.** $Obj = 7$, $\mu_1^1 = (0, 0)$, $\mu_2^1 = (3.25, 0)$

**Correct answer:** D

---

## MLT W0 #186 Q7 — Question 7 / 21 (4 marks) — Multiple choice (select all that apply)

In the context of EM algorithm, select all true statements from the options given below. There are $n$ data-points and $K$ mixtures. The index $i$ corresponds to the $i^{th}$ data-point, the index $k$ corresponds to the $k^{th}$ mixture. $f$ is the density of a Gaussian. All other symbols have their usual meaning.

![screenshot of Q7](screenshots/q07.png)

- **A.** $\pi_k = P(z_i = k)$
- **B.** $\sum \limits_{i = 1}^{n} \lambda^{i}_k = 1$
- **C.** $\lambda_k^{i} = P(z_i = k\ |\ x_i)$
- **D.** $\lambda_k^{i} = f(x_i |\ z_i = k)$

**Correct answer:** A, C

---

## MLT W0 #186 Q8 — Question 8 / 21 (5 marks) — Typed answer (numeric / short text)

Consider a centered dataset of $100$ points in $\large \mathbb{R}^{5}$. Standard PCA is performed on this dataset. Consider the following ratio:

$\theta = \cfrac{\text{variance along the first principal component}}{\text{sum of variances along all five principal components}}$

What is the minimum value of $\theta$?

![screenshot of Q8](screenshots/q08.png)


**Correct answer:** range: 0.19 – 0.21

---

## MLT W0 #186 Q9 — Question 9 / 21 (5 marks) — Typed answer (numeric / short text)

Consider a centered dataset of $1000$ points in $\mathbb{R}^{10}$. Standard PCA is performed on this dataset. What is the maximum number of principal components that can be retained so that the compression ratio does not fall below $1.4$ ? The compression ratio is defined as:

$\cfrac{\text{size of original dataset}}{\text{size of reconstructed dataset}}$

Assume that each real number occupies one unit of storage space. Note that we are interested in the reconstructions and not just in the scalar projections. So, the reconstructed dataset will also be in $\mathbb{R}^{10}$.

![screenshot of Q9](screenshots/q09.png)


**Correct answer:** 7

---

## MLT W0 #186 Q10 — Question 10 / 21 (7 marks) — Typed answer (numeric / short text)

Consider the dataset as shown in the figure. We want to project the dataset into another feature space so that it lives in a linear subspace of a higher-dimension space. We apply the kernel PCA with a polynomial kernel of the appropriate degree to achieve the same. What will be the dimension of transformed feature space?

![image](images/5652685103562752.png)

![screenshot of Q10](screenshots/q10.png)


**Correct answer:** 6

---

## MLT W0 #186 Q11 — Question 11 / 21 (5 marks) — Typed answer (numeric / short text)

Consider a dataset with $60$ points in which all points are either $0$ or $1$. We use a Bernoulli distribution with parameter $p$ to model this problem. The prior and posterior distributions for the parameter $p$ are $\text{Beta}(10, 5)$ and $\text{Beta}(30, 45)$ respectively. How many data-points have the value $0$ in this dataset? Note that $p = P(x = 1)$ as usual.

![screenshot of Q11](screenshots/q11.png)


**Correct answer:** 40

---

## MLT W0 #186 Q12 — Question 12 / 21 (5 marks) — Typed answer (numeric / short text)

A GMM is fit for a dataset with $5$ points. At some time-step in the EM algorithm, the following are the values of $\lambda_k^{i}$ for all points in the dataset for the $k^{th}$ mixture after the E-step:

$\lambda_k^{1} = 0.9\\ \lambda_k^{2} = 0.8\\ \lambda_k^{3} = 0.7\\ \lambda_k^{4} = 0.6\\ \lambda_k^{5} = 0.5$

What is the estimate of $\pi_k$ after the M-step?

![screenshot of Q12](screenshots/q12.png)


**Correct answer:** range: 0.69 – 0.71

---

## Shared context

The information below is common to Questions 13 to 16

Consider a dataset that has $4$ points in $\mathbb{R}^{2}$ that lie on a line passing through the origin:

$D = \left \{\begin{bmatrix} -2\\ -6 \end{bmatrix}, \begin{bmatrix} -1\\ -3 \end{bmatrix}, \begin{bmatrix} 1\\ 3 \end{bmatrix}, \begin{bmatrix} 2\\ 6 \end{bmatrix} \right \}$

## MLT W0 #186 Q13 — Question 13 / 21 (3 marks) — Single choice

Is this dataset centered?

![screenshot of Q13](screenshots/q13.png)

- **A.** Yes
- **B.** No

**Correct answer:** A

---

## MLT W0 #186 Q14 — Question 14 / 21 (4 marks) — Multiple choice (select all that apply)

Choose all representatives $\mathbf{w}$ for this dataset such that $||\mathbf{w}|| = 1$.

![screenshot of Q14](screenshots/q14.png)

- **A.** $\cfrac{1}{\sqrt{10}} \cdot \begin{bmatrix} 1\\ 3 \end{bmatrix}$
- **B.** $\cfrac{1}{\sqrt{10}} \cdot \begin{bmatrix} -1\\ -3 \end{bmatrix}$
- **C.** $\begin{bmatrix} -1\\ -3 \end{bmatrix}$
- **D.** $\begin{bmatrix} 2\\ 6 \end{bmatrix}$

**Correct answer:** A, B

---

## MLT W0 #186 Q15 — Question 15 / 21 (5 marks) — Typed answer (numeric / short text)

If standard PCA is performed on this dataset, what is the variance along the first principal component?

![screenshot of Q15](screenshots/q15.png)


**Correct answer:** 25

---

## MLT W0 #186 Q16 — Question 16 / 21 (4 marks) — Typed answer (numeric / short text)

If standard PCA is performed on this dataset, what is the variance along the second principal component?

![screenshot of Q16](screenshots/q16.png)


**Correct answer:** 0

---

## Shared context

The information below is common to Questions 17 to 18

Assume that you have a dataset of four points ${x_1, x_2, x_3, x_4}$, all of which lie in $[0, 1]$. You hypothesise that the data points are iid random variables with the following density:

$f(x; \theta) = \begin{cases} \theta x^{\theta - 1},& 0 \leq x \leq 1\\ 0,& \text{otherwise} \end{cases}$

## MLT W0 #186 Q17 — Question 17 / 21 (5 marks) — Single choice

What is the log-likelihood of this dataset under this distribution?

![screenshot of Q17](screenshots/q17.png)

- **A.** $\prod \limits_{i = 1}^{4} \theta x_i^{\theta - 1}$
- **B.** $\sum \limits_{i = 1}^{4} \theta x_i^{\theta - 1}$
- **C.** $\sum \limits_{i = 1}^{4} \left[ \log \theta + (\theta - 1)\log x_i \right]$
- **D.** $\prod \limits_{i = 1}^{4} \left[ \log \theta + (\theta - 1)\log x_i \right]$

**Correct answer:** C

---

## MLT W0 #186 Q18 — Question 18 / 21 (5 marks) — Typed answer (numeric / short text)

You are given the actual values of these observations:

$x_1 = \cfrac{1}{e},\quad x_2 = \cfrac{1}{e^2},\quad x_3 = \cfrac{1}{e^3},\quad x_4 = \cfrac{1}{e^4}$

What is the maximum likelihood estimate for $\theta$? Use $\log_e$ wherever appropriate.

![screenshot of Q18](screenshots/q18.png)


**Correct answer:** range: 0.39 – 0.41

---

## Shared context

The information below is common to Questions 19 to 21

Consider the following data set:

$\left\{ x_1 = \begin{bmatrix} 0 \\ 2\end{bmatrix}, x_2 = \begin{bmatrix} 2 \\ 0\end{bmatrix}, x_3 = \begin{bmatrix} 0 \\ 0\end{bmatrix}, x_4 = \begin{bmatrix} 0 \\ -2\end{bmatrix}, x_5 = \begin{bmatrix} -2 \\ 0\end{bmatrix} \right\}$

With $k=2$, as per k-means++, what is the probability of the following points (in that order) being chosen as initial cluster centers? (Enter your answers correct up to three decimal places, in this order)

## MLT W0 #186 Q19 — Question 19 / 21 (1 mark) — Typed answer (numeric / short text)

Points: $x_2, x_1$

![screenshot of Q19](screenshots/q19.png)


**Correct answer:** range: 0.03 – 0.05

---

## MLT W0 #186 Q20 — Question 20 / 21 (1 mark) — Typed answer (numeric / short text)

Points $x_2, x_3$

![screenshot of Q20](screenshots/q20.png)


**Correct answer:** range: 0.01 – 0.03

---

## MLT W0 #186 Q21 — Question 21 / 21 (1 mark) — Typed answer (numeric / short text)

Points $x_2, x_5$ (in that order)

![screenshot of Q21](screenshots/q21.png)


**Correct answer:** range: 0.08 – 0.095

---
