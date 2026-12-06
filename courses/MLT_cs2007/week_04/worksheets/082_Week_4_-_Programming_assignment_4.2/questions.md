---
title: "Week 4 - Programming assignment 4.2"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 4"
type: "Programming"
mode: "Graded"
deadline: "Nov 01, 2026 11:59 PM IST"
questions: 11
question_types: {"Typed answer (numeric / short text)": 11}
answer_key: true
qid: "MLT W4 #082"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=102"
---

# Week 4 - Programming assignment 4.2

**Course:** Sep 2026 - MLT · **Week:** Week 4 · **Type:** Programming · **Questions:** 11

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 11
Link to colab: https://colab.research.google.com/drive/13sd6sR2rE4CwpP2p71v0ZIO4rozlyGbx?usp=sharing

## MLT W4 #082 Q1 — Question 1 / 11 (1 mark) — Typed answer (numeric / short text)

Consider a GMM with $K = 3$. The mixture probabilities are given below. It is easier to work with zero-indexing, hence we will index our mixtures starting from $0$:

$\pi_0 = 0.3\\ \pi_1 = 0.5\\ \pi_2 = 0.2$

Perform step-1 of the sampling process by choosing one of the three mixtures based on the above distribution. Call this value $k$. Use the cell given below for all your computation. Do not change the seed value. Enter $k$ as your answer.

![screenshot of Q1](screenshots/q01.png)


**Correct answer:** 1

---

## MLT W4 #082 Q2 — Question 2 / 11 (1 mark) — Typed answer (numeric / short text)

Now we move to step-2 of the sampling process. Sample a point from mixture $k$ (obtained from the previous question). The means and variances of the mixtures are as follows:

$\mu_1 = -4, \sigma_1^2 = 2\\ \mu_2 = 0, \sigma_2^2 = 1\\ \mu_3 = 5, \sigma_3^2 = 3$

Use the cell given below for all your computation. Enter the sampled point correct to three decimal places.

![screenshot of Q2](screenshots/q02.png)


**Correct answer:** range: 0.9 – 1

---

## MLT W4 #082 Q3 — Question 3 / 11 (1 mark) — Typed answer (numeric / short text)

Now that we have sampled one point, we are ready to do more. Sample $100,000$ points from the GMM. Generate each point step by step. Store the samples in a NumPy array X of shape $(100,000, )$. X[i] should hold the value of the $i^{th}$ point generated from the GMM. Use the cell below for all your computation. Enter the mean of X as your answer correct to three decimal places.

![screenshot of Q3](screenshots/q03.png)


**Correct answer:** range: -0.22 – -0.18

---

## MLT W4 #082 Q4 — Question 4 / 11 (1 mark) — Typed answer (numeric / short text)

Plot a histogram of the dataset. Play around with the bins parameter of the plt.hist method.

![screenshot of Q4](screenshots/q04.png)


**Correct answer:** 0

---

## MLT W4 #082 Q5 — Question 5 / 11 (1 mark) — Typed answer (numeric / short text)

Write a function init that initializes the parameters of the GMM and returns theta_0, a NumPy array of shape $(3K, )$. The first $K$ elements of theta_0 ($\boldsymbol{\theta}^{(0)}$) represents the means of the three mixtures, the next $K$ represent the variances and the last $K$ represent the mixture probabilities.

The exact values to be used are as follows:

(1) $\mu_0 = 1, \mu_1 = 2, \mu_2 = 3$

(2) $\sigma_0^2 = \sigma_1^2 = \sigma_2^2 = 1$

(3) $\pi_0 = \pi_1 = \pi_2 = 1/3$

Enter $||\boldsymbol{\theta}^{(0)}||$ as your answer correct to two decimal places. Keep this variable theta_0 as it will be used in subsequent problems.

![screenshot of Q5](screenshots/q05.png)


**Correct answer:** range: 4.1 – 4.2

---

