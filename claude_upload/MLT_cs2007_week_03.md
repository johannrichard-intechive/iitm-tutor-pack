# Sep 2026 - MLT — Week 03

Images are referenced by path inside the pack; upload the week's images or screenshots alongside this file if a question depends on a figure.

# Lessons

# 3.1 Introduction to Clustering

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=65

**Video:** https://www.youtube.com/watch?v=A3UNtCuMm7Y

Objectives

Objectives not available for this lesson

Video Transcript
Auto-scroll
English

Transcript not available for the selected language.


# 3.2 K-means Clustering (Lloyd's algorithm)

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=67

**Video:** https://www.youtube.com/watch?v=QrXQ5cMzphA

Objectives

Objectives not available for this lesson

Video Transcript
Auto-scroll
English

Transcript not available for the selected language.


# 3.3 Convergence of K-means algorithm

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=69

**Video:** https://www.youtube.com/watch?v=5geXmawaImk

Objectives

Objectives not available for this lesson

Video Transcript
Auto-scroll
English

Transcript not available for the selected language.


# 3.4 Nature of clusters produced by K-means

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=71

**Video:** https://www.youtube.com/watch?v=EY03QHaaSBY

Objectives

Objectives not available for this lesson

Video Transcript
Auto-scroll
English

Transcript not available for the selected language.


# 3.5 Initialization of centroids, K-means++

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=73

**Video:** https://www.youtube.com/watch?v=Cbrdtxq6bdk

Objectives

Objectives not available for this lesson

Video Transcript
Auto-scroll
English

Transcript not available for the selected language.


# 3.6 Choice of K

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=75

**Video:** https://www.youtube.com/watch?v=4-ycWgdMXD4

Objectives

Objectives not available for this lesson

Video Transcript
Auto-scroll
English

Transcript not available for the selected language.


# Tutorial Session - Week 3

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=77

**Video:** https://www.youtube.com/watch?v=_4mnXtczNoc

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# Worksheets


# AQ3.1: Activity Questions 1 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** included (from the portal's Review page)

## MLT W3 #047 Q1 — Question 1 / 4 (1 mark) — Single choice

How many configurations are possible for partitioning 100 data points into 10 clusters if these clusters are allowed to be empty?

![screenshot of Q1](courses/MLT_cs2007/week_03/worksheets/047_AQ3.1_Activity_Questions_1_-_Not_Graded/screenshots/q01.png)

- **A.** $10^{100}$
- **B.** $100^{10}$
- **C.** $100*10$
- **D.** $100 \choose 10$

**Correct answer:** A

---

## MLT W3 #047 Q2 — Question 2 / 4 (1 mark) — Multiple choice (select all that apply)

A cluster will be good if:

![screenshot of Q2](courses/MLT_cs2007/week_03/worksheets/047_AQ3.1_Activity_Questions_1_-_Not_Graded/screenshots/q02.png)

- **A.** The points in the cluster are far apart.
- **B.** The points in the cluster are close to the mean of the cluster.
- **C.** The points in the cluster are homogeneous.
- **D.** The points in the cluster are heterogeneous.

**Correct answer:** B, C

---

## MLT W3 #047 Q3 — Question 3 / 4 (1 mark) — Single choice

If $z_1, z_2, ..., z_n$ represent the clusters assigned to data points $x_1, x_2, ..., x_n$ respectively, then which of the following would represent the mean ($\mu_k$) of cluster $k$?

![screenshot of Q3](courses/MLT_cs2007/week_03/worksheets/047_AQ3.1_Activity_Questions_1_-_Not_Graded/screenshots/q03.png)

- **A.** $\mu_k = \sum_{i=1}^k{z_i}$
- **B.** $\mu_k = \sum_{i=1}^k{x_i}$
- **C.** $\mu_k = \sum{x_i \mathbb{1}(z_i = k)} $
- **D.** $\mu_k = \dfrac{\sum{\mathbb{1}(z_i = k)}}{\sum{x_i \mathbb{1}(z_i = k)}} $
- **E.** $\mu_k = \dfrac{\sum{x_i \mathbb{1}(z_i = k)}}{\sum{\mathbb{1}(z_i = k)}} $

