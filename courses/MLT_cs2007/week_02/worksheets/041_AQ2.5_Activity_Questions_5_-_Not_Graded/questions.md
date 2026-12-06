---
title: "AQ2.5: Activity Questions 5 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 2"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 5
question_types: {"Single choice": 4, "Multiple choice (select all that apply)": 1}
answer_key: false
qid: "MLT W2 #041"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=59"
---

# AQ2.5: Activity Questions 5 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 2 · **Type:** Activity Questions · **Questions:** 5

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W2 #041 Q1 — Question 1 / 5 (1 mark) — Single choice

Consider that 1000 data points belonging to $d$-dimensional space have a non-linear relationship. We apply kernel PCA to reduce the dimension of the data points and take the first $k$ principal components. Can the value of $k$ be larger than $d$?

![screenshot of Q1](screenshots/q01.png)

- **A.** Yes
- **B.** No

---

## MLT W2 #041 Q2 — Question 2 / 5 (1 mark) — Single choice

Why finding principal components (eigenvectors) in kernel PCA is not appreciated?

![screenshot of Q2](screenshots/q02.png)

- **A.** It requires finding the transformation map $\phi$ and therefore, defeats the purpose of not finding $\phi$.
- **B.** It cannot be calculated as $\phi$ can never be found.
- **C.** Principal components in kernel PCA do not capture the variance of the data.

---

## MLT W2 #041 Q3 — Question 3 / 5 (1 mark) — Single choice

Assume that we have a centered dataset. We apply a transformation $\phi$ on the same dataset. Is the dataset necessarily centered after applying $\phi$?

![screenshot of Q3](screenshots/q03.png)

- **A.** Yes
- **B.** No

---

## MLT W2 #041 Q4 — Question 4 / 5 (1 mark) — Multiple choice (select all that apply)

What is the $ij^{th}$ element of the matrix $K$ in which the features are transformed to the higher dimensional space using a valid kernel $k$?

![screenshot of Q4](screenshots/q04.png)

- **A.** $k(x_i^Tx_j)$
- **B.** $k(x_i, x_j)$
- **C.** $k(x_j, x_i)$
- **D.** $k(x_j^Tx_i)$

---

## MLT W2 #041 Q5 — Question 5 / 5 (1 mark) — Single choice

Consider that kernel PCA was applied to two-dimensional data points. If $w_k$ is the $k^{th}$ principal component, what will be the projection of the point $x_i$ on $w_k$, where $x_i \in \mathbb{R}^2$? Let $\phi$ be the mapping that transforms the data points into the higher dimension.

![screenshot of Q5](screenshots/q05.png)

- **A.** $x_i^Tw_k$
- **B.** $w_k^Tx_i$
- **C.** $\phi(x_i)^Tw_k$
- **D.** $\phi(x_i)w_k^T$

---