## MLT W4 #082 Q6 — Question 6 / 11 (1 mark) — Typed answer (numeric / short text)

Write a function estep that accepts theta and X as arguments. It should perform the E-step and return an array lamb of shape (n, K). The element lamb[i][k] is equal to $\lambda_k^{i}$. For the purposes of evaluation, run the function on theta_0 and X. Call the returned value lamb_1. Compute the sum of the zeroth column of the matrix lamb_1 and enter that as your answer correct to two decimal places. Keep this variable lamb_1 as it will be used in subsequent problems.

![screenshot of Q6](screenshots/q06.png)


**Correct answer:** range: 68200 – 68400

---

## MLT W4 #082 Q7 — Question 7 / 11 (1 mark) — Typed answer (numeric / short text)

Write a function mstep that accepts lamb and X as arguments. It should perform the M-step and return a NumPy array theta, the updated parameters, namely. We follow the same convention for storing the parameters as was done during the init step. For the purposes of evaluation, compute the value of the function for lamb_1 and X. Call the returned value theta_1 ($\boldsymbol{\theta}^{(1)}$). Enter $||\boldsymbol{\theta}^{(1)}||$ as your answer correct to two decimal places.

![screenshot of Q7](screenshots/q07.png)


**Correct answer:** range: 8.6 – 8.8

---

## MLT W4 #082 Q8 — Question 8 / 11 (1 mark) — Typed answer (numeric / short text)

Given two vectors $\boldsymbol{\theta}^{(t)}$ and $\boldsymbol{\theta}^{(t + 1)}$, write a function distance that accepts these two vectors as arguments and returns the distance between them:

$||\boldsymbol{\theta}^{(t + 1)} - \boldsymbol{\theta}^{(t)}||$

For the purposes of evaluation, compute the distance between $\boldsymbol{\theta}^{(0)}$ and $\boldsymbol{\theta}^{(1)}$ and report your answer correct to two decimal places.

![screenshot of Q8](screenshots/q08.png)


**Correct answer:** range: 6.2 – 6.3

---

## MLT W4 #082 Q9 — Question 9 / 11 (1 mark) — Typed answer (numeric / short text)

Perform the EM algorithm until convergence. The stopping-criterion is that the distance between the two parameter-vectors should be less than $0.01$.

$||\boldsymbol{\theta}^{(t + 1)} - \boldsymbol{\theta}^{(t)}|| < 0.01$

Initialize the parameters to $\boldsymbol{\theta}^{(0)}$. Find the number of iterations it takes for the algorithm to converge. Enter this as your answer.

This is going to take some time. Hold tight!

![screenshot of Q9](screenshots/q09.png)


**Correct answer:** range: 70 – 75

---

## MLT W4 #082 Q10 — Question 10 / 11 (1 mark) — Typed answer (numeric / short text)

Let us now verify the correctness of our algorithm. We know the true parameters here:

$\boldsymbol{\theta} = \begin{bmatrix} -4\\ 0\\ 5\\ 2\\ 1\\ 3\\ 0.3\\ 0.5\\ 0.2 \end{bmatrix}$

Let $\boldsymbol{\theta}^{*}$ be the parameter at convergence. Compute the distance between this vector and the true parameter vector. Enter your answer correct to two decimal places. The smaller the distance, better our estimate.

![screenshot of Q10](screenshots/q10.png)


**Correct answer:** range: 0.09 – 0.11

---

## MLT W4 #082 Q11 — Question 11 / 11 (1 mark) — Typed answer (numeric / short text)

We shall do a hard clustering of the data-points. Use the final lamb value obtained and cluster the points using:

$z_i = \operatorname*{argmax} \limits_{k} \lambda_k^{i}$

Let $0$, $1$ and $2$ correspond to the colors red, blue and green respectively. Plot three colored histograms on the same figure, one for each cluster.

![screenshot of Q11](screenshots/q11.png)


**Correct answer:** 0

---
