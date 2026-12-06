---
title: "Practice assignment 1 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 1"
type: "Practice"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 13
question_types: {"Single choice": 8, "Code / long answer": 2, "Multiple choice (select all that apply)": 3}
answer_key: false
qid: "MLT W1 #029"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=46"
---

# Practice assignment 1 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 1 · **Type:** Practice · **Questions:** 13

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W1 #029 Q1 — Question 1 / 13 (1 mark) — Single choice

An image is a collection of pixels. A pixel is stored as a float value and typically occupies 4 bytes of memory. Consider a dataset of $1000$ images, where each image has dimensions $100 \times 100$. Approximately, how much memory does the entire dataset occupy?

![screenshot of Q1](screenshots/q01.png)

- **A.** 4 KB
- **B.** 4 MB
- **C.** 40 MB
- **D.** 4 GB

---

## MLT W1 #029 Q2 — Question 2 / 13 (1 mark) — Code / long answer

Consider a dataset that has $100$ points that belong to $\mathbb{R}^3$. All of them are found to lie on a line that passes through the origin. We use a unit vector along the line as a representative and the coefficients with respect to it to represent the individual data-points. Compute the percentage decrease in the size of the dataset if we move to this new representation. Assume that it takes one unit of space to store one feature. Enter your answer correct to two decimal places; it should be in the range $[0, 100]$.

