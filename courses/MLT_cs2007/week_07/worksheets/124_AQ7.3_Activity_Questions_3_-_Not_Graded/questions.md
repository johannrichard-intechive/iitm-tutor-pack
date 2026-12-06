---
title: "AQ7.3: Activity Questions 3 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 7"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 10
question_types: {"Single choice": 5, "Multiple choice (select all that apply)": 1, "Code / long answer": 4}
answer_key: false
qid: "MLT W7 #124"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=147"
---

# AQ7.3: Activity Questions 3 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Type:** Activity Questions · **Questions:** 10

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W7 #124 Q1 — Question 1 / 10 (1 mark) — Single choice

Is the following statement true or false?

The model in decision trees is the tree. We can throw away the data-points after training and just retain the tree.

![screenshot of Q1](screenshots/q01.png)

- **A.** True
- **B.** False

---

## MLT W7 #124 Q2 — Question 2 / 10 (1 mark) — Single choice

Consider the following decision tree.

![image](images/4531992978784256.png)

Select all true statements.

![screenshot of Q2](screenshots/q02.png)

- **A.** This tree has $3$ internal nodes and $4$ prediction/leaf nodes
- **B.** This tree has $4$ internal nodes and $3$ prediction/leaf nodes.
- **C.** This tree has $7$ internal nodes and $0$ prediction nodes.
- **D.** This tree has $0$ internal nodes and $7$ prediction nodes.

---

## MLT W7 #124 Q3 — Question 3 / 10 (1 mark) — Multiple choice (select all that apply)

Consider the following decision tree:

![image](images/5092814306148352.png)

If the prediction for a test point is $1$, select all possible sequences of questions from the root to a leaf.

![screenshot of Q3](screenshots/q03.png)

- **A.** $Q_1 \xrightarrow{Y} Q_2 \xrightarrow{Y} Q_4 \xrightarrow{Y} 1$
- **B.** $Q_1 \xrightarrow{Y} Q_2 \xrightarrow{Y} Q_4 \xrightarrow{N} 1$
- **C.** $Q_1 \xrightarrow{N} Q_2 \xrightarrow{N} 1$
- **D.** $Q_1 \xrightarrow{N} Q_3 \xrightarrow{Y} 1$

---

## MLT W7 #124 Q4 — Question 4 / 10 (1 mark) — Single choice

Consider the following decision tree for a binary classification problem. The dataset lies in $\mathbb{R}$.

![image](images/4989799918206976.png)

$S_1$ is the set of all points in $\mathbb{R}$ classified as $1$ and $S_0$ is the set of all points in $\mathbb{R}$ classified as $0$. How will you describe $S_1$ and $S_0$?

![screenshot of Q4](screenshots/q04.png)

- **A.** $\begin{aligned} S_1 &= [-5, 5]\\\\ S_0 &= [0, 5] \end{aligned}$
- **B.** $\begin{aligned} S_1 &= [-\infty, 5)\\\\ S_0 &= (5, \infty) \end{aligned}$
- **C.** $\begin{aligned} S_1 &= [-5, 5]\\\\ S_0 &= (-\infty, -5)\ \cup\ (5, \infty) \end{aligned}$
- **D.** $\begin{aligned} S_1 &= (-\infty, -5)\ \cup\ (5, \infty)\\\\ S_0 &= [-5, 5] \end{aligned}$

---

## MLT W7 #124 Q5 — Question 5 / 10 (1 mark) — Single choice

Is the following statement true or false.

A question of the form $f_k \leq \theta$ always partitions the dataset into two non-empty sets.

![screenshot of Q5](screenshots/q05.png)

- **A.** True
- **B.** False

---

## MLT W7 #124 Q6 — Question 6 / 10 (1 mark) — Code / long answer

Consider the following dataset of points for a binary classification problem. Each entry in the dataset is given $(x_i, y_i)$, where $x_i \in \mathbb{R}$.

$D = \{(-1, 1),\quad (-3, 1),\quad (2, 1),\quad (5, 0),\quad (3, 0),\quad (15, 0) \}$

If $x \leq \theta$ is the best possible question that can be asked, what is the value of $\theta$? There are infinitely many correct answers. Enter any one of them.

![screenshot of Q6](screenshots/q06.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #124 Q7 — Question 7 / 10 (1 mark) — Code / long answer

Consider a node in a decision tree that has $70$ points with label $1$ and $30$ points with label $0$. What is its impurity? Entropy is the measure of impurity used. Use $\log_2$ for all calculations. Enter your answer correct to two decimal places.

![screenshot of Q7](screenshots/q07.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #124 Q8 — Question 8 / 10 (1 mark) — Code / long answer

If the proportion of points belonging to class $1$ in a node is $p$, for what value of $p$ is the node's entropy maximum?

![screenshot of Q8](screenshots/q08.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #124 Q9 — Question 9 / 10 (1 mark) — Code / long answer

The dataset at node $Q$ has $1000$ points. After asking the question $Q$, it splits into two parts, $250$ in node $L$ and $750$ in node $R$.

![image](images/5508855272308736.png)

What is the value of $\gamma$? $\gamma$ is the cardinality of L divided by the carindality of Q.

![screenshot of Q9](screenshots/q09.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #124 Q10 — Question 10 / 10 (1 mark) — Single choice

If a question $Q_1$ is "better" than question $Q_2$, then what can you say about their information gains?

![screenshot of Q10](screenshots/q10.png)

- **A.** $IG(Q_1) = IG(Q_2)$
- **B.** $IG(Q_1) > IG(Q_2)$
- **C.** $IG(Q_1) < IG(Q_2)$

---
