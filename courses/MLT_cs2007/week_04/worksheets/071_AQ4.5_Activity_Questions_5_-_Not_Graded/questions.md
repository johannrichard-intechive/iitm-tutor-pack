---
title: "AQ4.5: Activity Questions 5 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 4"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 3
question_types: {"Single choice": 3}
answer_key: false
qid: "MLT W4 #071"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=91"
---

# AQ4.5: Activity Questions 5 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 4 · **Type:** Activity Questions · **Questions:** 3

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W4 #071 Q1 — Question 1 / 3 (1 mark) — Single choice

What does the following expression correspond to in the context of a GMM? Here $z_i$ is the latent variable corresponding to the point $x_i$.

$\cfrac{1}{\sqrt{2\pi} \sigma_k} \cdot \exp \left[\cfrac{-(x_i - \mu_k)^2}{2 \sigma_k^2} \right]$

Here $f(.)$ and $P(.)$ are the pdf and pmf of the random variable in question.

![screenshot of Q1](screenshots/q01.png)

- **A.** $P(z_i = k\ |\ x_i)$
- **B.** $f(x_i\ |\ z_i = k\ ;\ \mu_k, \sigma_k^2)$
- **C.** $f(x_i, z_i = k\ ;\ \mu_k, \sigma_k^2)$
- **D.** $f(x_i)$

---

## MLT W4 #071 Q2 — Question 2 / 3 (1 mark) — Single choice

Which of the following expressions is the likelihood of a dataset ${x_1, \cdots, x_n}$ for a GMM with $K$ mixtures and parameters $(\pi_k, \mu_k, \sigma^2_k)$ for the $k^{th}$ mixture? $f$ is the density of a Gaussian.

![screenshot of Q2](screenshots/q02.png)

- **A.** $\prod \limits_{i = 1}^{n} \left[ \prod \limits_{k = 1}^{K} \pi_k \cdot f(x_i;\ \mu_k, \sigma^2_k) \right]$
- **B.** $\prod \limits_{i = 1}^{n} \left[ \sum \limits_{k = 1}^{K} \pi_k \cdot f(x_i;\ \mu_k, \sigma^2_k) \right]$
- **C.** $\sum \limits_{i = 1}^{n} \prod \limits_{k = 1}^{K} \pi_k \cdot f(x_i; \mu_k, \sigma^2_k)$
- **D.** $\sum \limits_{i = 1}^{n} \sum \limits_{k = 1}^{K} \pi_k \cdot f(x_i; \mu_k, \sigma^2_k)$

---

## MLT W4 #071 Q3 — Question 3 / 3 (1 mark) — Single choice

What is the contribution of the $i^{th}$ data-point to the log-likelihood function of a GMM with $K$ mixtures? The density of the $k^{th}$ mixture is given by $f(x\ ;\ \mu_k, \sigma_k^2)$.

![screenshot of Q3](screenshots/q03.png)

- **A.** $\sum \limits_{k = 1}^{K} \log \left[ \pi_k f(x_i\ ;\ \mu_k, \sigma^2_k) \right]$
- **B.** $\prod \limits_{k = 1}^{K} \log \left[ \pi_k f(x_i\ ;\ \mu_k, \sigma^2_k) \right]$
- **C.** $\log \left[ \sum \limits_{k = 1}^{K} \pi_k f(x_i\ ;\ \mu_k, \sigma^2_k) \right]$

---
