---
title: "Practice assignment 3 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 3"
type: "Practice"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 10
question_types: {"Single choice": 8, "Multiple choice (select all that apply)": 2}
answer_key: false
qid: "MLT W3 #059"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=78"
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

![screenshot of Q1](screenshots/q01.png)

- **A.** 3, 5, 1, 4, 2
- **B.** 5, 3, 1, 2, 4
- **C.** 5, 3, 1, 4, 2
- **D.** 3, 5, 2, 4, 1
- **E.** None of these

---

## MLT W3 #059 Q2 — Question 2 / 10 (1 mark) — Single choice

If $F(z^{t}_1, z^{t}_2, ..., z^{t}_n)$ represents the value of objective function in iteration $t$ of Lloyd’s algorithm, then which of the following is true?

![screenshot of Q2](screenshots/q02.png)

- **A.** $F(z^{t+1}_1, z^{t+1}_2, ..., z^{t+1}_n) > F(z^{t}_1, z^{t}_2, ..., z^{t}_n)$
- **B.** $F(z^{t+1}_1, z^{t+1}_2, ..., z^{t+1}_n) < F(z^{t}_1, z^{t}_2, ..., z^{t}_n)$
- **C.** $F(z^{t+1}_1, z^{t+1}_2, ..., z^{t+1}_n) = F(z^{t}_1, z^{t}_2, ..., z^{t}_n)$

---

## MLT W3 #059 Q3 — Question 3 / 10 (1 mark) — Single choice

If $\mu_1$ and $\mu_2$ are means of two clusters in k-means, then the boundary between the two clusters will be

![screenshot of Q3](screenshots/q03.png)

- **A.** Perpendicular to the line joining $\mu_1$ and $\mu_2$ and at the point $\dfrac{(\mu_1 + \mu_2)^2}{2}$
- **B.** Parallel to the line joining $\mu_1$ and $\mu_2$ and at the point $\dfrac{(\mu_1 + \mu_2)^2}{2}$
- **C.** Perpendicular to the line joining $\mu_1$ and $\mu_2$ and at the point $\dfrac{\mu_1 + \mu_2}{2}$
- **D.** Parallel to the line joining $\mu_1$ and $\mu_2$ and at the point $\dfrac{\mu_1 + \mu_2}{2}$

---

## MLT W3 #059 Q4 — Question 4 / 10 (1 mark) — Single choice

Consider the following data points:

![image](images/5435744896155648.png)

Assume K-means is run on these points with k = 2. Which of the following are expected to be the clusters formed out of K-means?

![screenshot of Q4](screenshots/q04.png)

- **A.** a)

![image](images/6188629846130688.png)
- **B.** b)

![image](images/6115699825049600.png)
- **C.** c) Depends on cluster center initializations and the distance between the two lines.

---

## MLT W3 #059 Q5 — Question 5 / 10 (1 mark) — Single choice

In the initalization step of k-means++, the squared distances from the closest mean for 5 points $x_1, x_2, x_3, x_4, x_{5} $ are: 25, 67, 89, 24, 56. In this context, which of the following is true?

![screenshot of Q5](screenshots/q05.png)

- **A.** Any point out of of $x_1, x_2, x_3, x_4, x_5$ may be chosen uniformly at random as next mean.
- **B.** Certainly $x_3$ will be chosen as its distance from closest mean is largest.
- **C.** $x_3$ will be chosen with the highest probability, but we are not sure whether this point will definitely be chosen.

---

## MLT W3 #059 Q6 — Question 6 / 10 (1 mark) — Multiple choice (select all that apply)

With respect to Lloyd’s algorithm, choose the correct statements:

![screenshot of Q6](screenshots/q06.png)

- **A.** The partition configurations can not repeat themselves.
- **B.** After doing the reassignments, we might get the same partition configuration again.
- **C.** Objective function after making the re-assignments strictly reduces.
- **D.** Objective function after making the re-assignments may increase.
- **E.** Change of value of objective function indicates that the partition configuration has changed.
- **F.** For partitioning $n$ data points across $k$ partitions, Lloyd's algorithm takes $k^n$ iterations to converge.

---

## MLT W3 #059 Q7 — Question 7 / 10 (1 mark) — Single choice

For 1000 data points, out of $k$ = 1, 10 and 100, which value of $k$ is likely to result in the maximum value of the objective function?

![screenshot of Q7](screenshots/q07.png)

- **A.** 1
- **B.** 10
- **C.** 100
- **D.** Insufficient information. Depends on data.

---

## MLT W3 #059 Q8 — Question 8 / 10 (1 mark) — Single choice

For 100 data points, if k = 100, what will be the value of the objective function?

![screenshot of Q8](screenshots/q08.png)

- **A.** 100
- **B.** 0
- **C.** 100*100

---

## MLT W3 #059 Q9 — Question 9 / 10 (1 mark) — Multiple choice (select all that apply)

Choose the correct statements:

![screenshot of Q9](screenshots/q09.png)

- **A.** In k-means algorithm, all cluster initializations lead to the same result.
- **B.** One initialization might get stuck in local minima, while another may lead to global minima.
- **C.** One initialization may converge while another may not.
- **D.** The initialization of cluster centres may affect the number of iterations K-means takes to converge.

---

## MLT W3 #059 Q10 — Question 10 / 10 (1 mark) — Single choice

Outliers are data points that deviate significantly from the rest of data points. Knowing the way Lloyd’s algorithm works, do you think it is sensitive to outliers?

![screenshot of Q10](screenshots/q10.png)

- **A.** Yes
- **B.** No,

---
