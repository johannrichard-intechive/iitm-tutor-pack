---
title: "Week 4 - Graded Assignment 4"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 4"
type: "Graded"
mode: "Graded"
deadline: "Nov 01, 2026 11:59 PM IST"
questions: 11
question_types: {"Single choice": 6, "Typed answer (numeric / short text)": 5}
answer_key: true
qid: "MLT W4 #080"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=100"
---

# Week 4 - Graded Assignment 4

**Course:** Sep 2026 - MLT · **Week:** Week 4 · **Type:** Graded · **Questions:** 11

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 6

For all questions involving the Bernoulli distribution, the parameter $p$ is $P(x = 1)$.

## MLT W4 #080 Q1 — Question 1 / 11 (1 mark) — Single choice

Consider a dataset that has $10$ zeros and $5$ ones. What is the likelihood function if we assume a Bernoulli distribution with parameter $p$ as the probabilistic model?

![screenshot of Q1](screenshots/q01.png)

- **A.** $p^{15}$
- **B.** $(1 - p)^{15}$
- **C.** $p^{10} \cdot (1 - p)^5$
- **D.** $p^{5} \cdot (1 - p)^{10}$

**Correct answer:** D

---

## MLT W4 #080 Q2 — Question 2 / 11 (1 mark) — Typed answer (numeric / short text)

In the previous question, what is the estimate of $\hat{p}_{\tiny ML}$? Enter your answer correct to two decimal places.

![screenshot of Q2](screenshots/q02.png)


**Correct answer:** range: 0.32 – 0.34

---

## MLT W4 #080 Q3 — Question 3 / 11 (1 mark) — Single choice

Consider a dataset that has a single feature ($x$). The first column in the table below represents the value of the feature, the second column represents the number of times it occurs in the dataset.

| $x$ | Frequency || -1 | 1 | | 0 | 1 | | 2 | 4 | | 4 | 2 | | 5 | 2 |

If we use a Gaussian distribution to model this data, find the maximum likelihood estimate of the mean.

![screenshot of Q3](screenshots/q03.png)

- **A.** $2$
- **B.** $0$
- **C.** $2.5$
- **D.** The mean cannot be computed as the variance of the Gaussian is not explicitly specified.

**Correct answer:** C

---

## MLT W4 #080 Q4 — Question 4 / 11 (1 mark) — Single choice

Consider a beta prior for the parameter $p$ of a Bernoulli distribution:

$p \sim \text{Beta}(3, 2)$

The dataset has $15$ ones and $10$ zeros. What is the posterior?

![screenshot of Q4](screenshots/q04.png)

- **A.** $\text{Beta}(3, 2)$
- **B.** $\text{Beta}(13, 17)$
- **C.** $\text{Beta}(18, 12)$
- **D.** $\text{Beta}(17, 11)$

**Correct answer:** C

---

## MLT W4 #080 Q5 — Question 5 / 11 (1 mark) — Typed answer (numeric / short text)

In the previous question, we use the expected value of the posterior as a point-estimate for the parameter of the Bernoulli distribution. What is $\hat{p}$? Enter your answer correct to two decimal places.

![screenshot of Q5](screenshots/q05.png)


**Correct answer:** range: 0.59 – 0.61

---

## MLT W4 #080 Q6 — Question 6 / 11 (1 mark) — Single choice

Consider the following prior distribution (Beta) of the parameter $p$ of a Bernoulli distribution:

![image](images/5429926289211392.png)

After observing $10$ data-points, the following is the posterior distribution:

![image](images/6555826196054016.png)

Ignore the values on the Y-axis and just focus on the shapes of the distributions. Which of the following could correspond to the observed data?

![screenshot of Q6](screenshots/q06.png)

- **A.** $\{1,\quad 1,\quad 1,\quad 0,\quad 1,\quad 1,\quad 0,\quad 1,\quad 1,\quad 1\}$
- **B.** $\{0,\quad 1,\quad 0,\quad 0,\quad 0,\quad 1,\quad 0,\quad 0,\quad 0,\quad 0\}$
- **C.** $\{1,\quad 1,\quad 0,\quad 1,\quad 0,\quad 0,\quad 0,\quad 1,\quad 1,\quad 0\}$

