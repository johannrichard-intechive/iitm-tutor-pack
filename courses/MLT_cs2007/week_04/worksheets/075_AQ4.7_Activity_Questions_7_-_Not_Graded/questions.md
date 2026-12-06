---
title: "AQ4.7: Activity Questions 7 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 4"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 6
question_types: {"Code / long answer": 1, "Single choice": 3, "Multiple choice (select all that apply)": 2}
answer_key: false
qid: "MLT W4 #075"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=95"
---

# AQ4.7: Activity Questions 7 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 4 · **Type:** Activity Questions · **Questions:** 6

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W4 #075 Q1 — Question 1 / 6 (1 mark) — Code / long answer

For a GMM with $5$ mixtures and a dataset of $100$ points, how many new parameters are introduced by the Jensen's inequality in the modified log-likelihood?

![screenshot of Q1](screenshots/q01.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W4 #075 Q2 — Question 2 / 6 (1 mark) — Single choice

How do we interpret the parameter $\lambda_k^{i}$?

![screenshot of Q2](screenshots/q02.png)

- **A.** The probability of the point $x_i$ belonging to mixture $k$, that is, $P(z_i = k\ | x_i)$
- **B.** The density of the point $x_i$ given that it is from mixture $k$, that is, $f(x_i\ |\ z_i = k\ ;\ \mu_k, \sigma_k^2)$
- **C.** This parameter cannot be interpreted either as a probability or as a density.

---

## MLT W4 #075 Q3 — Question 3 / 6 (1 mark) — Single choice

What is the contribution of the $i^{th}$ data-point to the modified log-likelihood that arises from applying the Jensen's inequality?

![screenshot of Q3](screenshots/q03.png)

- **A.** $\sum \limits_{k = 1}^{K} \log \left[ \pi_k \cdot \cfrac{1}{\sqrt{2 \pi} \sigma_k} \cdot \exp\left[ \cfrac{-(x_i - \mu_k)^2}{2 \sigma_k^2} \right] \right]$
- **B.** $\log \left[ \sum \limits_{k = 1}^{K} \pi_k \cdot \cfrac{1}{\sqrt{2 \pi} \sigma_k} \cdot \exp\left[ \cfrac{-(x_i - \mu_k)^2}{2 \sigma_k^2} \right] \right]$
- **C.** $\sum \limits_{k = 1}^{K} \log \left[ \cfrac{\pi_k}{\lambda_k^{i}} \cdot \cfrac{1}{\sqrt{2 \pi} \sigma_k} \cdot \exp\left[ \cfrac{-(x_i - \mu_k)^2}{2 \sigma_k^2} \right] \right]$
- **D.** $\sum \limits_{k = 1}^{K} \lambda_k^{i} \cdot \log \left[ \cfrac{\pi_k}{\lambda_k^{i}} \cdot \cfrac{1}{\sqrt{2 \pi} \sigma_k} \cdot \exp\left[ \cfrac{-(x_i - \mu_k)^2}{2 \sigma_k^2} \right] \right]$

---

## MLT W4 #075 Q4 — Question 4 / 6 (1 mark) — Single choice

In the context of GMMs, the modified log-likelihood is:

![screenshot of Q4](screenshots/q04.png)

- **A.** an upper-bound for the log-likehood
- **B.** a lower-bound for the log-likelihood
- **C.** equal to the log-likelihood

---

## MLT W4 #075 Q5 — Question 5 / 6 (1 mark) — Multiple choice (select all that apply)

Consider a dataset with $n$ points and a GMM with $K$ mixtures. If we fix $\lambda$ and maximize for $\theta$, what is our estimates for the mean of the $k^{th}$ mixture? Exactly two options are correct.

![screenshot of Q5](screenshots/q05.png)

- **A.** It is the weighted mean of the $n$ points, where the weight for point $i$ in mixture $k$ is given by $\lambda_k^{i}$
- **B.** It is the mean of the $n$ points
- **C.** $\hat{\mu}_k^{\tiny MML} = \cfrac{1}{n} \cdot \sum \limits_{i = 1}^{n} x_i$
- **D.** $\hat{\mu}_k^{\tiny MML} = \large \cfrac{\sum \limits_{i = 1}^{n} \lambda_k^{i} x_i}{\sum \limits_{i = 1}^{n} \lambda_k^{i}}$

---

## MLT W4 #075 Q6 — Question 6 / 6 (1 mark) — Multiple choice (select all that apply)

If we fix $\theta$ and solve for $\lambda$s, which of the following statements are true?

![screenshot of Q6](screenshots/q06.png)

- **A.** $\hat{\lambda}_k^{i}$ is the probability that the point $x_i$ belongs to mixture $k$, that is, $P(z_i = k\ |\ x_i)$
- **B.** $\hat{\lambda}_k^{i} = \cfrac{f(x_i\ |\ z_i = k\ ;\ \mu_k, \sigma_k^2) \cdot P(z_i = k)}{f(x_i)}$
- **C.** $\hat{\lambda}_k^{i}$ is dependent on $\hat{\lambda}^{j}_k$ for $i \neq j$

---