**Correct answer:** E

---

## MLT W3 #047 Q4 — Question 4 / 4 (1 mark) — Single choice

If $z_1, z_2, ..., z_n$ represent the clusters assigned to data points $x_1, x_2, ..., x_n$ respectively, and $\mu_k$ represents the mean of cluster $k$, then which of the following would be a good measure for ‘goodness’ of partitions?

![screenshot of Q4](courses/MLT_cs2007/week_03/worksheets/047_AQ3.1_Activity_Questions_1_-_Not_Graded/screenshots/q04.png)

- **A.** $ \min\limits_{{z_1, z_2, ..., z_n}} \sum_i^n{||x_i - \mu_{i}||^2}$
- **B.** $ \min\limits_{{z_1, z_2, ..., z_n}} \sum_i^n{||x_i - z_i||^2}$
- **C.** $ \min\limits_{z_1, z_2, ..., z_n} \sum_i^n{||x_i - \mu_{z_i}||^2}$

**Correct answer:** C

---



# AQ3.2: Activity Questions 2 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** included (from the portal's Review page)

## MLT W3 #049 Q1 — Question 1 / 4 (1 mark) — Single choice

Does k-means always converge?

![screenshot of Q1](courses/MLT_cs2007/week_03/worksheets/049_AQ3.2_Activity_Questions_2_-_Not_Graded/screenshots/q01.png)

- **A.** Yes
- **B.** No

**Correct answer:** A

---

## MLT W3 #049 Q2 — Question 2 / 4 (1 mark) — Single choice

The solution produced by k-means algorithm is always optimal.

![screenshot of Q2](courses/MLT_cs2007/week_03/worksheets/049_AQ3.2_Activity_Questions_2_-_Not_Graded/screenshots/q02.png)

- **A.** True
- **B.** False

**Correct answer:** B

---

## MLT W3 #049 Q3 — Question 3 / 4 (1 mark) — Multiple choice (select all that apply)

Which of the following is/are True?

![screenshot of Q3](courses/MLT_cs2007/week_03/worksheets/049_AQ3.2_Activity_Questions_2_-_Not_Graded/screenshots/q03.png)

- **A.** K-means algorithm automatically determines the optimal value of K.
- **B.** K-means algorithm can not automatically determine the value of K. It has to be provided as an input parameter.
- **C.** Finding optimal clusters is an NP-hard problem.
- **D.** K-means helps us find a solution to an NP-hard problem.

**Correct answer:** B, C

---

## MLT W3 #049 Q4 — Question 4 / 4 (1 mark) — Single choice

If in an iteration $t$, the distance of a data point ($x_i$) from the mean of its currently assigned cluster ($z^{t}_i$) is the least as compared to its distance from the means of the other clusters, we do not change the cluster assigned to this data point ($x_i$) in this iteration.

In this context, which of the following is true?

![screenshot of Q4](courses/MLT_cs2007/week_03/worksheets/049_AQ3.2_Activity_Questions_2_-_Not_Graded/screenshots/q04.png)

- **A.** This implies that $z^t_i$ will be the final cluster assigned to $x_i$ and it's cluster will never change in any subsequent iteration.
- **B.** The cluster assigned to $x_i$ may change in some of the subsequent iteration(s).

**Correct answer:** B

---



# AQ3.3: Activity Questions 3 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W3 #051 Q1 — Question 1 / 4 (1 mark) — Single choice

Consider a bunch of points $x_1, x_2, ..., x_l \in \mathbb{R}^d$. Which of the following would represent a point $v$ whose sum of squared distances from the points $x_1, x_2, ..., x_l$ is the minimum?

![screenshot of Q1](courses/MLT_cs2007/week_03/worksheets/051_AQ3.3_Activity_Questions_3_-_Not_Graded/screenshots/q01.png)

- **A.** $v = \sum_{i=1}^{l}{x_i}$
- **B.** $v = \dfrac{1}{l}\sum_{i=1}^{l}{x_i^2}$
- **C.** $v = \sum_{i=1}^{l}{x_i^2}$
- **D.** $v = \dfrac{1}{l}\sum_{i=1}^{l}{x_i}$

