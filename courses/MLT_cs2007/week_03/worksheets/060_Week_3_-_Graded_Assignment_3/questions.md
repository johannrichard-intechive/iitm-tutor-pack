---
title: "Week 3 - Graded Assignment 3"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 3"
type: "Graded"
mode: "Graded"
deadline: "Oct 25, 2026 11:59 PM IST"
questions: 10
question_types: {"Single choice": 9, "Multiple choice (select all that apply)": 1}
answer_key: true
qid: "MLT W3 #060"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=79"
---

# Week 3 - Graded Assignment 3

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Type:** Graded · **Questions:** 10

**Answer key:** included (from the portal's Review page)

## MLT W3 #060 Q1 — Question 1 / 10 (1 mark) — Single choice

What would be the correct relationship among the following three quantities?:

(1) $\sum_{i=1}^{n}||x_i - \mu^t_{z_i^{t}} ||^2$,

(2) $\sum_{i=1}^{n}||x_i - \mu^{t}_{z_i^{t+1}} ||^2$ and

(3) $\sum_{i=1}^{n}||x_i - \mu^{t+1}_{z_i^{t+1}}||^2$

where $\mu^t_{z_i^{t}}$ and $\mu^{t+1}_{z_i^{t+1}}$ refer to means of cluster $z_i$ in iterations $t$ and $t+1$ respectively. And $\mu^t_{z_i^{t+1}}$ is the mean of the cluster $z_i$ where $x_i$ is going to move in the next (i. e., $(t+1)^{th}$) iteration.

![screenshot of Q1](screenshots/q01.png)

- **A.** (1) > (2) < (3)
- **B.** (1) < (2) < (3)
- **C.** (1) > (2) > (3)
- **D.** (1) < (2) > (3)

**Correct answer:** C

---

## MLT W3 #060 Q2 — Question 2 / 10 (1 mark) — Single choice

Consider that in an iteration $t$ of Lloyd's algorithm, the partition configuration ($P^t$) is $z^t_1, z^t_2, ..., z^t_n$ where each $z^t_i \in {1, 2, ..., k}$. Assume that the algorithm does not converge in iteration $t$, and hence some re-assignment happens, thus updating the partition configuration in the next iteration ($P^{t+1}$) to $z^{t+1}_1, z^{t+1}_2, ..., z^{t+1}_n$. How can we say that partition configuration $P^{t+1}$ is better than $P^t$?

![screenshot of Q2](screenshots/q02.png)

- **A.** The value of the objective function for $P^{t+1}$ should be more than that for $P^{t}$
- **B.** The value of the objective function for $P^{t+1}$ should be lesser than that for $P^{t}$
- **C.** The value of the objective function for $P^{t+1}$ and $P^{t}$ should be same.

**Correct answer:** B

---

## MLT W3 #060 Q3 — Question 3 / 10 (1 mark) — Multiple choice (select all that apply)

With respect to Lloyd’s algorithm, choose the correct statements:

![screenshot of Q3](screenshots/q03.png)

- **A.** At the end of k-means, the objective function settles in a local minima and reaching global minima may not be guaranteed.
- **B.** At the end of k-means, the objective function always settles in the global minima.
- **C.** The clusters produced by K-means are optimal.
- **D.** If the resources are limited and the data set is huge, it will be good to prefer K-means over K-means ++.
- **E.** In practice, k should be as large as possible.

**Correct answer:** A, D

---

## MLT W3 #060 Q4 — Question 4 / 10 (1 mark) — Single choice

Consider two cluster centres $\mu_1$ and $\mu_2$ corresponding to two clusters $C_1$ and $C_2$ as shown in the below image. Consider four half spaces represented by lines $l_1, l_2, l_3$ and $l_4$. Where would the data points falling in cluster $C_1$ lie?

![image](images/6339667504922624.png)

![screenshot of Q4](screenshots/q04.png)

- **A.** To the left of $l_1$
- **B.** Between $l_1$ and $l_2$
- **C.** Between $l_3$ and $l_4$
- **D.** To the left of $l_3$
- **E.** To the left of $l_2$

**Correct answer:** D

---

## MLT W3 #060 Q5 — Question 5 / 10 (1 mark) — Single choice

Which of the following best represents a valid voronoi diagram for K-means algorithm with K = 3? (The dots represent the cluster centres of respective clusters.)

![screenshot of Q5](screenshots/q05.png)

- **A.** ![image](images/5082794818535424.png)
- **B.** ![image](images/4526785196720128.png)
- **C.** ![image](images/4624236595380224.png)
- **D.** ![image](images/4670731696734208.png)

**Correct answer:** D

---

## MLT W3 #060 Q6 — Question 6 / 10 (1 mark) — Single choice

Consider the following data points:

![image](images/4520757981872128.png)

Assume that K-means is applied on this data with $k$ = 2. Which of the following are expected to be the clusters produced?

Note: Different colors represent different clusters.

![screenshot of Q6](screenshots/q06.png)

- **A.** ![image](images/5573163448532992.png)
- **B.** ![image](images/5599908545429504.png)

**Correct answer:** B

---

## MLT W3 #060 Q7 — Question 7 / 10 (1 mark) — Single choice

Assume that in the initialization step of k-means++, the squared distances from the closest mean for 10 points $x_1, x_2, ..., x_{10}$ are: 25, 67, 89, 24, 56, 78, 90, 85, 35, 95. Which point has the highest probability of getting chosen as the next mean and how much will that probability be?

![screenshot of Q7](screenshots/q07.png)

- **A.** $x_4$, 0.24
- **B.** $x_4$, 0.037
- **C.** $x_{10}$, 0.95
- **D.** $x_{10}$, 0.1475

**Correct answer:** D

---

## MLT W3 #060 Q8 — Question 8 / 10 (1 mark) — Single choice

Consider 7 data points $x_1, x_2, ..., x_7$: {(0, 4), (4, 0), (2, 2), (4, 4), (6, 6), (5, 5), (9, 9)}. Assume that we want to form 3 clusters from these points using K-Means algorithm. Assume that after first iteration, clusters $C1, C2, C3$ have the following data points:

$C1$: {(2,2), (4,4), (6,6)}

$C2$: {(0,4), (4,0)}

$C3$: {(5,5), (9,9)}

After second iteration, which of the clusters is the data point (2, 2) expected to move to?

![screenshot of Q8](screenshots/q08.png)

- **A.** $C_1$
- **B.** $C2$
- **C.** $C_3$
- **D.** Can’t say, it is not deterministic.

**Correct answer:** B

---

## MLT W3 #060 Q9 — Question 9 / 10 (1 mark) — Single choice

Which of the following statements are True?

K-means is sensitive to cluster center initializations.
Bad initialization can lead to poor convergence speed.
Bad initialization can lead to bad overall clustering.

![screenshot of Q9](screenshots/q09.png)

- **A.** 1 and 3
- **B.** 1 and 2
- **C.** 2 and 3
- **D.** 1, 2, and 3

**Correct answer:** D

---

## MLT W3 #060 Q10 — Question 10 / 10 (1 mark) — Single choice

If the data set has two features $x_1$ and $x_2$, which of the following are true for K means clustering with k = 3?

If $x_1$ and $x_2$ have a correlation of 1, the cluster centres will be in a straight line.
If $x_1$ and $x_2$ have a correlation of 0, the cluster centres will be in straight line.

![screenshot of Q10](screenshots/q10.png)

- **A.** 1
- **B.** 2
- **C.** None of these. Correlation does not affect cluster centres’ position.

**Correct answer:** A

---
