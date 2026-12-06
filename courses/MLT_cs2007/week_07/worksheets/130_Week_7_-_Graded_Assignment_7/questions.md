---
title: "Week 7 - Graded Assignment 7"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 7"
type: "Graded"
mode: "Graded"
deadline: "Nov 25, 2026 11:59 PM IST"
questions: 11
question_types: {"Single choice": 3, "Typed answer (numeric / short text)": 3, "Multiple choice (select all that apply)": 5}
answer_key: true
qid: "MLT W7 #130"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=153"
---

# Week 7 - Graded Assignment 7

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Type:** Graded · **Questions:** 11

**Answer key:** included (from the portal's Review page)

## MLT W7 #130 Q1 — Question 1 / 11 (1 mark) — Single choice

We have a dataset of $1000$ points for a classification problem using $k$-NN algorithm. Now consider the following statements:

S1: If $k = 10$, it is enough if we store any $10$ points in the training dataset.

S2: If $k = 10$, we need to store the entire dataset.

S3: The number of data-points that we have to store increases as the size of $k$ increases.

S4: The number of data-points that we have to store is independent of the value of $k$.

![screenshot of Q1](screenshots/q01.png)

- **A.** S1 and S3 are true statements
- **B.** S2 and S4 are true statements
- **C.** S1 alone is a true statement
- **D.** S3 alone is a true statement
- **E.** S4 alone is a true statement

**Correct answer:** B

---

## MLT W7 #130 Q2 — Question 2 / 11 (1 mark) — Single choice

The blue and the red points belong to two different classes. Both of them are a part of the training dataset. The black point at $(1, 2)$ also belongs to the training dataset, but its true color is hidden form our view. The black point at $(2, 2)$ is a test-point.

![image](images/5152905596239872.png)

How should we recolor the black train point if the test point is classified as "red" without any uncertainty by a $k$-NN classifier, with $k = 4$? Use the Euclidean distance metric for computing distances.

![screenshot of Q2](screenshots/q02.png)

- **A.** blue
- **B.** red
- **C.** Insufficient information

**Correct answer:** B

---

## MLT W7 #130 Q3 — Question 3 / 11 (1 mark) — Typed answer (numeric / short text)

Consider the following feature vectors that make up the training dataset:

$\mathbf{x}_1 = \begin{bmatrix} 1\\ 2\\ 1\\ -1 \end{bmatrix},\ \mathbf{x}_2 = \begin{bmatrix} 5\\ -3\\ -5\\ 10 \end{bmatrix},\ \mathbf{x}_3 = \begin{bmatrix} 3\\ 1\\ 2\\ 4 \end{bmatrix},\ \mathbf{x}_4 = \begin{bmatrix} 0\\ 1\\ 1\\ 0 \end{bmatrix},\ \mathbf{x}_5 = \begin{bmatrix} 10\\ 7\\ -3\\ 2 \end{bmatrix}$

The labels of these five points are:

$y_1 = 1,\ y_2 = 0,\ y_3 = 1,\ y_4 = 0,\ y_5 = 0$

If we use a $k$-NN algorithm with $k = 3$, what would be the predicted label for the following test point:

$\mathbf{x}_{\text{test}} = \begin{bmatrix} 1\\ 1\\ 1\\ 1 \end{bmatrix}$

![screenshot of Q3](screenshots/q03.png)


**Correct answer:** 1

---

## Shared context

The information below is common to Questions 4 to 6
Common Data for Q4 to Q6

Consider the following split at some node in a decision tree:

![image](images/4871430619529216.png)

The following is the distribution of data-points and their labels:

| Node | Num of points | Labels || Q1 | 100 | 0 | | Q1 | 100 | 1 | | L1 | 50 | 0 | | L1 | 30 | 1 | | L2 | 50 | 0 | | L2 | 70 | 1 |

For example, L1 has 80 points of which 50 belong to class 0 and 30 belong to class 1. Use $\log_2$ for all calculations that involve logarithms. Use three decimal places for all intermediate quantities.

## MLT W7 #130 Q4 — Question 4 / 11 (1 mark) — Multiple choice (select all that apply)

If the algorithm is terminated at this level, then what are the labels associated with L1 and L2?

![screenshot of Q4](screenshots/q04.png)

- **A.** L1 : 0
- **B.** L1 : 1
- **C.** L2 : 0
- **D.** L2 : 1

**Correct answer:** A, D

---

## MLT W7 #130 Q5 — Question 5 / 11 (1 mark) — Typed answer (numeric / short text)

What is the impurity in L1 if we use entropy as a measure of impurity? Report your answer correct to three decimal places.

![screenshot of Q5](screenshots/q05.png)


**Correct answer:** range: 0.94 – 0.965

---

## MLT W7 #130 Q6 — Question 6 / 11 (1 mark) — Typed answer (numeric / short text)

What is the information gain for this split? Report your answer correct to three decimal places. Use at least three decimal places in all intermediate computations.

![screenshot of Q6](screenshots/q06.png)


**Correct answer:** range: 0.025 – 0.035

---

## MLT W7 #130 Q7 — Question 7 / 11 (1 mark) — Multiple choice (select all that apply)

Consider the following decision tree. Q-i corresponds to a question. The labels are $+1$ and $-1$.

![image](images/5000668668493824.png)

If a test-point comes up for prediction, what is the minimum and maximum number of questions that it would have to pass through before being assigned a label?

![screenshot of Q7](screenshots/q07.png)

- **A.** $\text{min} = 1$
- **B.** $\text{min} = 2$
- **C.** $\text{min} = 3$
- **D.** $\text{max} = 3$
- **E.** $\text{max} = 4$

**Correct answer:** B, E

---

## MLT W7 #130 Q8 — Question 8 / 11 (1 mark) — Multiple choice (select all that apply)

$p$ is the proportion of points with label 1 in some node in a decision tree. Which of the following statements are true? [MSQ]

![screenshot of Q8](screenshots/q08.png)

- **A.** As the value of $p$ increases from $0$ to $1$, the impurity of the node increases
- **B.** As the value of $p$ increases from $0$ to $1$, the impurity of the node decreases
- **C.** The impurity of the node does not depend on $p$
- **D.** $p = 0.5$ correspond to the case of maximum impurity

**Correct answer:** D

---

## MLT W7 #130 Q9 — Question 9 / 11 (1 mark) — Single choice

Consider a binary classification problem in which all data-points are in $\mathbb{R}^2$. The red points belong to class $+1$ and the green points belong to class $-1$. A linear classifier has been trained on this data. The decision boundary is given by the solid line.

![image](images/5715855549661184.png)

This classifier misclassifies four points. Which of the following could be a possible value for the weight vector?

![screenshot of Q9](screenshots/q09.png)

- **A.** $\begin{bmatrix} 1\\ 2 \end{bmatrix}$
- **B.** $\begin{bmatrix} -1\\ 2 \end{bmatrix}$
- **C.** $\begin{bmatrix} -1\\ -2 \end{bmatrix}$
- **D.** $\begin{bmatrix} 1\\ -2 \end{bmatrix}$

**Correct answer:** B

---

## MLT W7 #130 Q10 — Question 10 / 11 (1 mark) — Multiple choice (select all that apply)

Which of the following are valid decision regions for a decision tree classifier for datapoints in $\mathbb{R}^{2}$? The question in every internal node is of the form $f_k \leq \theta$. Both the features are positive real numbers.

![screenshot of Q10](screenshots/q10.png)

- **A.** ![image](images/5655764259569664.png)
- **B.** ![image](images/6435049702424576.png)
- **C.** ![image](images/5991353139855360.png)
- **D.** ![image](images/5300010105176064.png)

**Correct answer:** A, B, D

---

## MLT W7 #130 Q11 — Question 11 / 11 (1 mark) — Multiple choice (select all that apply)

Which of the following statements about entropy and information gain in decision-tree learning are correct?

![screenshot of Q11](screenshots/q11.png)

- **A.** If a feature splits a node into perfectly pure children, its information gain at that node equals the entropy of that node.
- **B.** A node whose examples all belong to a single class has entropy 0 and needs no further splitting.
- **C.** Information gain can be negative if a split increases impurity.
- **D.** After a parent node is split into child nodes, no individual child node can have entropy greater than the parent node’s entropy.

**Correct answer:** A, B

---