---

## MLT W3 #051 Q2 — Question 2 / 4 (1 mark) — Single choice

For data points $x_1, x_2, ..., x_n$, partition configuration $z_1, z_2, ..., z_n$ and mean of the $k^{th}$ cluster $\mu_k$ , which of the following represents the objective function of Lloyd's algorithm?

![screenshot of Q2](courses/MLT_cs2007/week_03/worksheets/051_AQ3.3_Activity_Questions_3_-_Not_Graded/screenshots/q02.png)

- **A.** $\max \sum_{i=1}^{n}||x_i - \mu_{z_i} ||^2$
- **B.** $\min \sum_{i=1}^{n}||x_i - \mu_{z_i} ||^2$
- **C.** $\max \sum_{i=1}^{n}||x_i - \mu_{k} ||^2$
- **D.** $\min \sum_{i=1}^{n}||x_i - \mu_{k} ||^2$

---

## MLT W3 #051 Q3 — Question 3 / 4 (1 mark) — Single choice

It the value of objective function strictly reduces, it indicates that,

![screenshot of Q3](courses/MLT_cs2007/week_03/worksheets/051_AQ3.3_Activity_Questions_3_-_Not_Graded/screenshots/q03.png)

- **A.** The partitions can not repeat.
- **B.** The partitions may repeat.

---

## MLT W3 #051 Q4 — Question 4 / 4 (1 mark) — Single choice

Choose the correct statement.

![screenshot of Q4](courses/MLT_cs2007/week_03/worksheets/051_AQ3.3_Activity_Questions_3_-_Not_Graded/screenshots/q04.png)

- **A.** There are only a finite number of partition configurations.
- **B.** There are an infinite number of partition configurations.

---



# AQ3.4: Activity Questions 4 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W3 #053 Q1 — Question 1 / 4 (1 mark) — Single choice

If $\mu_1$ and $\mu_2$ are means of two clusters $c_1$ and $c_2$ in k-means, then for all the data points settling in $c_1$,

![screenshot of Q1](courses/MLT_cs2007/week_03/worksheets/053_AQ3.4_Activity_Questions_4_-_Not_Graded/screenshots/q01.png)

- **A.** The means $\mu_1$ and $\mu_2$ are equidistant.
- **B.** The mean $\mu_2$ is closer than $\mu_1$
- **C.** The mean $\mu_1$ is closer than $\mu_2$
- **D.** Insufficient Information.

---

## MLT W3 #053 Q2 — Question 2 / 4 (1 mark) — Single choice

For every cluster, it’s Voronoi region will be formed from intersection of $k-1$ half spaces if $k$ is the total number of clusters.

![screenshot of Q2](courses/MLT_cs2007/week_03/worksheets/053_AQ3.4_Activity_Questions_4_-_Not_Graded/screenshots/q02.png)

- **A.** True
- **B.** False

---

## MLT W3 #053 Q3 — Question 3 / 4 (1 mark) — Multiple choice (select all that apply)

Choose the correct statement(s).

![screenshot of Q3](courses/MLT_cs2007/week_03/worksheets/053_AQ3.4_Activity_Questions_4_-_Not_Graded/screenshots/q03.png)

- **A.** K-means can efficiently cluster data points that are not linearly separable.
- **B.** K-means can not efficiently cluster data points that are not linearly separable.
- **C.** Kernel K-means is used to cluster data points that are not linearly separable.

---

## MLT W3 #053 Q4 — Question 4 / 4 (1 mark) — Single choice

Which of the following is true with respect to optimality of clusters?

![screenshot of Q4](courses/MLT_cs2007/week_03/worksheets/053_AQ3.4_Activity_Questions_4_-_Not_Graded/screenshots/q04.png)

- **A.** K-means may not guarantee obtaining the optimal clusters, but there are other techniques that guarantee optimal clusters.
- **B.** Getting optimal clusters is an NP-hard problem, so no technique exists that can guarantee optimal clusters

---



# AQ3.5: Activity Questions 5 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W3 #055 Q1 — Question 1 / 4 (1 mark) — Single choice

To obtain good clusters, how should the initial means of clusters be?

