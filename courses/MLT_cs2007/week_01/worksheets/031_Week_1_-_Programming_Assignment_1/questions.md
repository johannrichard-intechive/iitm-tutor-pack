---
title: "Week 1 - Programming Assignment 1"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 1"
type: "Programming"
mode: "Graded"
deadline: "Oct 11, 2026 11:59 PM IST"
questions: 9
question_types: {"Typed answer (numeric / short text)": 9}
answer_key: true
qid: "MLT W1 #031"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=48"
---

# Week 1 - Programming Assignment 1

**Course:** Sep 2026 - MLT · **Week:** Week 1 · **Type:** Programming · **Questions:** 9

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 9
This assignment will be considered for the Bonus marks. Please check the grading document for more details.

Instructions:

(0) This assignment will not be considered for grading.

(1) Google colab for this assignment: link

(2) Click on "Copy to Drive", the button that appears just below the taskbar, to make a copy of this notebook in your drive. If you continue working with this notebook, changes will not be saved.

(3) For questions that involve plotting, just enter 0 as the answer in the portal.

(4) For numerical questions, there are two parts. The first part expects you to compute some quantity, say a parameter of a machine learning model. The second part will require you to convert this quantity (if it is not a scalar) into a scalar so that it can be entered as the answer on the portal to the corresponding NAT question.

## MLT W1 #031 Q1 — Question 1 / 9 (1 mark) — Typed answer (numeric / short text)

How many samples does the dataset have?

![screenshot of Q1](screenshots/q01.png)


**Correct answer:** 100

---

## MLT W1 #031 Q2 — Question 2 / 9 (1 mark) — Typed answer (numeric / short text)

How many features does the dataset have?

![screenshot of Q2](screenshots/q02.png)


**Correct answer:** 784

---

## MLT W1 #031 Q3 — Question 3 / 9 (1 mark) — Typed answer (numeric / short text)

Each sample corresponds to an image of dimension $28 \times 28$. Visualize one of these images using the matplotlib library.

You need to know how to reshape a feature vector. Refer to week-0 content for the same.
You can refer to the following document for plotting NumPy arrays as images using matplotlib.

![screenshot of Q3](screenshots/q03.png)


**Correct answer:** 0

---

## MLT W1 #031 Q4 — Question 4 / 9 (1 mark) — Typed answer (numeric / short text)

Center the the dataset $\mathbf{X}$ around its mean. Call this centered dataset $\mathbf{X}^{\prime}$.

Conversion

Enter the following quantity as your answer correct to two decimal places:

$\cfrac{1}{n \cdot d} \sqrt{\sum \limits_{i = 1}^{n} \sum \limits_{j = 1}^{d} (X_{ij}^{\prime})^2}$

![screenshot of Q4](screenshots/q04.png)


**Correct answer:** range: 0.22 – 0.24

---

## MLT W1 #031 Q5 — Question 5 / 9 (1 mark) — Typed answer (numeric / short text)

Compute the covariance matrix $\mathbf{C}$ of the centered dataset.

Conversion

Enter the following quantity as your answer correct to two decimal places:

$\cfrac{1}{d^2} \sqrt{\sum \limits_{i = 1}^{d} \sum \limits_{j = 1}^{d} C_{ij}^2}$

![screenshot of Q5](screenshots/q05.png)


**Correct answer:** range: 1.35 – 1.37

---

## MLT W1 #031 Q6 — Question 6 / 9 (1 mark) — Typed answer (numeric / short text)

Compute the first and second principal components of the dataset, $\mathbf{w}_1$ and $\mathbf{w}_2$.

Conversion

Compute:

$\mathbf{w} = \mathbf{w}_1 + \mathbf{w}_2$

Enter the following quantity as your answer correct to two decimal places:

$\left| \sum \limits_{i = 1}^{d} w_i \right|$

![screenshot of Q6](screenshots/q06.png)


**Correct answer:** range: 1.04 – 1.06

---

## MLT W1 #031 Q7 — Question 7 / 9 (1 mark) — Typed answer (numeric / short text)

Visualize the first principal component as an image.

![screenshot of Q7](screenshots/q07.png)


**Correct answer:** 0

---

## MLT W1 #031 Q8 — Question 8 / 9 (1 mark) — Typed answer (numeric / short text)

Find the smallest value of $k$ for which the first $k$ principal components capture at least $95\%$ of the variance in the data.

![screenshot of Q8](screenshots/q08.png)


**Correct answer:** 53

---

## MLT W1 #031 Q9 — Question 9 / 9 (1 mark) — Typed answer (numeric / short text)

Given a test_image, visualize the proxies by reconstructing it using the top $k$ principal components. Consider four values of $k$; values of $k$ for which the top-$k$ principal components explain:

(1) 20% of the variance
(2) 50% of the variance
(3) 80% of the variance
(4) 95% of the variance

![screenshot of Q9](screenshots/q09.png)


**Correct answer:** 0

---
