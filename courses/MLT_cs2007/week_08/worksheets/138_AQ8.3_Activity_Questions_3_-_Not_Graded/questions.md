---
title: "AQ8.3: Activity Questions 3 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 8"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 6
question_types: {"Single choice": 3, "Code / long answer": 3}
answer_key: false
qid: "MLT W8 #138"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=162"
---

# AQ8.3: Activity Questions 3 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 8 · **Type:** Activity Questions · **Questions:** 6

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W8 #138 Q1 — Question 1 / 6 (1 mark) — Single choice

What is the estimate for $p = P(y=1)$? Assume that $y_i \in {0, 1}$.

![screenshot of Q1](screenshots/q01.png)

- **A.** $\dfrac{1}{n}\sum\limits_{i=1}^{n} y_i$
- **B.** $\sum\limits_{i=1}^{n} y_i$
- **C.** $\dfrac{1}{n^2}\sum\limits_{i=1}^{n} y_i$
- **D.** $\dfrac{1}{n}\sum\limits_{i=1}^{n} (1-y_i)$

---

## MLT W8 #138 Q2 — Question 2 / 6 (1 mark) — Single choice

Let $p_j^{y}$ denote the probability that the data point belonging to the $y$ label takes the $j^{th}$ feature value as $1$ in binary classification problems with binary features. What is the estimate for $p_j^{y}$? Assume the class conditional independence of features.

![screenshot of Q2](screenshots/q02.png)

- **A.** $\dfrac{\sum\limits_{i=1}^{n}\mathbb{1}(f_j^i = 1)}{\sum\limits_{i=1}^{n}\mathbb{1}(y_i = y)}$
- **B.** $\dfrac{\sum\limits_{i=1}^{n}\mathbb{1}(f_j^i = 1, y_i = y)}{\sum\limits_{i=1}^{n}\mathbb{1}(y_i = y)}$
- **C.** $\dfrac{\sum\limits_{i=1}^{n}\mathbb{1}(f_j^i = 1, y_i = y)}{\sum\limits_{i=1}^{n}y_i}$
- **D.** $\dfrac{\sum\limits_{i=1}^{n}\mathbb{1}( y_i = y)}{\sum\limits_{i=1}^{n}y_i}$

---

## MLT W8 #138 Q3 — Question 3 / 6 (1 mark) — Code / long answer

The following condition holds true for an unseen data point $x_{\text{test}}$:

$P(y_{\text{test}}=1|x_{\text{test}}) >P(y_{\text{test}}=0|x_{\text{test}})$

What will be the predicted label for $x_{\text{test}}$?

![screenshot of Q3](screenshots/q03.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W8 #138 Q4 — Question 4 / 6 (1 mark) — Single choice

What is the naive condition in a naive Bayes algorithm?

![screenshot of Q4](screenshots/q04.png)

- **A.** Features are correlated of each other.
- **B.** Features are binary.
- **C.** Labels are independent of features.
- **D.** Features are conditionally independent given the labels.

---

## MLT W8 #138 Q5 — Question 5 / 6 (1 mark) — Code / long answer

Common data for questions 5 and 6

Consider the binary classification problem with $4$ binary features. The labels follow uniform(${0, 1}$) distribution. If the training dataset contains the following four points belonging to $\{0, 1\}^4$:

$[1, 0, 1, 0], [1, 1, 1, 0], [0, 0, 1, 1], [0, 1, 0, 1]$

The labels of the points are $0, 1, 1, $ and $0$, respectively. Assume that the naive condition holds true.

![screenshot of Q5](screenshots/q05.png)


Question 5 / 6
Flag for review
1 mark

With what probability does the first feature of a point take the value $0$ given that the point is labeled $0$?

Your answer

Only numeric input is accepted for this question.

---

## MLT W8 #138 Q6 — Question 6 / 6 (1 mark) — Code / long answer

Common data for questions 5 and 6

Consider the binary classification problem with $4$ binary features. The labels follow uniform(${0, 1}$) distribution. If the training dataset contains the following four points belonging to $\{0, 1\}^4$:

$[1, 0, 1, 0], [1, 1, 1, 0], [0, 0, 1, 1], [0, 1, 0, 1]$

The labels of the points are $0, 1, 1, $ and $0$, respectively. Assume that the naive condition holds true.

![screenshot of Q6](screenshots/q06.png)


Question 6 / 6
Flag for review
1 mark

Using a naive Bayes algorithm, what will be the prediction (label $0$ or $1$) for the point $[1, 0, 1, 0]$?

Your answer

Only numeric input is accepted for this question.

---