![screenshot of Q1](courses/MLT_cs2007/week_03/worksheets/055_AQ3.5_Activity_Questions_5_-_Not_Graded/screenshots/q01.png)

- **A.** Means should be as far apart as possible.
- **B.** Means should be as close to each other as possible.
- **C.** A random placement of means is the best placement.

---

## MLT W3 #055 Q2 — Question 2 / 4 (1 mark) — Multiple choice (select all that apply)

K-means++ initializes the clusters’ means

![screenshot of Q2](courses/MLT_cs2007/week_03/worksheets/055_AQ3.5_Activity_Questions_5_-_Not_Graded/screenshots/q02.png)

- **A.** Randomly (Uniformly at random)
- **B.** Deterministically.
- **C.** Probabilistically, by assigning a different probability to each data point.
- **D.** In an iterative fashion

---

## MLT W3 #055 Q3 — Question 3 / 4 (1 mark) — Single choice

During different iterations of the initialization step, k-means++ assigns highest probabiliity to those points to be chosen as clusters’ means for which

![screenshot of Q3](courses/MLT_cs2007/week_03/worksheets/055_AQ3.5_Activity_Questions_5_-_Not_Graded/screenshots/q03.png)

- **A.** The closest cluster mean (of already chosen clusters) is the farthest.
- **B.** The farthest cluster mean (of already chosen clusters) is the closest.

---

## MLT W3 #055 Q4 — Question 4 / 4 (1 mark) — Single choice

Due to a smart initialization of cluster means, K-means++ is able to produce optimal clusters.

![screenshot of Q4](courses/MLT_cs2007/week_03/worksheets/055_AQ3.5_Activity_Questions_5_-_Not_Graded/screenshots/q04.png)

- **A.** True
- **B.** False

---



# AQ3.6: Activity Questions 6 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W3 #057 Q1 — Question 1 / 4 (1 mark) — Single choice

K-means algorithm automatically determines the value of K as per the given data.

![screenshot of Q1](courses/MLT_cs2007/week_03/worksheets/057_AQ3.6_Activity_Questions_6_-_Not_Graded/screenshots/q01.png)

- **A.** True
- **B.** False

---

## MLT W3 #057 Q2 — Question 2 / 4 (1 mark) — Single choice

Which of the following is correct with respect to the value of k?

![screenshot of Q2](courses/MLT_cs2007/week_03/worksheets/057_AQ3.6_Activity_Questions_6_-_Not_Graded/screenshots/q02.png)

- **A.** The value of K should be as large as possible.
- **B.** The value of k should be as small as possible.
- **C.** The value of k should neither be very small nor very large.

---

## MLT W3 #057 Q3 — Question 3 / 4 (1 mark) — Single choice

If obj represents the value of objective function and P represnts penalty, then the best value of k will be that for which

![screenshot of Q3](courses/MLT_cs2007/week_03/worksheets/057_AQ3.6_Activity_Questions_6_-_Not_Graded/screenshots/q03.png)

- **A.** (obj*P) is minimum.
- **B.** (obj+P) is minimum.
- **C.** (obj-P) is minimum.
- **D.** (obj/P) is minimum.

---

## MLT W3 #057 Q4 — Question 4 / 4 (1 mark) — Multiple choice (select all that apply)

Which of the following techniques help(s) in fixing a suitable value of penalty?

![screenshot of Q4](courses/MLT_cs2007/week_03/worksheets/057_AQ3.6_Activity_Questions_6_-_Not_Graded/screenshots/q04.png)

- **A.** Elbow method
- **B.** Akaike Information Criterion
- **C.** Bayesian Information Criterion

---



# Practice assignment 3 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 3 · **Type:** Practice · **Questions:** 10

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W3 #059 Q1 — Question 1 / 10 (1 mark) — Single choice

Which of the following sequences is correct for K-Means algorithm?

Assign each data point to the nearest cluster centres.

Re-assign each point to nearest cluster centres.

Assign cluster centres randomly.

Re-compute cluster centres.

Specify the number of clusters.

![screenshot of Q1](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/screenshots/q01.png)

