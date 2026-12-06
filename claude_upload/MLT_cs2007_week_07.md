# Sep 2026 - MLT — Week 07

Images are referenced by path inside the pack; upload the week's images or screenshots alongside this file if a question depends on a figure.

# Lessons

# L7.1 Introduction to Binary Classification

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=142

**Video:** https://www.youtube.com/watch?v=_w9irUy_8Cs

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# L7.2 K-Nearest Neighbours

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=144

**Video:** https://www.youtube.com/watch?v=H-Y_A7HvBqk

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# L7.3 Introduction to Decision Trees

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=146

**Video:** https://www.youtube.com/watch?v=gXbAJGd8fO0

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# L7.4 Decision Tree Algorithm

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=148

**Video:** https://www.youtube.com/watch?v=5rnu6Hvbt8I

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# L7.5 Generative and Discriminative Models

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=150

**Video:** https://www.youtube.com/watch?v=gwa47ZzhYno

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# Tutorial Session - Week 7

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Kind:** Lesson
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=155

Click here to view the session <https://drive.google.com/file/d/1hh1Nxb5yw3xv4SV-k-yXrbv2NzHW9QrS/view?usp=sharing>


# Worksheets


# AQ7.1: Activity Questions 1 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Type:** Activity Questions · **Questions:** 7

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W7 #120 Q1 — Question 1 / 7 (1 mark) — Single choice

Which of the following is the set of labels used in a binary classification problem?

![screenshot of Q1](courses/MLT_cs2007/week_07/worksheets/120_AQ7.1_Activity_Questions_1_-_Not_Graded/screenshots/q01.png)

- **A.** It is always ${0, 1}$
- **B.** It is always ${-1, 1}$
- **C.** Either ${0, 1}$ or ${1, -1}$

---

## MLT W7 #120 Q2 — Question 2 / 7 (1 mark) — Single choice

If $h$ is a function that we are trying to learn in a binary classification problem with $d$ features, which of the following is true?

![screenshot of Q2](courses/MLT_cs2007/week_07/worksheets/120_AQ7.1_Activity_Questions_1_-_Not_Graded/screenshots/q02.png)

- **A.** $h: \mathbb{R}^{d} \rightarrow [0, 1]$
- **B.** $h: \mathbb{R}^{d} \rightarrow \mathbb{R}$
- **C.** $h: \mathbb{R} \rightarrow \mathbb{R}$
- **D.** $h: \mathbb{R}^{d} \rightarrow \{0, 1\}$

---

## MLT W7 #120 Q3 — Question 3 / 7 (1 mark) — Single choice

Consider the following indicator function:

$\mathbb{1}(z \text{ is a prime number})$

Select all true statements.

![screenshot of Q3](courses/MLT_cs2007/week_07/worksheets/120_AQ7.1_Activity_Questions_1_-_Not_Graded/screenshots/q03.png)

- **A.** $\mathbb{1}(3) = 0,\quad \mathbb{1}(10) = 1$
- **B.** $\mathbb{1}(3) = 1,\quad \mathbb{1}(10) = 0$
- **C.** $\mathbb{1}(3) = 1,\quad \mathbb{1}(10) = 1$
- **D.** $\mathbb{1}(3) = 0,\quad \mathbb{1}(10) = 0$

---

## MLT W7 #120 Q4 — Question 4 / 7 (1 mark) — Single choice

Which of the following is the expression for the loss function of a classifier $h$ for a binary classification problem on a dataset of $n$ points?

![screenshot of Q4](courses/MLT_cs2007/week_07/worksheets/120_AQ7.1_Activity_Questions_1_-_Not_Graded/screenshots/q04.png)

- **A.** $\cfrac{1}{n} \cdot \sum \limits_{i = 1}^{n}\mathbb{1}\left( h(x_i) \neq y_i \right)$
- **B.** $\cfrac{1}{n} \cdot \sum \limits_{i = 1}^{n}\mathbb{1}\left( h(x_i) = y_i \right)$

---

## MLT W7 #120 Q5 — Question 5 / 7 (1 mark) — Code / long answer

Consider a classifier $h$ trained on a dataset for a binary classification problem. $h$ is tested on a dataset of $200$ points out of which it correctly classifies $120$ of them. What is the value of the loss function for $h$ on this dataset?

