---
title: "Week 6 - Programming Assignment 6"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 6"
type: "Programming"
mode: "Graded"
deadline: "Nov 18, 2026 11:59 PM IST"
questions: 11
question_types: {"Typed answer (numeric / short text)": 9, "Single choice": 2}
answer_key: true
qid: "MLT W6 #117"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=139"
---

# Week 6 - Programming Assignment 6

**Course:** Sep 2026 - MLT · **Week:** Week 6 · **Type:** Programming · **Questions:** 11

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 11
Link for Colab: https://drive.google.com/file/d/14WSkQAFKLqagcuhxmeMMHihRxNj7rObj/view?usp=sharing

## MLT W6 #117 Q1 — Question 1 / 11 (1 mark) — Typed answer (numeric / short text)

How many samples are there in the dataset?

![screenshot of Q1](screenshots/q01.png)


**Correct answer:** 442

---

## MLT W6 #117 Q2 — Question 2 / 11 (1 mark) — Typed answer (numeric / short text)

How many features are there in the dataset?

![screenshot of Q2](screenshots/q02.png)


**Correct answer:** 10

---

## MLT W6 #117 Q3 — Question 3 / 11 (1 mark) — Typed answer (numeric / short text)

Write a function shuffle_data(X, y) that returns the shuffled $X and y. Note that it should shuffle the data pairs (x_i, y_i). What will be the mean of the first 5 values in y?$

![screenshot of Q3](screenshots/q03.png)


**Correct answer:** range: 180 – 181

---

## MLT W6 #117 Q4 — Question 4 / 11 (1 mark) — Typed answer (numeric / short text)

Write a function `train_test_split(X, y, test_size)` that divides the data (X, y) into $X_{train}$, $X_{test}$, $y_{train}$, $y_{test}$ respectively as per test_size which should be a value between 0 and 1.

That is, if test_size = $t$, then `int(t*n)` data points should go to test and the remaining data points should go to train.
$X_{train}$, $X_{test}$, $y_{train}$, $y_{test}$ should be returned by the function.

Set the test_size to be 0.25 and output the sum of all y values settling in $y_{test}$.

![screenshot of Q4](screenshots/q04.png)


**Correct answer:** 16960

---

## MLT W6 #117 Q5 — Question 5 / 11 (1 mark) — Single choice

What are the shapes of $X_{train}$, $X_{test}$, $y_{train}$, $y_{test}$ respectively?

![screenshot of Q5](screenshots/q05.png)

- **A.** (75, 10), (25, 10), (75,), (25,)
- **B.** (332,), (110,), (332, 10), (110, 10)
- **C.** (332, 10), (110, 10), (332,), (110,)
- **D.** (75,), (25,), (75, 10), (25, 10)

**Correct answer:** C

---

## MLT W6 #117 Q6 — Question 6 / 11 (1 mark) — Single choice

Add a dummy feature, i.e., a column containing all 1's (as the first column) in $X_{train}$ and $X_{test}$.

Take the transpose of both $X_{train}$ and $X_{test}$.

What are the shapes of $X_{train}$ and $X_{test}$?

![screenshot of Q6](screenshots/q06.png)

- **A.** (11, 110), (11, 332)
- **B.** (11, 332), (11, 110)
- **C.** (110, 11), (332, 11)
- **D.** (332, 11), (110, 11)

**Correct answer:** B

---

## MLT W6 #117 Q7 — Question 7 / 11 (1 mark) — Typed answer (numeric / short text)

Write a function `compute_weights(X, y)` that uses the closed form formula of linear regression and returns a weight vector.

Call this function by passing $X_{train}$ and $y_{train}$

. As the dummy feature was added as the first column, the first value in the weight vector will be the intercept.

What is its value (rounded to one decimal place)?

![screenshot of Q7](screenshots/q07.png)


**Correct answer:** range: 149 – 152

---

## MLT W6 #117 Q8 — Question 8 / 11 (1 mark) — Typed answer (numeric / short text)

Write a function MSE(X, y, w) that returns the mean squared error for the given X, y as per w values.
Using this function, compute the train error and test error.
Note: Here y is the true y for X.
Compute both train and test error.
What is the value of test error?

![screenshot of Q8](screenshots/q08.png)


**Correct answer:** range: 2740 – 2750

---

## MLT W6 #117 Q9 — Question 9 / 11 (1 mark) — Typed answer (numeric / short text)

Write a function `compute_weights_ridge(X, y)` that uses the closed form formula of Ridge regression and returns a weight vector.

Call this function by passing `X_train`, `y_train` and 0.3 as the value of regularization strength.

Find the sum of values in the weight vector obtained. How much reduction in total sum of weights is achieved with respect to the the weight vector obtained from 'plain' linear regression (without regularization) computed earlier.

![screenshot of Q9](screenshots/q09.png)


**Correct answer:** range: 676 – 681

---

## MLT W6 #117 Q10 — Question 10 / 11 (1 mark) — Typed answer (numeric / short text)

Compute the train error and test error. What is their absolute difference?

![screenshot of Q10](screenshots/q10.png)


**Correct answer:** range: 98 – 101

---

## MLT W6 #117 Q11 — Question 11 / 11 (1 mark) — Typed answer (numeric / short text)

Use 10 different values between 0 and 5 as the regularization strength and keep a record of the weight vectors obtained for each. Further, calculate the sum of weights for each weight vector. Plot these sums of weights (on y-axis) with respect to the regularization strength (on x-axis) and observe the reduction in (sum of) weights.

![screenshot of Q11](screenshots/q11.png)


**Correct answer:** 0

---