- **A.** 3, 5, 1, 4, 2
- **B.** 5, 3, 1, 2, 4
- **C.** 5, 3, 1, 4, 2
- **D.** 3, 5, 2, 4, 1
- **E.** None of these

---

## MLT W3 #059 Q2 — Question 2 / 10 (1 mark) — Single choice

If $F(z^{t}_1, z^{t}_2, ..., z^{t}_n)$ represents the value of objective function in iteration $t$ of Lloyd’s algorithm, then which of the following is true?

![screenshot of Q2](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/screenshots/q02.png)

- **A.** $F(z^{t+1}_1, z^{t+1}_2, ..., z^{t+1}_n) > F(z^{t}_1, z^{t}_2, ..., z^{t}_n)$
- **B.** $F(z^{t+1}_1, z^{t+1}_2, ..., z^{t+1}_n) < F(z^{t}_1, z^{t}_2, ..., z^{t}_n)$
- **C.** $F(z^{t+1}_1, z^{t+1}_2, ..., z^{t+1}_n) = F(z^{t}_1, z^{t}_2, ..., z^{t}_n)$

---

## MLT W3 #059 Q3 — Question 3 / 10 (1 mark) — Single choice

If $\mu_1$ and $\mu_2$ are means of two clusters in k-means, then the boundary between the two clusters will be

![screenshot of Q3](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/screenshots/q03.png)

- **A.** Perpendicular to the line joining $\mu_1$ and $\mu_2$ and at the point $\dfrac{(\mu_1 + \mu_2)^2}{2}$
- **B.** Parallel to the line joining $\mu_1$ and $\mu_2$ and at the point $\dfrac{(\mu_1 + \mu_2)^2}{2}$
- **C.** Perpendicular to the line joining $\mu_1$ and $\mu_2$ and at the point $\dfrac{\mu_1 + \mu_2}{2}$
- **D.** Parallel to the line joining $\mu_1$ and $\mu_2$ and at the point $\dfrac{\mu_1 + \mu_2}{2}$

---

## MLT W3 #059 Q4 — Question 4 / 10 (1 mark) — Single choice

Consider the following data points:

![image](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/images/5435744896155648.png)

Assume K-means is run on these points with k = 2. Which of the following are expected to be the clusters formed out of K-means?

![screenshot of Q4](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/screenshots/q04.png)

- **A.** a)

![image](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/images/6188629846130688.png)
- **B.** b)

![image](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/images/6115699825049600.png)
- **C.** c) Depends on cluster center initializations and the distance between the two lines.

---

## MLT W3 #059 Q5 — Question 5 / 10 (1 mark) — Single choice

In the initalization step of k-means++, the squared distances from the closest mean for 5 points $x_1, x_2, x_3, x_4, x_{5} $ are: 25, 67, 89, 24, 56. In this context, which of the following is true?

![screenshot of Q5](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/screenshots/q05.png)

- **A.** Any point out of of $x_1, x_2, x_3, x_4, x_5$ may be chosen uniformly at random as next mean.
- **B.** Certainly $x_3$ will be chosen as its distance from closest mean is largest.
- **C.** $x_3$ will be chosen with the highest probability, but we are not sure whether this point will definitely be chosen.

---

## MLT W3 #059 Q6 — Question 6 / 10 (1 mark) — Multiple choice (select all that apply)

With respect to Lloyd’s algorithm, choose the correct statements:

![screenshot of Q6](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/screenshots/q06.png)

- **A.** The partition configurations can not repeat themselves.
- **B.** After doing the reassignments, we might get the same partition configuration again.
- **C.** Objective function after making the re-assignments strictly reduces.
- **D.** Objective function after making the re-assignments may increase.
- **E.** Change of value of objective function indicates that the partition configuration has changed.
- **F.** For partitioning $n$ data points across $k$ partitions, Lloyd's algorithm takes $k^n$ iterations to converge.

---

## MLT W3 #059 Q7 — Question 7 / 10 (1 mark) — Single choice

For 1000 data points, out of $k$ = 1, 10 and 100, which value of $k$ is likely to result in the maximum value of the objective function?

![screenshot of Q7](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/screenshots/q07.png)

- **A.** 1
- **B.** 10
- **C.** 100
- **D.** Insufficient information. Depends on data.

