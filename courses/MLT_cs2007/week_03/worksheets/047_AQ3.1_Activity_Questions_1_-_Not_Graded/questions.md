---
title: "AQ3.1: Activity Questions 1 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 3"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 4
question_types: {"Single choice": 3, "Multiple choice (select all that apply)": 1}
answer_key: true
qid: "MLT W3 #047"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=66"
---

# AQ3.1: Activity Questions 1 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** included (from the portal's Review page)

## MLT W3 #047 Q1 — Question 1 / 4 (1 mark) — Single choice

How many configurations are possible for partitioning 100 data points into 10 clusters if these clusters are allowed to be empty?

![screenshot of Q1](screenshots/q01.png)

- **A.** $10^{100}$
- **B.** $100^{10}$
- **C.** $100*10$
- **D.** $100 \choose 10$

**Correct answer:** A

---

## MLT W3 #047 Q2 — Question 2 / 4 (1 mark) — Multiple choice (select all that apply)

A cluster will be good if:

![screenshot of Q2](screenshots/q02.png)

- **A.** The points in the cluster are far apart.
- **B.** The points in the cluster are close to the mean of the cluster.
- **C.** The points in the cluster are homogeneous.
- **D.** The points in the cluster are heterogeneous.

**Correct answer:** B, C

---

## MLT W3 #047 Q3 — Question 3 / 4 (1 mark) — Single choice

If $z_1, z_2, ..., z_n$ represent the clusters assigned to data points $x_1, x_2, ..., x_n$ respectively, then which of the following would represent the mean ($\mu_k$) of cluster $k$?

![screenshot of Q3](screenshots/q03.png)

- **A.** $\mu_k = \sum_{i=1}^k{z_i}$
- **B.** $\mu_k = \sum_{i=1}^k{x_i}$
- **C.** $\mu_k = \sum{x_i \mathbb{1}(z_i = k)} $
- **D.** $\mu_k = \dfrac{\sum{\mathbb{1}(z_i = k)}}{\sum{x_i \mathbb{1}(z_i = k)}} $
- **E.** $\mu_k = \dfrac{\sum{x_i \mathbb{1}(z_i = k)}}{\sum{\mathbb{1}(z_i = k)}} $

**Correct answer:** E

---

## MLT W3 #047 Q4 — Question 4 / 4 (1 mark) — Single choice

If $z_1, z_2, ..., z_n$ represent the clusters assigned to data points $x_1, x_2, ..., x_n$ respectively, and $\mu_k$ represents the mean of cluster $k$, then which of the following would be a good measure for ‘goodness’ of partitions?

![screenshot of Q4](screenshots/q04.png)

- **A.** $ \min\limits_{{z_1, z_2, ..., z_n}} \sum_i^n{||x_i - \mu_{i}||^2}$
- **B.** $ \min\limits_{{z_1, z_2, ..., z_n}} \sum_i^n{||x_i - z_i||^2}$
- **C.** $ \min\limits_{z_1, z_2, ..., z_n} \sum_i^n{||x_i - \mu_{z_i}||^2}$

**Correct answer:** C

---
