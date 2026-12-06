---
title: "AQ5.7: Activity Questions 7 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 5"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 5
question_types: {"Single choice": 4, "Multiple choice (select all that apply)": 1}
answer_key: false
qid: "MLT W5 #096"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=117"
---

# AQ5.7: Activity Questions 7 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 5 · **Type:** Activity Questions · **Questions:** 5

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W5 #096 Q1 — Question 1 / 5 (1 mark) — Single choice

What is the assumption about the noise '$\epsilon$' in the probabilistic model of linear regression?

![screenshot of Q1](screenshots/q01.png)

- **A.** $\epsilon \sim N(0, \sigma^2)$
- **B.** $\epsilon \sim N(1, \sigma^2)$
- **C.** $\epsilon \sim N(0, 1)$
- **D.** $\epsilon \sim N(1, 1)$

---

## MLT W5 #096 Q2 — Question 2 / 5 (1 mark) — Single choice

What will be the likelihood function '$L$' for $w$ if $y_i|x_i = w^Tx_i+\epsilon$, where $\epsilon$ is the noise assumed for the probabilistic model of linear regression? Ignore the constant terms in the likelihood function.

![screenshot of Q2](screenshots/q02.png)

- **A.** $L(w;~x_1, x_2, ...x_n, y_1, y_2,...,y_n) = \prod\limits_{i=1}^{n} \exp\left(\dfrac{-(w^Tx_i)^2}{2\sigma^2}\right)$
- **B.** $L(w;~x_1, x_2, ...x_n, y_1, y_2,...,y_n) = \prod\limits_{i=1}^{n} \exp\left(\dfrac{-w^Tx_i}{2\sigma^2}\right)$
- **C.** $L(w;~x_1, x_2, ...x_n, y_1, y_2,...,y_n) = \prod\limits_{i=1}^{n} \exp\left(\dfrac{-(w^Tx_i-y_i)^2}{2\sigma^2}\right)$
- **D.** $L(w;~x_1, x_2, ...x_n, y_1, y_2,...,y_n) = \prod\limits_{i=1}^{n} \exp\left(\dfrac{w^Tx_i-y_i}{2\sigma^2}\right)$

---

## MLT W5 #096 Q3 — Question 3 / 5 (1 mark) — Multiple choice (select all that apply)

What is the optimization function while estimating the parameters $w$ of the probabilistic linear regression model?

![screenshot of Q3](screenshots/q03.png)

- **A.** $\max\limits_{w} \sum\limits_{i=1}^{n}(w^Tx_i-y_i)^2 $
- **B.** $\max\limits_{w} \sum\limits_{i=1}^{n}-(w^Tx_i-y_i)^2 $
- **C.** $\min\limits_{w} \sum\limits_{i=1}^{n}(w^Tx_i-y_i)^2 $
- **D.** $\min\limits_{w} \sum\limits_{i=1}^{n}-(w^Tx_i-y_i)^2 $

---

## MLT W5 #096 Q4 — Question 4 / 5 (1 mark) — Single choice

Is the following statement true or false?

ML estimator assuming zero mean gaussian noise is the same as linear regression with squared error?

![screenshot of Q4](screenshots/q04.png)

- **A.** True
- **B.** False

---

## MLT W5 #096 Q5 — Question 5 / 5 (1 mark) — Single choice

Is the following statement true or false?

If the noise follows a distribution other than the Gaussian distribution, ML estimator is the same as linear regression with squared error?

![screenshot of Q5](screenshots/q05.png)

- **A.** True
- **B.** False

---