![screenshot of Q5](courses/MLT_cs2007/week_07/worksheets/120_AQ7.1_Activity_Questions_1_-_Not_Graded/screenshots/q05.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #120 Q6 — Question 6 / 7 (1 mark) — Single choice

What is the range of values that the $0-1$ loss function can take on the training dataset?

![screenshot of Q6](courses/MLT_cs2007/week_07/worksheets/120_AQ7.1_Activity_Questions_1_-_Not_Graded/screenshots/q06.png)

- **A.** $(-\infty, \infty)$
- **B.** $[0, \infty)$
- **C.** $[-1, 1]$
- **D.** $[0, 1]$
- **E.** $(0, 1)$

---

## MLT W7 #120 Q7 — Question 7 / 7 (1 mark) — Multiple choice (select all that apply)

Consider a dataset in $\mathbb{R}^{3}$ for a binary classification problem. The feature vector is represented by $\mathbf{x} = \begin{bmatrix}x_1 & x_2 & x_3\end{bmatrix}^T$. Select all functions $h$ that belong to $\mathcal{H}_{\text{linear}}$.

![screenshot of Q7](courses/MLT_cs2007/week_07/worksheets/120_AQ7.1_Activity_Questions_1_-_Not_Graded/screenshots/q07.png)

- **A.** $\text{sign}(3x_1 + 5x_2 - 10x_3)$
- **B.** $\text{sign}(x_1 + x_2)$
- **C.** $\text{sign}(x_1 + 2x_1x_2 - 5x_1x_3 + x_3)$
- **D.** $\text{sign}(x_1^2 + 2x_1x_2 + x_3^2)$

---



# AQ7.2: Activity Questions 2 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Type:** Activity Questions · **Questions:** 5

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W7 #122 Q1 — Question 1 / 5 (1 mark) — Code / long answer

$k$-NN algorithm with $k = 3$ is used to predict the label of a test-point. The distances of the test-point from all the training data-points and their corresponding labels are given below. What will be the predicted label for this test-point?

$\begin{aligned} d(x_{\text{test}}, x_i) &= [10, \quad 5, \quad 4, \quad 9, \quad 3,\quad 2]\\ y_i &= [1,\quad -1,\quad 1,\quad -1,\quad 1,\quad -1] \end{aligned}$

![screenshot of Q1](courses/MLT_cs2007/week_07/worksheets/122_AQ7.2_Activity_Questions_2_-_Not_Graded/screenshots/q01.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #122 Q2 — Question 2 / 5 (1 mark) — Single choice

A dataset has $70$ points that belong to class $+1$ and $30$ that belong to class $-1$. If a k-NN algorithm with $k = 61$ is used to predict the label of a test-point, what will the prediction look like?

![screenshot of Q2](courses/MLT_cs2007/week_07/worksheets/122_AQ7.2_Activity_Questions_2_-_Not_Graded/screenshots/q02.png)

- **A.** It will always be $+1$
- **B.** It will always be $-1$
- **C.** It depends on the test-point.

---

## MLT W7 #122 Q3 — Question 3 / 5 (1 mark) — Multiple choice (select all that apply)

Select all true statements.

![screenshot of Q3](courses/MLT_cs2007/week_07/worksheets/122_AQ7.2_Activity_Questions_2_-_Not_Graded/screenshots/q03.png)

- **A.** $k$ is a hyperparameter in the $k$-NN algorithm.
- **B.** The best choice of $k$ is always $2$.
- **C.** A good choice of $k$ can be determined using cross validation.
- **D.** Larger the value of $k$, more complex the decision boundary.

---

## MLT W7 #122 Q4 — Question 4 / 5 (1 mark) — Code / long answer

Given a training dataset with a billion points, how many distances would we have to compute in the process of predicting the label of test-point in the $k$-NN algorithm with $k = 5$?

![screenshot of Q4](courses/MLT_cs2007/week_07/worksheets/122_AQ7.2_Activity_Questions_2_-_Not_Graded/screenshots/q04.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #122 Q5 — Question 5 / 5 (1 mark) — Single choice

Is the following statement true?

The training dataset is not required while predicting the label of a test-point in the $k$-NN algorithm.

![screenshot of Q5](courses/MLT_cs2007/week_07/worksheets/122_AQ7.2_Activity_Questions_2_-_Not_Graded/screenshots/q05.png)

- **A.** True
- **B.** False

---



# AQ7.3: Activity Questions 3 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Type:** Activity Questions · **Questions:** 10

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W7 #124 Q1 — Question 1 / 10 (1 mark) — Single choice

Is the following statement true or false?

The model in decision trees is the tree. We can throw away the data-points after training and just retain the tree.

![screenshot of Q1](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q01.png)

- **A.** True
- **B.** False

---

## MLT W7 #124 Q2 — Question 2 / 10 (1 mark) — Single choice

Consider the following decision tree.

![image](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/images/4531992978784256.png)

Select all true statements.

![screenshot of Q2](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q02.png)

- **A.** This tree has $3$ internal nodes and $4$ prediction/leaf nodes
- **B.** This tree has $4$ internal nodes and $3$ prediction/leaf nodes.
- **C.** This tree has $7$ internal nodes and $0$ prediction nodes.
- **D.** This tree has $0$ internal nodes and $7$ prediction nodes.

---

## MLT W7 #124 Q3 — Question 3 / 10 (1 mark) — Multiple choice (select all that apply)

Consider the following decision tree:

![image](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/images/5092814306148352.png)

If the prediction for a test point is $1$, select all possible sequences of questions from the root to a leaf.

![screenshot of Q3](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q03.png)

- **A.** $Q_1 \xrightarrow{Y} Q_2 \xrightarrow{Y} Q_4 \xrightarrow{Y} 1$
- **B.** $Q_1 \xrightarrow{Y} Q_2 \xrightarrow{Y} Q_4 \xrightarrow{N} 1$
- **C.** $Q_1 \xrightarrow{N} Q_2 \xrightarrow{N} 1$
- **D.** $Q_1 \xrightarrow{N} Q_3 \xrightarrow{Y} 1$

---

## MLT W7 #124 Q4 — Question 4 / 10 (1 mark) — Single choice

Consider the following decision tree for a binary classification problem. The dataset lies in $\mathbb{R}$.

![image](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/images/4989799918206976.png)

$S_1$ is the set of all points in $\mathbb{R}$ classified as $1$ and $S_0$ is the set of all points in $\mathbb{R}$ classified as $0$. How will you describe $S_1$ and $S_0$?

![screenshot of Q4](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q04.png)

- **A.** $\begin{aligned} S_1 &= [-5, 5]\\\\ S_0 &= [0, 5] \end{aligned}$
- **B.** $\begin{aligned} S_1 &= [-\infty, 5)\\\\ S_0 &= (5, \infty) \end{aligned}$
- **C.** $\begin{aligned} S_1 &= [-5, 5]\\\\ S_0 &= (-\infty, -5)\ \cup\ (5, \infty) \end{aligned}$
- **D.** $\begin{aligned} S_1 &= (-\infty, -5)\ \cup\ (5, \infty)\\\\ S_0 &= [-5, 5] \end{aligned}$

---

## MLT W7 #124 Q5 — Question 5 / 10 (1 mark) — Single choice

Is the following statement true or false.

A question of the form $f_k \leq \theta$ always partitions the dataset into two non-empty sets.

![screenshot of Q5](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q05.png)

- **A.** True
- **B.** False

---

## MLT W7 #124 Q6 — Question 6 / 10 (1 mark) — Code / long answer

Consider the following dataset of points for a binary classification problem. Each entry in the dataset is given $(x_i, y_i)$, where $x_i \in \mathbb{R}$.

$D = \{(-1, 1),\quad (-3, 1),\quad (2, 1),\quad (5, 0),\quad (3, 0),\quad (15, 0) \}$

If $x \leq \theta$ is the best possible question that can be asked, what is the value of $\theta$? There are infinitely many correct answers. Enter any one of them.

![screenshot of Q6](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q06.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #124 Q7 — Question 7 / 10 (1 mark) — Code / long answer

Consider a node in a decision tree that has $70$ points with label $1$ and $30$ points with label $0$. What is its impurity? Entropy is the measure of impurity used. Use $\log_2$ for all calculations. Enter your answer correct to two decimal places.

![screenshot of Q7](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q07.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #124 Q8 — Question 8 / 10 (1 mark) — Code / long answer

If the proportion of points belonging to class $1$ in a node is $p$, for what value of $p$ is the node's entropy maximum?

![screenshot of Q8](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q08.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #124 Q9 — Question 9 / 10 (1 mark) — Code / long answer

The dataset at node $Q$ has $1000$ points. After asking the question $Q$, it splits into two parts, $250$ in node $L$ and $750$ in node $R$.

![image](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/images/5508855272308736.png)

What is the value of $\gamma$? $\gamma$ is the cardinality of L divided by the carindality of Q.

![screenshot of Q9](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q09.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #124 Q10 — Question 10 / 10 (1 mark) — Single choice

If a question $Q_1$ is "better" than question $Q_2$, then what can you say about their information gains?

![screenshot of Q10](courses/MLT_cs2007/week_07/worksheets/124_AQ7.3_Activity_Questions_3_-_Not_Graded/screenshots/q10.png)

- **A.** $IG(Q_1) = IG(Q_2)$
- **B.** $IG(Q_1) > IG(Q_2)$
- **C.** $IG(Q_1) < IG(Q_2)$

---



# AQ7.4: Activity Questions 4 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Type:** Activity Questions · **Questions:** 5

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W7 #126 Q1 — Question 1 / 5 (1 mark) — Single choice

The question in every node of a tree is of the form $f_k \leq \theta$ for a classification problem with $2$ features. After drawing the decision boundary, we observe that certain regions are bounded. What are the shapes of these bounded regions?

![screenshot of Q1](courses/MLT_cs2007/week_07/worksheets/126_AQ7.4_Activity_Questions_4_-_Not_Graded/screenshots/q01.png)

- **A.** Circles
- **B.** Triangles
- **C.** Squares
- **D.** Rectangles

---

## MLT W7 #126 Q2 — Question 2 / 5 (1 mark) — Code / long answer

Continuing with the previous question, what is the minimum depth of a decision tree for it to have bounded decision regions in $\mathbb{R}^{2}$?

![screenshot of Q2](courses/MLT_cs2007/week_07/worksheets/126_AQ7.4_Activity_Questions_4_-_Not_Graded/screenshots/q02.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #126 Q3 — Question 3 / 5 (1 mark) — Single choice

If the proportion of points that belong to class 1 in some internal node of a tree is $0.5$, is the node "sufficiently pure" to stop the algorithm at this stage for this node?

![screenshot of Q3](courses/MLT_cs2007/week_07/worksheets/126_AQ7.4_Activity_Questions_4_-_Not_Graded/screenshots/q03.png)

- **A.** Yes
- **B.** No

---

## MLT W7 #126 Q4 — Question 4 / 5 (1 mark) — Single choice

Which of the following statements regarding the depth of a tree is correct?

![screenshot of Q4](courses/MLT_cs2007/week_07/worksheets/126_AQ7.4_Activity_Questions_4_-_Not_Graded/screenshots/q04.png)

- **A.** The depth of the tree is always fixed even before the training process begins.
- **B.** The depth of the tree is a hyperparameter and is typically chosen using cross validation.

---

## MLT W7 #126 Q5 — Question 5 / 5 (1 mark) — Single choice

Consider the following statements:

S1: The impurity of a node is influenced by its ancestors.

S2: The impurity of a node is influenced by its descendants.

![screenshot of Q5](courses/MLT_cs2007/week_07/worksheets/126_AQ7.4_Activity_Questions_4_-_Not_Graded/screenshots/q05.png)

- **A.** Only S1 is true
- **B.** Only S2 is true
- **C.** Both S1 and S2 are true
- **D.** Neither S1 nor S2 are true

---



# AQ7.5: Activity Questions 5 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Type:** Activity Questions · **Questions:** 2

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W7 #128 Q1 — Question 1 / 2 (1 mark) — Multiple choice (select all that apply)

With regard to modeling, which of the following statements are generally true?

![screenshot of Q1](courses/MLT_cs2007/week_07/worksheets/128_AQ7.5_Activity_Questions_5_-_Not_Graded/screenshots/q01.png)

- **A.** The distribution governing the training and test data are different.
- **B.** The distribution governing the training and test data are the same.
- **C.** This distribution is already known, but the parameters of the distribution are unknown.
- **D.** The distribution is unknown but fixed.

---

## MLT W7 #128 Q2 — Question 2 / 2 (1 mark) — Multiple choice (select all that apply)

Select all true statements.

![screenshot of Q2](courses/MLT_cs2007/week_07/worksheets/128_AQ7.5_Activity_Questions_5_-_Not_Graded/screenshots/q02.png)

- **A.** In a generative model, we learn the joint distribution $P(x, y)$
- **B.** In a generative model, we learn the conditional distribution $P(y\ |\ x)$
- **C.** In a discriminative model, we learn the joint distribution $P(x, y)$
- **D.** In a discriminative model, we learn the conditional distribution $P(y\ |\ x)$

---



# Practice Assignment 7 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Type:** Practice · **Questions:** 12

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W7 #129 Q1 — Question 1 / 12 (1 mark) — Code / long answer

You are given a training dataset of $100$ data-points for a classification task. You wish to use a $k$-NN classifier, with $k = 10$. $d(\mathbf{x_i}, \mathbf{x_j})$ is a function that returns the Euclidean distance between two points $\mathbf{x_i}$ and $\mathbf{x_j}$. Calling $d$ on a pair of points corresponds to a single distance computation. If you want to predict the label of a new test point, how many distances would you have to compute?

![screenshot of Q1](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/screenshots/q01.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #129 Q2 — Question 2 / 12 (1 mark) — Single choice

Common Data for Questions 2 & 3

Consider the following data-points in a binary classification problem.  ![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/6278805503082496.png)  is the weight vector corresponding to a linear classifier. The labels are  ![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/6278805503082496.png)  and  ![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/6278805503082496.png) .

![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/5195704542691328.png)

![screenshot of Q2](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/screenshots/q02.png)

- **A.** All five points are predicted as $+1$.
- **B.** All five points are predicted as $-1$.
- **C.** $\mathbf{x}_1, \mathbf{x}_2$ and $\mathbf{x}_3$ are predicted as $+1$ and $\mathbf{x}_4, \mathbf{x}_5$ are predicted as $-1$.
- **D.** $\mathbf{x}_1, \mathbf{x}_2$ and $\mathbf{x}_3$ are predicted as $-1$ and $\mathbf{x}_4, \mathbf{x}_5$ are predicted as $+1$.

---

## MLT W7 #129 Q3 — Question 3 / 12 (1 mark) — Multiple choice (select all that apply)

Common Data for Questions 2 & 3

Consider the following data-points in a binary classification problem.  ![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/6278805503082496.png)  is the weight vector corresponding to a linear classifier. The labels are  ![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/6278805503082496.png)  and  ![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/6278805503082496.png) .

![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/5195704542691328.png)

![screenshot of Q3](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/screenshots/q03.png)

- **A.** $0 < \mathbf{w}^T \mathbf{x}_1 < \mathbf{w}^T \mathbf{x}_2 < \mathbf{w}^T \mathbf{x}_3$
- **B.** $0 < \mathbf{w}^T \mathbf{x}_3 < \mathbf{w}^T \mathbf{x}_2 < \mathbf{w}^T \mathbf{x}_1$
- **C.** $\mathbf{w}^T \mathbf{x}_4 = 0$
- **D.** $\mathbf{w}^T x_5 > 0$
- **E.** $\mathbf{w}^T x_5 < 0$

---

## MLT W7 #129 Q4 — Question 4 / 12 (1 mark) — Multiple choice (select all that apply)

Common Data for Q4 & Q5

Consider the following decision tree for a binary classification problem that has two features: $(x, y)$.

![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/6153574725713920.png)

![screenshot of Q4](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/screenshots/q04.png)

- **A.** $(1, 0)$ is classified as $-1$
- **B.** $(0, 1)$ is classified as $+1$
- **C.** $(4, 2)$ is classified as $-1$
- **D.** $(5, 7)$ is classified as $-1$

---

## MLT W7 #129 Q5 — Question 5 / 12 (1 mark) — Single choice

Common Data for Q4 & Q5

Consider the following decision tree for a binary classification problem that has two features: $(x, y)$.

![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/6153574725713920.png)

![screenshot of Q5](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/screenshots/q05.png)

- **A.** $R_1: +1\\ R_2: -1\\ R_3: + 1\\ R_4: -1$
- **B.** $R_1: -1\\ R_2: +1\\ R_3: + 1\\ R_4: -1$
- **C.** $R_1: -1\\ R_2: +1\\ R_3: - 1\\ R_4: +1$
- **D.** $R_1: +1\\ R_2: +1\\ R_3: - 1\\ R_4: -1$

---

## MLT W7 #129 Q6 — Question 6 / 12 (1 mark) — Code / long answer

Consider the following training dataset for a binary classification task:

| x | y || 2 | 1 | | 10 | 0 | | 8 | 0 | | -4 | 1 | | 0 | 1 | | 9 | 0 |

The following decision tree cleanly separates the two classes, such that the resulting leaves are pure.

![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/5306091107778560.png)

Q-1 is of the form $x < v$. How many possible integer values can $v$ take?

![screenshot of Q6](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/screenshots/q06.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #129 Q7 — Question 7 / 12 (1 mark) — Single choice

$p$ is the proportion of points with label $+1$ in some leaf in a decision tree. For what values of $p$ will this node be assigned a label of $+1$? Select the most appropriate option.

![screenshot of Q7](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/screenshots/q07.png)

- **A.** $0 \leq p < 0.5$
- **B.** $0.5 < p \leq 1$
- **C.** $0 \leq p \leq 1$

---

## MLT W7 #129 Q8 — Question 8 / 12 (1 mark) — Code / long answer

$Q$ is some internal node (question node) of a decision tree that splits into two leaf nodes (prediction nodes) $L$ and $R$. The proportion of data-points belonging to class $1$ in each of the three nodes is the same and is equal to $0.7$. What is the information gain for the question corresponding to node $Q$?

![screenshot of Q8](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/screenshots/q08.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #129 Q9 — Question 9 / 12 (1 mark) — Code / long answer

Consider the following decision tree for a classification problem in which all the data-points are constrained to lie in the unit square in the first quadrant. That is, $0 \leq x_1, x_2 \leq 1$.

![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/5728797225648128.png)

If a point is picked uniformly at random from the unit square, what is the probability that the decision tree predicts this point as belonging to class $1$?

![screenshot of Q9](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/screenshots/q09.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #129 Q10 — Question 10 / 12 (1 mark) — Code / long answer

Consider the following dataset. By visually inspecting the data-points, construct a decision tree.

![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/5619384208850944.png)

![screenshot of Q10](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/screenshots/q10.png)


Your answer

---

## MLT W7 #129 Q11 — Question 11 / 12 (1 mark) — Single choice

$H(p)$ is the entropy of a node. $p$ is the proportion of points that belong to class $1$. $q$ is the proportion of points that belong to class $0$. Which of the following statements is true?

![screenshot of Q11](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/screenshots/q11.png)

- **A.** $H(p) > H(q)$
- **B.** $H(p) < H(q)$
- **C.** $H(p) = H(q)$
- **D.** Insufficient information. We need the number of data-points that are in this node.

---

## MLT W7 #129 Q12 — Question 12 / 12 (1 mark) — Code / long answer

The $k$-NN algorithm can be adapted to perform regression giving us what is called the $k$-NN regressor. Rather than looking at the majority vote among the $k$ nearest neighbors, a $k$-NN regressor computes the mean of the labels of the $k$ nearest neighbors and returns this as the prediction. Consider the following dataset:

![image](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/images/5970472015495168.png)

All blue points belong to the training dataset. The annotation for each point should be understood as $(x_1, x_2, y)$. What is the predicted label for the black test-point? Use $k = 3$.

![screenshot of Q12](courses/MLT_cs2007/week_07/worksheets/129_Practice_Assignment_7_-_Not_Graded/screenshots/q12.png)


Your answer

Only numeric input is accepted for this question.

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

![screenshot of Q1](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/screenshots/q01.png)

- **A.** S1 and S3 are true statements
- **B.** S2 and S4 are true statements
- **C.** S1 alone is a true statement
- **D.** S3 alone is a true statement
- **E.** S4 alone is a true statement

**Correct answer:** B

---

## MLT W7 #130 Q2 — Question 2 / 11 (1 mark) — Single choice

The blue and the red points belong to two different classes. Both of them are a part of the training dataset. The black point at $(1, 2)$ also belongs to the training dataset, but its true color is hidden form our view. The black point at $(2, 2)$ is a test-point.

![image](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/images/5152905596239872.png)

How should we recolor the black train point if the test point is classified as "red" without any uncertainty by a $k$-NN classifier, with $k = 4$? Use the Euclidean distance metric for computing distances.

![screenshot of Q2](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/screenshots/q02.png)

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

![screenshot of Q3](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/screenshots/q03.png)


**Correct answer:** 1

---

## Shared context

The information below is common to Questions 4 to 6
Common Data for Q4 to Q6

Consider the following split at some node in a decision tree:

![image](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/images/4871430619529216.png)

The following is the distribution of data-points and their labels:

| Node | Num of points | Labels || Q1 | 100 | 0 | | Q1 | 100 | 1 | | L1 | 50 | 0 | | L1 | 30 | 1 | | L2 | 50 | 0 | | L2 | 70 | 1 |

For example, L1 has 80 points of which 50 belong to class 0 and 30 belong to class 1. Use $\log_2$ for all calculations that involve logarithms. Use three decimal places for all intermediate quantities.

## MLT W7 #130 Q4 — Question 4 / 11 (1 mark) — Multiple choice (select all that apply)

If the algorithm is terminated at this level, then what are the labels associated with L1 and L2?

![screenshot of Q4](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/screenshots/q04.png)

- **A.** L1 : 0
- **B.** L1 : 1
- **C.** L2 : 0
- **D.** L2 : 1

**Correct answer:** A, D

---

## MLT W7 #130 Q5 — Question 5 / 11 (1 mark) — Typed answer (numeric / short text)

What is the impurity in L1 if we use entropy as a measure of impurity? Report your answer correct to three decimal places.

![screenshot of Q5](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/screenshots/q05.png)


**Correct answer:** range: 0.94 – 0.965

---

## MLT W7 #130 Q6 — Question 6 / 11 (1 mark) — Typed answer (numeric / short text)

What is the information gain for this split? Report your answer correct to three decimal places. Use at least three decimal places in all intermediate computations.

![screenshot of Q6](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/screenshots/q06.png)


**Correct answer:** range: 0.025 – 0.035

---

## MLT W7 #130 Q7 — Question 7 / 11 (1 mark) — Multiple choice (select all that apply)

Consider the following decision tree. Q-i corresponds to a question. The labels are $+1$ and $-1$.

![image](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/images/5000668668493824.png)

If a test-point comes up for prediction, what is the minimum and maximum number of questions that it would have to pass through before being assigned a label?

![screenshot of Q7](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/screenshots/q07.png)

- **A.** $\text{min} = 1$
- **B.** $\text{min} = 2$
- **C.** $\text{min} = 3$
- **D.** $\text{max} = 3$
- **E.** $\text{max} = 4$

**Correct answer:** B, E

---

## MLT W7 #130 Q8 — Question 8 / 11 (1 mark) — Multiple choice (select all that apply)

$p$ is the proportion of points with label 1 in some node in a decision tree. Which of the following statements are true? [MSQ]

![screenshot of Q8](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/screenshots/q08.png)

- **A.** As the value of $p$ increases from $0$ to $1$, the impurity of the node increases
- **B.** As the value of $p$ increases from $0$ to $1$, the impurity of the node decreases
- **C.** The impurity of the node does not depend on $p$
- **D.** $p = 0.5$ correspond to the case of maximum impurity

**Correct answer:** D

---

## MLT W7 #130 Q9 — Question 9 / 11 (1 mark) — Single choice

Consider a binary classification problem in which all data-points are in $\mathbb{R}^2$. The red points belong to class $+1$ and the green points belong to class $-1$. A linear classifier has been trained on this data. The decision boundary is given by the solid line.

![image](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/images/5715855549661184.png)

This classifier misclassifies four points. Which of the following could be a possible value for the weight vector?

![screenshot of Q9](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/screenshots/q09.png)

- **A.** $\begin{bmatrix} 1\\ 2 \end{bmatrix}$
- **B.** $\begin{bmatrix} -1\\ 2 \end{bmatrix}$
- **C.** $\begin{bmatrix} -1\\ -2 \end{bmatrix}$
- **D.** $\begin{bmatrix} 1\\ -2 \end{bmatrix}$

**Correct answer:** B

---

## MLT W7 #130 Q10 — Question 10 / 11 (1 mark) — Multiple choice (select all that apply)

Which of the following are valid decision regions for a decision tree classifier for datapoints in $\mathbb{R}^{2}$? The question in every internal node is of the form $f_k \leq \theta$. Both the features are positive real numbers.

![screenshot of Q10](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/screenshots/q10.png)

- **A.** ![image](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/images/5655764259569664.png)
- **B.** ![image](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/images/6435049702424576.png)
- **C.** ![image](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/images/5991353139855360.png)
- **D.** ![image](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/images/5300010105176064.png)

**Correct answer:** A, B, D

---

## MLT W7 #130 Q11 — Question 11 / 11 (1 mark) — Multiple choice (select all that apply)

Which of the following statements about entropy and information gain in decision-tree learning are correct?

![screenshot of Q11](courses/MLT_cs2007/week_07/worksheets/130_Week_7_-_Graded_Assignment_7/screenshots/q11.png)

- **A.** If a feature splits a node into perfectly pure children, its information gain at that node equals the entropy of that node.
- **B.** A node whose examples all belong to a single class has entropy 0 and needs no further splitting.
- **C.** Information gain can be negative if a split increases impurity.
- **D.** After a parent node is split into child nodes, no individual child node can have entropy greater than the parent node’s entropy.

**Correct answer:** A, B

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

![screenshot of Q1](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q01.png)


**Correct answer:** range: 0.71 – 0.73

---

## MLT W7 #131 Q2 — Question 2 / 13 (1 mark) — Typed answer (numeric / short text)

Plot the entropy of a node as a function of $p$, the proportion of data-points that belong to class $+1$.

![screenshot of Q2](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q02.png)


**Correct answer:** 1 1 mark Expected answer: 0 1 mark

---

## MLT W7 #131 Q3 — Question 3 / 13 (1 mark) — Typed answer (numeric / short text)

Write a function IG that accepts the following arguments:

E: entropy of the parent node Q
El: entropy of the left child L
Er: entropy of the right child R
gamma: proportion of data-points in left child

Use this function to compute the information gain for the parent node. Enter your answer correct to three decimal places.

![screenshot of Q3](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q03.png)


**Correct answer:** range: 0.03 – 0.04

---

## MLT W7 #131 Q4 — Question 4 / 13 (1 mark) — Single choice

Consider a decision stump with $1000$ data-points. Call the root node $Q$ and the left and right leaf nodes $L$ and $R$.

(1) The proportion of data-points that belong to class $+1$ in $Q$ is equal to $0.4$

(2) The proportion of points in the left node is equal to $0.7$, that is, $\gamma = 0.7$

(3) $q$ is the proportion of data-points that belong to class $+1$ in $L$

What are the minimum ($q_{\min}$) and maximum ($q_{\max}$) values of $q$?

![screenshot of Q4](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q04.png)

- **A.** $q_{\text{min}} = 0, q_{\text{max}} = 1$
- **B.** $q_{\text{min}} = 1, q_{\text{max}} = 1$
- **C.** $q_{\text{min}} = 0.1, q_{\text{max}} = 0.9$
- **D.** $q_{\text{min}} = 0.14, q_{\text{max}} = 0.57$

**Correct answer:** D

---

## MLT W7 #131 Q5 — Question 5 / 13 (1 mark) — Typed answer (numeric / short text)

Using the above information, plot the information gain of the root as a function of $q$, where $q \in [q_{\min}, q_{\max}]$. Record at least two interesting observations.

![screenshot of Q5](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q05.png)


**Correct answer:** 1 1 mark Expected answer: 0 1 mark

---

## MLT W7 #131 Q6 — Question 6 / 13 (1 mark) — Typed answer (numeric / short text)

We will work with the dataset X for the next five problems. Visualize the data using a scatter plot. Color the points that belong to class $+1$ using "green" and those that belong to class $0$ using "red".

![screenshot of Q6](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q06.png)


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

![screenshot of Q7](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q07.png)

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

![screenshot of Q8](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q08.png)

- **A.** There are $4$ internal nodes and $2$ leaf nodes
- **B.** There are $2$ internal nodes and $4$ leaf nodes
- **C.** There are $3$ internal nodes and $4$ leaf nodes.
- **D.** There are $3$ internal nodes and $2$ leaf nodes

**Correct answer:** C

---

## MLT W7 #131 Q9 — Question 9 / 13 (1 mark) — Single choice

Predict the label of the point $(3, 4)$.

![screenshot of Q9](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q09.png)

- **A.** red
- **B.** green

**Correct answer:** B

---

## MLT W7 #131 Q10 — Question 10 / 13 (1 mark) — Typed answer (numeric / short text)

Plot the decision boundary.

![screenshot of Q10](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q10.png)


**Correct answer:** 1 1 mark Expected answer: 0 1 mark

---

## MLT W7 #131 Q11 — Question 11 / 13 (1 mark) — Typed answer (numeric / short text)

Visualize the data using a scatter plot. Use red for class $0$ and green for class $1$.

![screenshot of Q11](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q11.png)


**Correct answer:** 1 1 mark Expected answer: 0 1 mark

---

## MLT W7 #131 Q12 — Question 12 / 13 (1 mark) — Single choice

Write a function predict that accepts the following arguments:

(1) X - feature matrix

(2) y - label vector

(3) x_test - test data-point

(4) k - number of neighbors

The function should return the prediction for the point x_test. Use this function to compute the predicted label for the point $(-3, -2)$ with $k = 10$.

![screenshot of Q12](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q12.png)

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

![screenshot of Q13](courses/MLT_cs2007/week_07/worksheets/131_Week_7_-_Programming_Assignment_1/screenshots/q13.png)


**Correct answer:** 1 1 mark Expected answer: 0 1 mark

---

