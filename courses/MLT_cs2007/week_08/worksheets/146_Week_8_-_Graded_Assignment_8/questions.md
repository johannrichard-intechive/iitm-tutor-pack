---
title: "Week 8 - Graded Assignment 8"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 8"
type: "Graded"
mode: "Graded"
deadline: "Nov 29, 2026 11:59 PM IST"
questions: 9
question_types: {"Single choice": 4, "Typed answer (numeric / short text)": 5}
answer_key: true
qid: "MLT W8 #146"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=170"
---

# Week 8 - Graded Assignment 8

**Course:** Sep 2026 - MLT · **Week:** Week 8 · **Type:** Graded · **Questions:** 9

**Answer key:** included (from the portal's Review page)

## MLT W8 #146 Q1 — Question 1 / 9 (1 mark) — Single choice

Consider the two different generative model-based algorithms.

Model $1$: chances of occurring a feature are affected by the occurrence of other features and the model does not impose any additional condition on conditional independence of features.
Model $2$: chances of occurring a feature are not affected by the occurrence of other features and therefore, the model assumes that features are conditionally independent of the label.

Which model has more parameters to estimate?

![screenshot of Q1](screenshots/q01.png)

- **A.** Model $1$
- **B.** Model $2$

**Correct answer:** A

---

## MLT W8 #146 Q2 — Question 2 / 9 (1 mark) — Single choice

Which of the following statement is/are always correct in context to the naive Bayes classification algorithm for binary classification with all binary features? Here, $\hat{p}_j^y$ denotes the estimate for the probability that the $j^{th}$ feature value of a data point is $1$ given that the point has the label $y$.

![screenshot of Q2](screenshots/q02.png)

- **A.** If $\hat{p}_j^y = 0.2$ for $y=0$, then $\hat{p}_j^y = 0.8$ for $y=1$
- **B.** $\sum\limits_{j=1}^{d} \hat{p}_j^{y}= 1$ for any $y$
- **C.** If $\hat{p}_j^y = 0$ for $y=0$, then $\hat{p}_j^y = 0$ for $y=1$
- **D.** If $\hat{p}_j^1 = 0$, no labeled $1$ example in the training dataset takes $j^{th}$ feature values as $1$.
- **E.** None of the above

**Correct answer:** D

---

## MLT W8 #146 Q3 — Question 3 / 9 (1 mark) — Single choice

A naive Bayes model is trained on a dataset containing $d$ features $f_1, f_2, ..., f_d$. Labels are $0$ and $1$. If a test point was predicted to have the label $1$, which of the following expression should be sufficient for this prediction?

![screenshot of Q3](screenshots/q03.png)

- **A.** $P(y=1)> P(y=1)$
- **B.** $\prod\limits_{i=1}^d P(f_i|y=1) >\prod\limits_{i=1}^d P(f_i|y=0) $
- **C.** $ \left(\prod\limits_{j=1}^d (\hat{p}_j^1)^{f_j}(1-\hat{p}_j^1)^{1-f_j}\right)P(y=1) >\left(\prod\limits_{j=1}^d (\hat{p}_j^0)^{f_j}(1-\hat{p}_j^0)^{1-f_j}\right)P(y=0) $
- **D.** None of the above

**Correct answer:** C

---

## MLT W8 #146 Q4 — Question 4 / 9 (1 mark) — Typed answer (numeric / short text)

Consider a binary classification dataset contains only one feature and the data points given the label follow the given distribution

$x|(y=0) \sim \text{N}(0, 2)\\ x|(y=1) \sim \text{N}(2, \sigma^2)$

If the decision boundary learned using the gaussian naive Bayes algorithm is linear, what is the value of $\sigma^2$?

![screenshot of Q4](screenshots/q04.png)


**Correct answer:** 2

---

## Shared context

The information below is common to Questions 5 to 7

Common data for questions 6 and 7

Consider the following binary classification dataset with two features $f_1$ and $f_2$. The data points given the labels follow the Gaussian distribution. The dataset is given as

![image](images/4801319841824768.png)
![image](images/5657892885626880.png)

## MLT W8 #146 Q5 — Question 5 / 9 (1 mark) — Typed answer (numeric / short text)

What will be the value of $\hat{p}, $ the estimate for $P(y=1)$?

![screenshot of Q5](screenshots/q05.png)


**Correct answer:** 0.5

---

## MLT W8 #146 Q6 — Question 6 / 9 (1 mark) — Single choice

What will be the value of $\hat{\mu}_0?$

![screenshot of Q6](screenshots/q06.png)

- **A.** $(1.8, 2.2)$
- **B.** $(0.6, 1.2)$
- **C.** $(2.0, 2.0)$
- **D.** $(0.8, 1.2)$

**Correct answer:** A

---

## MLT W8 #146 Q7 — Question 7 / 9 (1 mark) — Typed answer (numeric / short text)

Consider a binary classification dataset containing two features $f_1$ and $f_2$. The feature $f_1$ is categorical which can take three values and the feature $f_2$ is numerical that follows the Gaussian distribution. How many parameters must be estimated if we apply the naive Bayes algorithm to the same dataset? Assume that covariance is same for both the distributions $ f_2| \text{(class 0)}$ and $ f_2| \text{(class 1)}$.

![screenshot of Q7](screenshots/q07.png)


**Correct answer:** 8

---

## Shared context

The information below is common to Questions 8 to 9
A binary classification dataset has 1000 data points belonging to $\{0, 1\}^2$. A naive Bayes algorithm was run on the same dataset that results in the following estimate:

![image](images/5233681650155520.png)

## MLT W8 #146 Q8 — Question 8 / 9 (1 mark) — Typed answer (numeric / short text)

What is the estimated value of $P(f_2=0|y=1)$? Write your answer correct to two decimal places.

![screenshot of Q8](screenshots/q08.png)


**Correct answer:** range: 0.97 – 0.99

---

## MLT W8 #146 Q9 — Question 9 / 9 (1 mark) — Typed answer (numeric / short text)

What will be the predicted label for the data point $[0,1]$

![screenshot of Q9](screenshots/q09.png)


**Correct answer:** 0

---
