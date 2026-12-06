---
title: "AQ10.2 Activity Questions 2 - Not Graded"
course: "Sep 2026 - ML Foundations"
course_code: "ns_26t3_cs2004"
week: "Week 10"
type: "Activity_Questions"
mode: "Practice"
deadline: "Jan 31, 2027 11:59 PM IST"
questions: 7
question_types: {"Single choice": 6, "Multiple choice (select all that apply)": 1}
answer_key: false
qid: "ML W10 #158"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=197"
---

# AQ10.2 Activity Questions 2 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Week:** Week 10 · **Type:** Activity Questions · **Questions:** 7

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## ML W10 #158 Q1 — Question 1 / 7 (1 mark) — Single choice

Consider the training data ${X_1,X_2,...,X_n}$ with corresponding outputs ${y_1,y_2,...,y_n}$, where $X_i \in \mathbb R^d $ and $ y_i \in \mathbb R $, $ \forall i $. Performance measure in the linear regression is expressed as

![screenshot of Q1](screenshots/q01.png)

- **A.** $\frac{1}{2} \sum_{i=1}^{n} (w^T X_i - y_i)^2$
- **B.** $\frac{1}{2} \sum_{i=1}^{n} (w^T X_i y_i)^2$
- **C.** $\frac{1}{2} \sum_{i=1}^{n} |w^T X_i - y_i|$
- **D.** All of these

---

## ML W10 #158 Q2 — Question 2 / 7 (1 mark) — Single choice

In linear regression, the sum of squares error is a convex function. Is this true statement?

![screenshot of Q2](screenshots/q02.png)

- **A.** Yes, it is a true statement
- **B.** No, it is not a true statement

---

## ML W10 #158 Q3 — Question 3 / 7 (1 mark) — Single choice

The gradient of the sum of squares error with respect to $w$ is

![screenshot of Q3](screenshots/q03.png)

- **A.** $(X^TX)w - X^Ty$
- **B.** $w(X^TX)- X^Ty$
- **C.** $(X^TX)- y$
- **D.** None of these

---

## ML W10 #158 Q4 — Question 4 / 7 (1 mark) — Single choice

The analytical or closed form solution of coefficients $w^*$ of a linear regression model can be expressed as

![screenshot of Q4](screenshots/q04.png)

- **A.** $(X^TX)^{-1} X^Ty$
- **B.** $(X^TX)^{-1} y$
- **C.** $X^{-1} y$
- **D.** None of these

---

## ML W10 #158 Q5 — Question 5 / 7 (1 mark) — Single choice

The pseudo inverse calculation of $(X^TX)^{\dagger}$ requires computation of the order

![screenshot of Q5](screenshots/q05.png)

- **A.** $O(d)$
- **B.** $O(d^2)$
- **C.** $O(d^3)$
- **D.** None of these

---

## ML W10 #158 Q6 — Question 6 / 7 (1 mark) — Single choice

In linear regression, the gradient descent approach iteratively updates the weights as

![screenshot of Q6](screenshots/q06.png)

- **A.** $w^{t+1} = w^t - \eta_t \ ((X^TX)w^t - X^Ty) $
- **B.** $w^{t+1} = w^t - \eta_t \ (w^t(X^TX) - X^Ty) $
- **C.** $w^{t+1} = w^t - \eta_t \ ((X^TX) - y) $
- **D.** None of these

---

## ML W10 #158 Q7 — Question 7 / 7 (1 mark) — Multiple choice (select all that apply)

Which of the following holds for stochastic gradient descent?

![screenshot of Q7](screenshots/q07.png)

- **A.** It samples small set of data points uniformly at random for every iteration to compute the gradient
- **B.** It follows the same path as gradient descent algorithm
- **C.** It takes more iterations compared to gradient descent to converge to optimal values
- **D.** All of these

---