**Correct answer:** C

---

## Shared context

The information below is common to Questions 7 to 11

Common Data for questions (7) to (9)

We wish to fit a GMM with $K = 2$ for a dataset having $4$ points. At the beginning of the $t^{th}$ time step of the EM algorithm, we have $\theta^{(t)}$ as follows:

$\pi_1 = 0.3,\quad \pi_2 = 0.7\\ \mu_1 = 2,\quad \sigma_1^2 = 1\\ \mu_2 = 3,\quad \sigma_2^2 = 1$

The density of the points given a particular mixture is given to you for all four points. $f$ is the density of a Gaussian.

| $x_i$ | $f(x_i\ |\ z_i = 1)$ | $f(x_i\ |\ z_i = 2)$ || 1 | 0.242 | 0.054 | | 2 | 0.399 | 0.242 | | 3 | 0.242 | 0.399 | | 4 | 0.054 | 0.242 |

Use three decimal places for all quantities throughout the questions.

## MLT W4 #080 Q7 — Question 7 / 11 (1 mark) — Typed answer (numeric / short text)

What is the value of $\lambda^{i}_k$ for $i = 1$ and $k = 2$ after the E-step? Enter your answer correct to three decimal places.

![screenshot of Q7](screenshots/q07.png)


**Correct answer:** range: 0.32 – 0.36

---

## MLT W4 #080 Q8 — Question 8 / 11 (1 mark) — Single choice

If we pause the algorithm at this stage (after the E-step) and use the $\lambda_k^{i}$ values to do a hard-clustering, what would be the cluster assignment? We use the following rule to come up with cluster assignments:

$z_i = \operatorname*{argmax} \limits_{k} \lambda_k^{i}$

The answer is in the form of a vector: $\mathbf{z} = \begin{bmatrix}z_1 & z_2 & z_3 & z_4\end{bmatrix}^T$.

![screenshot of Q8](screenshots/q08.png)

- **A.** $\begin{bmatrix} 1 & 1 & 1 & 1 \end{bmatrix}^T$
- **B.** $\begin{bmatrix} 2 & 2 & 2 & 2 \end{bmatrix}^T$
- **C.** $\begin{bmatrix} 1 & 1 & 2 & 2 \end{bmatrix}^T$
- **D.** $\begin{bmatrix} 1 & 2 & 2 & 2 \end{bmatrix}^T$

**Correct answer:** D

---

## MLT W4 #080 Q9 — Question 9 / 11 (1 mark) — Typed answer (numeric / short text)

What is the value of $\mu_1$ after the M-step? Enter your answer correct to three decimal places.

![screenshot of Q9](screenshots/q09.png)


**Correct answer:** range: 1.7 – 1.9

---

## MLT W4 #080 Q10 — Question 10 / 11 (1 mark) — Typed answer (numeric / short text)

A GMM is fit for a dataset with $5$ points. At some time-step in the EM algorithm, the following are the values of $\lambda_k^{i}$ for all points in the dataset for the $k^{th}$ mixture after the E-step:

$\lambda_k^{1} = 0.3\\ \lambda_k^{2} = 0.1\\ \lambda_k^{3} = 0.4\\ \lambda_k^{4} = 0.8\\ \lambda_k^{5} = 0.2$

What is the estimate of $\pi_k$ after the M-step? Enter your answer correct to two decimal places.

![screenshot of Q10](screenshots/q10.png)


**Correct answer:** range: 0.35 – 0.37

---

## MLT W4 #080 Q11 — Question 11 / 11 (1 mark) — Single choice

What is the value of the following expression after the E-step at time-step $t$ in the EM algorithm? There are $100$ data-points and $3$ mixtures.

$\sum \limits_{i = 1}^{100} \sum \limits_{k = 1}^{3} \lambda_k^{i}$

![screenshot of Q11](screenshots/q11.png)

- **A.** $3$
- **B.** $100$
- **C.** $103$
- **D.** $300$
- **E.** $1$
- **F.** The answer depends on the time-step $t$ we are at

**Correct answer:** B

---
