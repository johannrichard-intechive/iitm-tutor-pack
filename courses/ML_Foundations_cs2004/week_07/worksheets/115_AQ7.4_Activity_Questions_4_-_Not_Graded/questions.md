---
title: "AQ7.4: Activity Questions 4 - Not Graded"
course: "Sep 2026 - ML Foundations"
course_code: "ns_26t3_cs2004"
week: "Week 7"
type: "Activity_Questions"
mode: "Practice"
deadline: "Jan 31, 2027 11:59 PM IST"
questions: 3
question_types: {"Single choice": 2, "Multiple choice (select all that apply)": 1}
answer_key: false
qid: "ML W7 #115"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=150"
---

# AQ7.4: Activity Questions 4 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Week:** Week 7 · **Type:** Activity Questions · **Questions:** 3

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## ML W7 #115 Q1 — Question 1 / 3 (1 mark) — Single choice

If $u$ is an eigenvector of a matrix $XX^T$, then

![screenshot of Q1](screenshots/q01.png)

- **A.** $Xu$ is an eigenvector of $X^TX$.
- **B.** $X^Tu$ is an eigenvector of $X^TX$.
- **C.** $uX$ is an eigenvector of $X^TX$.
- **D.** None of these.

---

## ML W7 #115 Q2 — Question 2 / 3 (1 mark) — Single choice

In PCA, to minimize the reconstruction error for k-dimensional projection of m-dimensional data where $ k < m$

![screenshot of Q2](screenshots/q02.png)

- **A.** Select eigenvectors corresponding to top k eigenvalues
- **B.** Select eigenvectors corresponding to least k eigenvalues
- **C.** Select remaining eigenvectors discarding eigenvectors corresponding to top k eigenvalues
- **D.** Select remaining eigenvectors discarding eigenvectors corresponding to least k eigenvalues

---

## ML W7 #115 Q3 — Question 3 / 3 (1 mark) — Multiple choice (select all that apply)

Which of the following is/are true about principal component analysis? Assume no two eigen vectors of the covariance matrix $C = \frac{1}{n} \Sigma_{i=1}^{n} (x_i - \bar{x}) (x_i - \bar{x})^T$ where $x_i, i=1,2,\ldots,n$ represent data points, have the same eigenvalue.

![screenshot of Q3](screenshots/q03.png)

- **A.** Appending a 1 to the end of every data point does not change the results of performing PCA (except that the useful principal component vectors have an extra 0 at the end, and there’s one extra useless component with eigenvalue zero).
- **B.** If you perform a 90 degree clockwise rotation of the data points before performing PCA, the largest eigenvalue does not change.
- **C.** If you perform a 90 degree clockwise rotation of the data points before performing PCA, the variance along each eigen vectors does not change.
- **D.** None of these.

---
