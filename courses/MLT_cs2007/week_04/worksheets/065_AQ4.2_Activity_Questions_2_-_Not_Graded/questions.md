---
title: "AQ4.2: Activity Questions 2 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 4"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 6
question_types: {"Single choice": 3, "Code / long answer": 2, "Multiple choice (select all that apply)": 1}
answer_key: false
qid: "MLT W4 #065"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=85"
---

# AQ4.2: Activity Questions 2 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 4 · **Type:** Activity Questions · **Questions:** 6

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W4 #065 Q1 — Question 1 / 6 (1 mark) — Single choice

What is the expression for the likelihood function for the following observations if we assume a Bernoulli distribution with parameter $p$ as our model?

$\{1,\quad 1,\quad 0,\quad 0,\quad 1,\quad 0,\quad 0\}$

![screenshot of Q1](screenshots/q01.png)

- **A.** $p^3$
- **B.** $(1 - p)^4$
- **C.** $p^3 (1 - p)^4$
- **D.** $p^3 + (1 - p)^4$
- **E.** $p^4(1 - p)^3$

---

## MLT W4 #065 Q2 — Question 2 / 6 (1 mark) — Code / long answer

What is the maximum likelihood estimate of the parameter $p$ based on the observed data from the previous question? Enter your answer correct to two decimal places.

![screenshot of Q2](screenshots/q02.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W4 #065 Q3 — Question 3 / 6 (1 mark) — Multiple choice (select all that apply)

Why do we work with log-likelihoods rather than just the likelihood?

![screenshot of Q3](screenshots/q03.png)

- **A.** $\log$ is a monotonically increasing function
- **B.** Since the likelihood involves the product of quantities less than $1$, the likelihood will be a very small number, making it a hard quantity to work with computationally. $\log$ of fractions is computationally easier to handle.
- **C.** $\log$ transforms products to sums and thus making the objective function more friendly for optimization, especially when taking derivatives.

---

## MLT W4 #065 Q4 — Question 4 / 6 (1 mark) — Single choice

Which of the following is the expression for the likelihood function for a Gaussian distribution with parameters $(\mu, \sigma^2)$ given the dataset ${x_1, \cdots, x_n}$? Here, $f$ is the density of the Gaussian.

![screenshot of Q4](screenshots/q04.png)

- **A.** $\prod \limits_{i = 1}^{n} P(x_i\ ;\ \mu, \sigma^2)$
- **B.** $\prod \limits_{i = 1}^{n} f(x_i\ ;\ \mu, \sigma^2)$
- **C.** Both (a) and (b)
- **D.** Neither (a) nor (b)

---

## MLT W4 #065 Q5 — Question 5 / 6 (1 mark) — Single choice

Which of the following is the correct formulation of the optimization problem for determining the ML estimate of the mean of a Gaussian distribution given a variance $\sigma^2$ which has already been determined? The dataset is ${x_1, \cdots, x_n}$.

![screenshot of Q5](screenshots/q05.png)

- **A.** $\max \limits_{\mu}\quad \sum \limits_{i = 1}^{n} (x_i - \mu)^2$
- **B.** $\max \limits_{\mu}\quad \sum \limits_{i = 1}^{n} -(x_i - \mu)^2$
- **C.** Both (a) and (b) are wrong as the objective function depends on $\sigma$

---

## MLT W4 #065 Q6 — Question 6 / 6 (1 mark) — Code / long answer

What is the maximum likelihood estimate for the mean of a Gaussian distribution that generates the following data? Assume that the variance of the distribution is a constant. Enter your answer correct to two decimal places.

$\{2.9,\quad 1.9,\quad 0.9,\quad 3.2,\quad 0.5,\quad 1.6,\quad 2.1,\quad 1.3,\quad 1.7,\quad 2.7 \}$

![screenshot of Q6](screenshots/q06.png)


Your answer

Only numeric input is accepted for this question.

---