---

## MLT W3 #059 Q8 — Question 8 / 10 (1 mark) — Single choice

For 100 data points, if k = 100, what will be the value of the objective function?

![screenshot of Q8](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/screenshots/q08.png)

- **A.** 100
- **B.** 0
- **C.** 100*100

---

## MLT W3 #059 Q9 — Question 9 / 10 (1 mark) — Multiple choice (select all that apply)

Choose the correct statements:

![screenshot of Q9](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/screenshots/q09.png)

- **A.** In k-means algorithm, all cluster initializations lead to the same result.
- **B.** One initialization might get stuck in local minima, while another may lead to global minima.
- **C.** One initialization may converge while another may not.
- **D.** The initialization of cluster centres may affect the number of iterations K-means takes to converge.

---

## MLT W3 #059 Q10 — Question 10 / 10 (1 mark) — Single choice

Outliers are data points that deviate significantly from the rest of data points. Knowing the way Lloyd’s algorithm works, do you think it is sensitive to outliers?

![screenshot of Q10](courses/MLT_cs2007/week_03/worksheets/059_Practice_assignment_3_-_Not_Graded/screenshots/q10.png)

- **A.** Yes
- **B.** No,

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

![screenshot of Q1](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/screenshots/q01.png)

- **A.** (1) > (2) < (3)
- **B.** (1) < (2) < (3)
- **C.** (1) > (2) > (3)
- **D.** (1) < (2) > (3)

**Correct answer:** C

---

## MLT W3 #060 Q2 — Question 2 / 10 (1 mark) — Single choice

Consider that in an iteration $t$ of Lloyd's algorithm, the partition configuration ($P^t$) is $z^t_1, z^t_2, ..., z^t_n$ where each $z^t_i \in {1, 2, ..., k}$. Assume that the algorithm does not converge in iteration $t$, and hence some re-assignment happens, thus updating the partition configuration in the next iteration ($P^{t+1}$) to $z^{t+1}_1, z^{t+1}_2, ..., z^{t+1}_n$. How can we say that partition configuration $P^{t+1}$ is better than $P^t$?

![screenshot of Q2](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/screenshots/q02.png)

- **A.** The value of the objective function for $P^{t+1}$ should be more than that for $P^{t}$
- **B.** The value of the objective function for $P^{t+1}$ should be lesser than that for $P^{t}$
- **C.** The value of the objective function for $P^{t+1}$ and $P^{t}$ should be same.

**Correct answer:** B

---

## MLT W3 #060 Q3 — Question 3 / 10 (1 mark) — Multiple choice (select all that apply)

With respect to Lloyd’s algorithm, choose the correct statements:

![screenshot of Q3](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/screenshots/q03.png)

- **A.** At the end of k-means, the objective function settles in a local minima and reaching global minima may not be guaranteed.
- **B.** At the end of k-means, the objective function always settles in the global minima.
- **C.** The clusters produced by K-means are optimal.
- **D.** If the resources are limited and the data set is huge, it will be good to prefer K-means over K-means ++.
- **E.** In practice, k should be as large as possible.

**Correct answer:** A, D

---

## MLT W3 #060 Q4 — Question 4 / 10 (1 mark) — Single choice

Consider two cluster centres $\mu_1$ and $\mu_2$ corresponding to two clusters $C_1$ and $C_2$ as shown in the below image. Consider four half spaces represented by lines $l_1, l_2, l_3$ and $l_4$. Where would the data points falling in cluster $C_1$ lie?

![image](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/images/6339667504922624.png)

![screenshot of Q4](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/screenshots/q04.png)

- **A.** To the left of $l_1$
- **B.** Between $l_1$ and $l_2$
- **C.** Between $l_3$ and $l_4$
- **D.** To the left of $l_3$
- **E.** To the left of $l_2$

**Correct answer:** D

---

## MLT W3 #060 Q5 — Question 5 / 10 (1 mark) — Single choice

Which of the following best represents a valid voronoi diagram for K-means algorithm with K = 3? (The dots represent the cluster centres of respective clusters.)

![screenshot of Q5](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/screenshots/q05.png)

