---
title: "Practice Assignment 7 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 7"
type: "Practice"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 12
question_types: {"Code / long answer": 6, "Single choice": 4, "Multiple choice (select all that apply)": 2}
answer_key: false
qid: "MLT W7 #129"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=152"
---

# Practice Assignment 7 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Type:** Practice · **Questions:** 12

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W7 #129 Q1 — Question 1 / 12 (1 mark) — Code / long answer

You are given a training dataset of $100$ data-points for a classification task. You wish to use a $k$-NN classifier, with $k = 10$. $d(\mathbf{x_i}, \mathbf{x_j})$ is a function that returns the Euclidean distance between two points $\mathbf{x_i}$ and $\mathbf{x_j}$. Calling $d$ on a pair of points corresponds to a single distance computation. If you want to predict the label of a new test point, how many distances would you have to compute?

![screenshot of Q1](screenshots/q01.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #129 Q2 — Question 2 / 12 (1 mark) — Single choice

Common Data for Questions 2 & 3

Consider the following data-points in a binary classification problem.  ![image](images/6278805503082496.png)  is the weight vector corresponding to a linear classifier. The labels are  ![image](images/6278805503082496.png)  and  ![image](images/6278805503082496.png) .

![image](images/5195704542691328.png)

![screenshot of Q2](screenshots/q02.png)

- **A.** All five points are predicted as $+1$.
- **B.** All five points are predicted as $-1$.
- **C.** $\mathbf{x}_1, \mathbf{x}_2$ and $\mathbf{x}_3$ are predicted as $+1$ and $\mathbf{x}_4, \mathbf{x}_5$ are predicted as $-1$.
- **D.** $\mathbf{x}_1, \mathbf{x}_2$ and $\mathbf{x}_3$ are predicted as $-1$ and $\mathbf{x}_4, \mathbf{x}_5$ are predicted as $+1$.

---

## MLT W7 #129 Q3 — Question 3 / 12 (1 mark) — Multiple choice (select all that apply)

Common Data for Questions 2 & 3

Consider the following data-points in a binary classification problem.  ![image](images/6278805503082496.png)  is the weight vector corresponding to a linear classifier. The labels are  ![image](images/6278805503082496.png)  and  ![image](images/6278805503082496.png) .

![image](images/5195704542691328.png)

![screenshot of Q3](screenshots/q03.png)

- **A.** $0 < \mathbf{w}^T \mathbf{x}_1 < \mathbf{w}^T \mathbf{x}_2 < \mathbf{w}^T \mathbf{x}_3$
- **B.** $0 < \mathbf{w}^T \mathbf{x}_3 < \mathbf{w}^T \mathbf{x}_2 < \mathbf{w}^T \mathbf{x}_1$
- **C.** $\mathbf{w}^T \mathbf{x}_4 = 0$
- **D.** $\mathbf{w}^T x_5 > 0$
- **E.** $\mathbf{w}^T x_5 < 0$

---

## MLT W7 #129 Q4 — Question 4 / 12 (1 mark) — Multiple choice (select all that apply)

Common Data for Q4 & Q5

Consider the following decision tree for a binary classification problem that has two features: $(x, y)$.

![image](images/6153574725713920.png)

![screenshot of Q4](screenshots/q04.png)

- **A.** $(1, 0)$ is classified as $-1$
- **B.** $(0, 1)$ is classified as $+1$
- **C.** $(4, 2)$ is classified as $-1$
- **D.** $(5, 7)$ is classified as $-1$

---

## MLT W7 #129 Q5 — Question 5 / 12 (1 mark) — Single choice

Common Data for Q4 & Q5

Consider the following decision tree for a binary classification problem that has two features: $(x, y)$.

![image](images/6153574725713920.png)

![screenshot of Q5](screenshots/q05.png)

- **A.** $R_1: +1\\ R_2: -1\\ R_3: + 1\\ R_4: -1$
- **B.** $R_1: -1\\ R_2: +1\\ R_3: + 1\\ R_4: -1$
- **C.** $R_1: -1\\ R_2: +1\\ R_3: - 1\\ R_4: +1$
- **D.** $R_1: +1\\ R_2: +1\\ R_3: - 1\\ R_4: -1$

---

## MLT W7 #129 Q6 — Question 6 / 12 (1 mark) — Code / long answer

Consider the following training dataset for a binary classification task:

| x | y || 2 | 1 | | 10 | 0 | | 8 | 0 | | -4 | 1 | | 0 | 1 | | 9 | 0 |

The following decision tree cleanly separates the two classes, such that the resulting leaves are pure.

![image](images/5306091107778560.png)

Q-1 is of the form $x < v$. How many possible integer values can $v$ take?

![screenshot of Q6](screenshots/q06.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #129 Q7 — Question 7 / 12 (1 mark) — Single choice

$p$ is the proportion of points with label $+1$ in some leaf in a decision tree. For what values of $p$ will this node be assigned a label of $+1$? Select the most appropriate option.

![screenshot of Q7](screenshots/q07.png)

- **A.** $0 \leq p < 0.5$
- **B.** $0.5 < p \leq 1$
- **C.** $0 \leq p \leq 1$

---

## MLT W7 #129 Q8 — Question 8 / 12 (1 mark) — Code / long answer

$Q$ is some internal node (question node) of a decision tree that splits into two leaf nodes (prediction nodes) $L$ and $R$. The proportion of data-points belonging to class $1$ in each of the three nodes is the same and is equal to $0.7$. What is the information gain for the question corresponding to node $Q$?

![screenshot of Q8](screenshots/q08.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #129 Q9 — Question 9 / 12 (1 mark) — Code / long answer

Consider the following decision tree for a classification problem in which all the data-points are constrained to lie in the unit square in the first quadrant. That is, $0 \leq x_1, x_2 \leq 1$.

![image](images/5728797225648128.png)

If a point is picked uniformly at random from the unit square, what is the probability that the decision tree predicts this point as belonging to class $1$?

![screenshot of Q9](screenshots/q09.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #129 Q10 — Question 10 / 12 (1 mark) — Code / long answer

Consider the following dataset. By visually inspecting the data-points, construct a decision tree.

![image](images/5619384208850944.png)

![screenshot of Q10](screenshots/q10.png)


Your answer

---

## MLT W7 #129 Q11 — Question 11 / 12 (1 mark) — Single choice

$H(p)$ is the entropy of a node. $p$ is the proportion of points that belong to class $1$. $q$ is the proportion of points that belong to class $0$. Which of the following statements is true?

![screenshot of Q11](screenshots/q11.png)

- **A.** $H(p) > H(q)$
- **B.** $H(p) < H(q)$
- **C.** $H(p) = H(q)$
- **D.** Insufficient information. We need the number of data-points that are in this node.

---

## MLT W7 #129 Q12 — Question 12 / 12 (1 mark) — Code / long answer

The $k$-NN algorithm can be adapted to perform regression giving us what is called the $k$-NN regressor. Rather than looking at the majority vote among the $k$ nearest neighbors, a $k$-NN regressor computes the mean of the labels of the $k$ nearest neighbors and returns this as the prediction. Consider the following dataset:

![image](images/5970472015495168.png)

All blue points belong to the training dataset. The annotation for each point should be understood as $(x_1, x_2, y)$. What is the predicted label for the black test-point? Use $k = 3$.

![screenshot of Q12](screenshots/q12.png)


Your answer

Only numeric input is accepted for this question.

---
