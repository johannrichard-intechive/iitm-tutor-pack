---
title: "AQ4.8: Activity Questions 8 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 4"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 4
question_types: {"Multiple choice (select all that apply)": 2, "Single choice": 2}
answer_key: false
qid: "MLT W4 #077"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=97"
---

# AQ4.8: Activity Questions 8 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 4 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W4 #077 Q1 — Question 1 / 4 (1 mark) — Multiple choice (select all that apply)

Consider two steps in the EM algorithm at time-step $t + 1$:

Step-X

$\lambda^{t + 1} = \underset{\lambda}{\operatorname{argmax}} \quad \text{modified }\log L(\theta^{t}, \color{red}{\lambda} \color{black})$

Step-Y

$\theta^{t + 1} = \underset{\theta}{\operatorname{argmax}} \quad \text{modified }\log L(\color{red}{\theta} \color{black}, \lambda^{t + 1})$

Which one is the $E$ step (expectation) and which one is the $M$ step (maximization)?

![screenshot of Q1](screenshots/q01.png)

- **A.** Step-X is the E-step
- **B.** Step-Y is the M-step
- **C.** Step-Y is the E-step
- **D.** Step-X is the M-step
- **E.** Both are M-steps, as there is a maximization happening in both steps

---

## MLT W4 #077 Q2 — Question 2 / 4 (1 mark) — Single choice

Is the following statement true or false?

The EM algorithm converges to the global maximum of the log-likelihood function of the GMM.

![screenshot of Q2](screenshots/q02.png)

- **A.** True
- **B.** False

---

## MLT W4 #077 Q3 — Question 3 / 4 (1 mark) — Single choice

After convergence of the EM algorithm ($K$ mixtures) on a dataset with $n$ points, let $\lambda$ represent the last update to these parameters. Consider the following assignment to the cluster indicators:

$z_i = \operatorname*{argmax} \limits_{k}\quad \lambda_k^{i}$

Which of the following statements are true?

![screenshot of Q3](screenshots/q03.png)

- **A.** This is an instance of hard-clustering.
- **B.** This is an instance of soft-clustering.
- **C.** The clusters formed are Voronoi regions.
- **D.** The clusters formed are identical to the ones formed if Lloyd's algorithm is run on this dataset with $K$ clusters.

---

## MLT W4 #077 Q4 — Question 4 / 4 (1 mark) — Multiple choice (select all that apply)

What is the right orders for initializing the parameters $\theta^{(0)}$ in the EM algorithm? Multiple orders may be correct.

(1) Compute $\pi_k^{(0)}$ as the proportion of points in cluster-$k$

(2) Compute $\mu_k^{(0)}$ as the mean of cluster-$k$

(3) Compute $\sigma_k^{2\ {(0)}}$ as the variance of cluster-$k$

(4) Run the Lloyd's algorithm on the dataset with $K$ clusters

![screenshot of Q4](screenshots/q04.png)

- **A.** $(1) \rightarrow (4) \rightarrow (2) \rightarrow (3)$
- **B.** $(4) \rightarrow (1) \rightarrow (2) \rightarrow (3)$
- **C.** $(4) \rightarrow (2) \rightarrow (3) \rightarrow (1)$
- **D.** $(1) \rightarrow (2) \rightarrow (3) \rightarrow (4)$

---