- **A.** ![image](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/images/5082794818535424.png)
- **B.** ![image](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/images/4526785196720128.png)
- **C.** ![image](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/images/4624236595380224.png)
- **D.** ![image](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/images/4670731696734208.png)

**Correct answer:** D

---

## MLT W3 #060 Q6 — Question 6 / 10 (1 mark) — Single choice

Consider the following data points:

![image](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/images/4520757981872128.png)

Assume that K-means is applied on this data with $k$ = 2. Which of the following are expected to be the clusters produced?

Note: Different colors represent different clusters.

![screenshot of Q6](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/screenshots/q06.png)

- **A.** ![image](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/images/5573163448532992.png)
- **B.** ![image](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/images/5599908545429504.png)

**Correct answer:** B

---

## MLT W3 #060 Q7 — Question 7 / 10 (1 mark) — Single choice

Assume that in the initialization step of k-means++, the squared distances from the closest mean for 10 points $x_1, x_2, ..., x_{10}$ are: 25, 67, 89, 24, 56, 78, 90, 85, 35, 95. Which point has the highest probability of getting chosen as the next mean and how much will that probability be?

![screenshot of Q7](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/screenshots/q07.png)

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

![screenshot of Q8](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/screenshots/q08.png)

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

![screenshot of Q9](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/screenshots/q09.png)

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

![screenshot of Q10](courses/MLT_cs2007/week_03/worksheets/060_Week_3_-_Graded_Assignment_3/screenshots/q10.png)

- **A.** 1
- **B.** 2
- **C.** None of these. Correlation does not affect cluster centres’ position.

**Correct answer:** A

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

![screenshot of Q1](courses/MLT_cs2007/week_03/worksheets/061_Week_3_-_Programming_Assignment_3/screenshots/q01.png)


**Correct answer:** 1998

---

## MLT W3 #061 Q2 — Question 2 / 6 (1 mark) — Typed answer (numeric / short text)

How many features are there in the dataset?

![screenshot of Q2](courses/MLT_cs2007/week_03/worksheets/061_Week_3_-_Programming_Assignment_3/screenshots/q02.png)


**Correct answer:** 2

---

## MLT W3 #061 Q3 — Question 3 / 6 (1 mark) — Typed answer (numeric / short text)

Plot the dataset using matplotlib.

![screenshot of Q3](courses/MLT_cs2007/week_03/worksheets/061_Week_3_-_Programming_Assignment_3/screenshots/q03.png)


**Correct answer:** 0

---

## MLT W3 #061 Q4 — Question 4 / 6 (1 mark) — Typed answer (numeric / short text)

Instructions

 Assume k = 3. Take the data points with indices 200, 800 and 1200 in X to be the initial cluster centers

Write a function `assign_clusters(X, k, cluster_centers)` that assigns a cluster to each data point as per their distance from each cluster centre and returns a vector `z`, where $z[i] \in \{0, 1, 2\}$.

What is the mean of the values in vector `z`? Provide the answer correct up to three decimal places.

![screenshot of Q4](courses/MLT_cs2007/week_03/worksheets/061_Week_3_-_Programming_Assignment_3/screenshots/q04.png)


**Correct answer:** range: 0.65 – 0.75

---

## MLT W3 #061 Q5 — Question 5 / 6 (1 mark) — Typed answer (numeric / short text)

Plot the data points, with different color for different clusters.

![screenshot of Q5](courses/MLT_cs2007/week_03/worksheets/061_Week_3_-_Programming_Assignment_3/screenshots/q05.png)


**Correct answer:** 0

---

## MLT W3 #061 Q6 — Question 6 / 6 (1 mark) — Typed answer (numeric / short text)

Write a function `compute_cluster_centers(X, z, k)` that computes the clusters' centers as per `z` and returns `k` new cluster centers.

What is the mean of the three cluster centers? Provide the $x_1$ and $y_1$ component. Provide both components correct up to three decimal places

![screenshot of Q6](courses/MLT_cs2007/week_03/worksheets/061_Week_3_-_Programming_Assignment_3/screenshots/q06.png)


**Correct answer:** range: -3 – -2 1 mark Expected range: -0.25 – -0.15 1 mark

---