![screenshot of Q2](screenshots/q02.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W1 #029 Q3 — Question 3 / 13 (1 mark) — Single choice

Common Data for questions (3) and (4)

Consider the following dataset that has four points, all of which lie on a line:

$S = \left \{ \begin{bmatrix} 0\\ 0 \end{bmatrix},\quad \begin{bmatrix} 3\\ 4 \end{bmatrix},\quad \begin{bmatrix} 6\\ 8 \end{bmatrix},\quad \begin{bmatrix} 1/5\\ 4/15 \end{bmatrix} \right\}$

Answer questions (3), (4) and (5) based on this data. The statement of questions-(3) is given below the horizontal line.

Among the vectors given below, choose a representative that has unit length.

![screenshot of Q3](screenshots/q03.png)

- **A.** $\begin{bmatrix} 3\\ 4 \end{bmatrix}$
- **B.** $\begin{bmatrix} 1/15\\ 4/15 \end{bmatrix}$
- **C.** $\begin{bmatrix} 3/5\\ 4/5 \end{bmatrix}$
- **D.** $\begin{bmatrix} 1\\ 1 \end{bmatrix}$

---

## MLT W1 #029 Q4 — Question 4 / 13 (1 mark) — Single choice

With respect to the representative in the previous question, compute the coefficients for these four points. The $i^{th}$ element from the left in each option is the coefficient for the $i^{th}$ element from the left in the set $S$.

![screenshot of Q4](screenshots/q04.png)

- **A.** $\{0,\quad 5,\quad 10,\quad 1/3 \}$
- **B.** $\{0,\quad 1,\quad 2,\quad 1/3 \}$
- **C.** $\{0,\quad 5,\quad 10,\quad 3 \}$
- **D.** $\{0,\quad 1,\quad 10,\quad 1/3 \}$

---

## MLT W1 #029 Q5 — Question 5 / 13 (1 mark) — Single choice

Common Data for questions (5) to (7)

Consider the following image. $P$ is a point in 2D space. $Q$ is a proxy for this point on a line passing through the origin. The image is drawn to scale.

![image](images/5869041061199872.png)

Answer questions (5), (6) and (7) that follow. The statement of question-(5) is given below the horizontal line.

Which of the following is the error vector?

![screenshot of Q5](screenshots/q05.png)

- **A.** $\overrightarrow{OP}$
- **B.** $\overrightarrow{OQ}$
- **C.** $\overrightarrow{QP}$

---

## MLT W1 #029 Q6 — Question 6 / 13 (1 mark) — Single choice

Is $Q$ the "best" representation of $P$ on the line?

![screenshot of Q6](screenshots/q06.png)

- **A.** Yes
- **B.** No

---

## MLT W1 #029 Q7 — Question 7 / 13 (1 mark) — Multiple choice (select all that apply)

If $Q^{\prime}$ is the "best" representation of $P$ on the line, then which of the following statements are true? Notation: $|\overrightarrow{AB}|$ is the length of the vector $\overrightarrow{AB}$.

![screenshot of Q7](screenshots/q07.png)

- **A.** $|\overrightarrow{QP}| < |\overrightarrow{Q^{\prime}P}|$
- **B.** $|\overrightarrow{Q^{\prime}P}| < |\overrightarrow{QP}|$
- **C.** $|\overrightarrow{QQ^{\prime}}| = 0$
- **D.** $|\overrightarrow{QQ^{\prime}}| > 0$

---

## MLT W1 #029 Q8 — Question 8 / 13 (1 mark) — Single choice

Is the following statement true or false?

The projection of $\mathbf{x}$ onto $\mathbf{w}$ was derived to be $(\mathbf{x}^T \mathbf{w}) \mathbf{w}$, where $\mathbf{w}$ is a unit vector. Since this derivation was done for the special case of 2D vectors, this formula is not applicable in the general case of $d$-dimensional vectors.

![screenshot of Q8](screenshots/q08.png)

- **A.** True
- **B.** False

---

## MLT W1 #029 Q9 — Question 9 / 13 (1 mark) — Single choice

Consider a mean-centered dataset of $n$ points where each point belongs to $\mathbb{R}^{d}$. $\mathbf{w_1}, \cdots, \mathbf{w_k}$ are the first $k$ principal components obtained by running PCA on the dataset, where $k < d$. The following relationship is observed:

$\mathbf{x}_i - \bigg[ \sum \limits_{j = 1}^{k}(\mathbf{x}_i^T\mathbf{w}_j)\mathbf{w}_j \bigg] = 0, \quad 1 \leq i \leq n$

Which of the following statement about the dataset is true?

![screenshot of Q9](screenshots/q09.png)

- **A.** The dataset lies in a $d$-dimensional subsapce of $\mathbb{R}^{n}$
- **B.** The dataset lies in a $k$-dimensional subspace of $\mathbb{R}^{d}$
- **C.** The dataset lies in a $d$-dimensional subspace of $\mathbb{R}^{k}$
- **D.** The dataset lies in a $k$-dimensional subspace of $\mathbb{R}^{n}$

---

## MLT W1 #029 Q10 — Question 10 / 13 (1 mark) — Single choice

In the context of PCA, given $n$ data-points in $\mathbb{R}^{d}$ that are mean-centered, after estimating $\mathbf{w_1}$ in the first round, what is the mean of the residues?

![screenshot of Q10](screenshots/q10.png)

- **A.** $\mathbf{w}_1$
- **B.** $\mathbf{0}$

---

## MLT W1 #029 Q11 — Question 11 / 13 (1 mark) — Multiple choice (select all that apply)

Consider two ways of representing $n$ datapoints that belong to $\mathbb{R}^{d}$ in the form of a matrix:

Approach-1: A matrix $\mathbf{X_1}$ of dimension $n \times d$

Approach-2: A matrix $\mathbf{X_2}$ of dimension $d \times n$

Assume that the dataset is mean-centered. Select all correct expressions for the covariance matrix.

![screenshot of Q11](screenshots/q11.png)

- **A.** $\cfrac{1}{n} \mathbf{X}_1^T \mathbf{X}_1$
- **B.** $\cfrac{1}{n} \mathbf{X}_2^T \mathbf{X}_2$
- **C.** $\cfrac{1}{n} \mathbf{X}_1 \mathbf{X}_1^T$
- **D.** $\cfrac{1}{n} \mathbf{X}_2 \mathbf{X}_2^T$

---

## MLT W1 #029 Q12 — Question 12 / 13 (1 mark) — Code / long answer

Consider a mean-centered dataset obtained from the banking domain that has $100$ data-points, each of which is described by $7$ features. The dataset is represented as a $100 \times 7$ matrix, $\mathbf{X}$. You run PCA on this dataset and observe that the residues vanish completely after $k$ iterations.

A little later, a domain expert makes the following observations. If $\mathbf{c}_i$ represents the $i^{th}$column of $\mathbf{X}$, then:

(1) The set of vectors ${\mathbf{c}_1, \mathbf{c}_2, \mathbf{c}_3, \mathbf{c}_4}$ are linearly independent.
(2) The following relations are satisfied:
(a) $\mathbf{c}_5 = \mathbf{c}_1 + \mathbf{c}_3$
(b) $\mathbf{c}_6 = 2\mathbf{c}_3 - 3\mathbf{c}_4$
(c) $\mathbf{c}_7 = \mathbf{c}_2 + 3\mathbf{c}_4$

What is the value of $k$? Assume that the dataset is already mean-centered.

![screenshot of Q12](screenshots/q12.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W1 #029 Q13 — Question 13 / 13 (1 mark) — Multiple choice (select all that apply)

Consider the following image:

![image](images/5894494312464384.png)

Here, $\mathbf{w}$ is a vector and $L$ is a line perpendicular to $\mathbf{w}$ that passes through the origin. $R_1$ and $R_2$ are two regions on either side of the line $L$. If $\mathbf{x}$ is an arbitrary vector in the plane, select all correct statements.

![screenshot of Q13](screenshots/q13.png)

- **A.** $R_1: \mathbf{w}^T \mathbf{x} > 0$
- **B.** $R_2: \mathbf{w}^T \mathbf{x} > 0$
- **C.** $R_1: \mathbf{w}^T \mathbf{x} < 0$
- **D.** $R_2: \mathbf{w}^T \mathbf{x} < 0$
- **E.** $L: \mathbf{w}^T \mathbf{x} = 0$

---
