---
title: "Week 3 - Programming Assignment 3"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 3"
type: "Programming"
mode: "Graded"
deadline: "Oct 25, 2026 11:59 PM IST"
questions: 6
question_types: {"Typed answer (numeric / short text)": 6}
answer_key: true
qid: "MLT W3 #061"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=80"
---

# Week 3 - Programming Assignment 3

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Type:** Programming · **Questions:** 6

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 6
This assignment will be considered for the Bonus marks. Please check the grading document for more details.

Instructions:

(0) This assignment will not be considered for grading.

(1) Google colab for this assignment: link

(2) Click on "Copy to Drive", the button that appears just below the taskbar, to make a copy of this notebook in your drive. If you continue working with this notebook, changes will not be saved.

(3) For questions that involve plotting, just enter 0 as the answer in the portal.

(4) For numerical questions, there are two parts. The first part expects you to compute some quantity, say a parameter of a machine learning model. The second part will require you to convert this quantity (if it is not a scalar) into a scalar so that it can be entered as the answer on the portal to the corresponding NAT question.

## MLT W3 #061 Q1 — Question 1 / 6 (1 mark) — Typed answer (numeric / short text)

How many samples are there in the dataset?

![screenshot of Q1](screenshots/q01.png)


**Correct answer:** 1998

---

## MLT W3 #061 Q2 — Question 2 / 6 (1 mark) — Typed answer (numeric / short text)

How many features are there in the dataset?

![screenshot of Q2](screenshots/q02.png)


**Correct answer:** 2

---

## MLT W3 #061 Q3 — Question 3 / 6 (1 mark) — Typed answer (numeric / short text)

Plot the dataset using matplotlib.

![screenshot of Q3](screenshots/q03.png)


**Correct answer:** 0

---

## MLT W3 #061 Q4 — Question 4 / 6 (1 mark) — Typed answer (numeric / short text)

Instructions

 Assume k = 3. Take the data points with indices 200, 800 and 1200 in X to be the initial cluster centers

Write a function `assign_clusters(X, k, cluster_centers)` that assigns a cluster to each data point as per their distance from each cluster centre and returns a vector `z`, where $z[i] \in \{0, 1, 2\}$.

What is the mean of the values in vector `z`? Provide the answer correct up to three decimal places.

![screenshot of Q4](screenshots/q04.png)


**Correct answer:** range: 0.65 – 0.75

---

## MLT W3 #061 Q5 — Question 5 / 6 (1 mark) — Typed answer (numeric / short text)

Plot the data points, with different color for different clusters.

![screenshot of Q5](screenshots/q05.png)


**Correct answer:** 0

---

## MLT W3 #061 Q6 — Question 6 / 6 (1 mark) — Typed answer (numeric / short text)

Write a function `compute_cluster_centers(X, z, k)` that computes the clusters' centers as per `z` and returns `k` new cluster centers.

What is the mean of the three cluster centers? Provide the $x_1$ and $y_1$ component. Provide both components correct up to three decimal places

![screenshot of Q6](screenshots/q06.png)


**Correct answer:** range: -3 – -2 1 mark Expected range: -0.25 – -0.15 1 mark

---
