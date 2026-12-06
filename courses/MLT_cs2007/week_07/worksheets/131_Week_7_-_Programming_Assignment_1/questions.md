---
title: "Week 7 - Programming Assignment 1"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 7"
type: "Programming"
mode: "Graded"
deadline: "Nov 25, 2026 11:59 PM IST"
questions: 13
question_types: {"Typed answer (numeric / short text)": 8, "Single choice": 4, "Multiple choice (select all that apply)": 1}
answer_key: true
qid: "MLT W7 #131"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=154"
---

# Week 7 - Programming Assignment 1

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Type:** Programming · **Questions:** 13

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 13

This is the link to the colab.

## MLT W7 #131 Q1 — Question 1 / 13 (1 mark) — Typed answer (numeric / short text)

Common Data for Q1 to Q3

Decision stumps

A decision stump is a decision tree that has a single question at the root node which splits into two leaf nodes. A decision stump partitions the dataset based on a single question: $f_k < \theta$. This is therefore the simplest decision tree that we can come up with.

Use the following decision stump for problems 1 and 3: The root has $1000$ data-points out of which $200$ belong to class-1. The left child-node has $100$ data-points out of which $50$ belong to class-1.

Write a function entropy that accepts the proportion of points that belong to class-1 in a node as argument and returns the entropy. Use $\log_2$ for all computations.

Use this function to compute the entropy of the parent node. Enter your answer correct to three decimal places.

![screenshot of Q1](screenshots/q01.png)


**Correct answer:** range: 0.71 – 0.73

---

## MLT W7 #131 Q2 — Question 2 / 13 (1 mark) — Typed answer (numeric / short text)

Plot the entropy of a node as a function of $p$, the proportion of data-points that belong to class $+1$.

![screenshot of Q2](screenshots/q02.png)


**Correct answer:** 1 1 mark Expected answer: 0 1 mark

---

## MLT W7 #131 Q3 — Question 3 / 13 (1 mark) — Typed answer (numeric / short text)

Write a function IG that accepts the following arguments:

E: entropy of the parent node Q
El: entropy of the left child L
Er: entropy of the right child R
gamma: proportion of data-points in left child

Use this function to compute the information gain for the parent node. Enter your answer correct to three decimal places.

![screenshot of Q3](screenshots/q03.png)


**Correct answer:** range: 0.03 – 0.04

---

## MLT W7 #131 Q4 — Question 4 / 13 (1 mark) — Single choice

Consider a decision stump with $1000$ data-points. Call the root node $Q$ and the left and right leaf nodes $L$ and $R$.

(1) The proportion of data-points that belong to class $+1$ in $Q$ is equal to $0.4$

(2) The proportion of points in the left node is equal to $0.7$, that is, $\gamma = 0.7$

(3) $q$ is the proportion of data-points that belong to class $+1$ in $L$

What are the minimum ($q_{\min}$) and maximum ($q_{\max}$) values of $q$?

![screenshot of Q4](screenshots/q04.png)

- **A.** $q_{\text{min}} = 0, q_{\text{max}} = 1$
- **B.** $q_{\text{min}} = 1, q_{\text{max}} = 1$
- **C.** $q_{\text{min}} = 0.1, q_{\text{max}} = 0.9$
- **D.** $q_{\text{min}} = 0.14, q_{\text{max}} = 0.57$

**Correct answer:** D

---

## MLT W7 #131 Q5 — Question 5 / 13 (1 mark) — Typed answer (numeric / short text)

Using the above information, plot the information gain of the root as a function of $q$, where $q \in [q_{\min}, q_{\max}]$. Record at least two interesting observations.

![screenshot of Q5](screenshots/q05.png)


**Correct answer:** 1 1 mark Expected answer: 0 1 mark

---

## MLT W7 #131 Q6 — Question 6 / 13 (1 mark) — Typed answer (numeric / short text)

We will work with the dataset X for the next five problems. Visualize the data using a scatter plot. Color the points that belong to class $+1$ using "green" and those that belong to class $0$ using "red".

![screenshot of Q6](screenshots/q06.png)


**Correct answer:** 1 1 mark Expected answer: 0 1 mark

---

## MLT W7 #131 Q7 — Question 7 / 13 (1 mark) — Multiple choice (select all that apply)

If you were to use a decision stump as a classifier:

What is the best question $f_k < \theta$?
enter the feature index, $k$ (use zero-indexing)
enter the value of $\theta$
What is the information gain for this question?

Write the function named best_split to solve this problem:

The function should accept the feature matrix X and the label vector y as arguements. It should return the tuple (feat_best, value_best, ig_best).

![screenshot of Q7](screenshots/q07.png)

- **A.** Best feature index is $0$
- **B.** Best feature index is $1$
- **C.** Best feature value is $2.06$
- **D.** Best feature value is $4.1$
- **E.** Best information gain is $0.21$
- **F.** Best information gain is $0.31$

**Correct answer:** A, C, F

---

## MLT W7 #131 Q8 — Question 8 / 13 (1 mark) — Single choice

Grow a decision tree for this problem. You may have to use two programming concepts: recursion and binary trees.

Once you have grown the tree, answer the following questions:

(1) How many internal nodes does your tree have?

(2) How many leaf nodes does it have?

![screenshot of Q8](screenshots/q08.png)

- **A.** There are $4$ internal nodes and $2$ leaf nodes
- **B.** There are $2$ internal nodes and $4$ leaf nodes
- **C.** There are $3$ internal nodes and $4$ leaf nodes.
- **D.** There are $3$ internal nodes and $2$ leaf nodes

**Correct answer:** C

---

## MLT W7 #131 Q9 — Question 9 / 13 (1 mark) — Single choice

Predict the label of the point $(3, 4)$.

![screenshot of Q9](screenshots/q09.png)

- **A.** red
- **B.** green

**Correct answer:** B

---

## MLT W7 #131 Q10 — Question 10 / 13 (1 mark) — Typed answer (numeric / short text)

Plot the decision boundary.

![screenshot of Q10](screenshots/q10.png)


**Correct answer:** 1 1 mark Expected answer: 0 1 mark

---

## MLT W7 #131 Q11 — Question 11 / 13 (1 mark) — Typed answer (numeric / short text)

Visualize the data using a scatter plot. Use red for class $0$ and green for class $1$.

![screenshot of Q11](screenshots/q11.png)


**Correct answer:** 1 1 mark Expected answer: 0 1 mark

---

## MLT W7 #131 Q12 — Question 12 / 13 (1 mark) — Single choice

Write a function predict that accepts the following arguments:

(1) X - feature matrix

(2) y - label vector

(3) x_test - test data-point

(4) k - number of neighbors

The function should return the prediction for the point x_test. Use this function to compute the predicted label for the point $(-3, -2)$ with $k = 10$.

![screenshot of Q12](screenshots/q12.png)

- **A.** red
- **B.** green

**Correct answer:** B

---

## MLT W7 #131 Q13 — Question 13 / 13 (1 mark) — Typed answer (numeric / short text)

Plot the decision boundary for different values of $k$:

(1) $k = 1$

(2) $k = 3$

(3) $k = 7$

(4) $k = 15$

(5) $k = 31$

(6) $k = 63$

Record at least two observations.

![screenshot of Q13](screenshots/q13.png)


**Correct answer:** 1 1 mark Expected answer: 0 1 mark

---
