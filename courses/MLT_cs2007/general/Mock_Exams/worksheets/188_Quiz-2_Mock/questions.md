---
title: "Quiz-2 | Mock"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Mock Exams"
type: "Mock_Exams"
mode: "Practice"
deadline: "Dec 05, 2026 11:59 PM IST"
questions: 16
question_types: {"Single choice": 5, "Typed answer (numeric / short text)": 9, "Multiple choice (select all that apply)": 2}
answer_key: true
qid: "MLT W0 #188"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=279"
---

# Quiz-2 | Mock

**Course:** Sep 2026 - MLT · **Week:** Mock Exams · **Type:** Mock Exams · **Questions:** 16

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 1

Consider fitting a linear regression model (as stated below) for the following data:

| x | y || -1 | 1 | | 0 | -1 | | 2 | 1 |

## MLT W0 #188 Q1 — Question 1 / 16 (1 mark) — Single choice

Consider the following data {$(x_1, y_1), (x_2, y_2), (x_3, y_3)$}:

| x | y || 0 | 2 | | 2 | 2 | | 3 | 1 |

Assume that Leave one out cross validation is applied on this data.

Note: The model to be used is $y = w_0 + w_1x$.

What will be the weights obtained when ($x_2, y_2$) is used in the validation set?

![screenshot of Q1](screenshots/q01.png)

- **A.** ${w_0: 4, w_1: -1}$
- **B.** ${w_0: 2/5, w_1: 0}$
- **C.** ${w_0: 4, w_1: -2/5}$
- **D.** ${w_0: 2, w_1: -1/3}$

**Correct answer:** D

---

## Shared context

The information below is common to Questions 2 to 8

A decision stump is a decision tree that has exactly one question at the parent node (root) which then splits into two prediction nodes (leaves):

![image](images/4891438791786496.png)

Consider a decision stump for a binary classification problem that has $500$ data points at the parent node, out of which $200$ data points go into the left child. The number of data points that belong to class $1$ in the parent node is $300$. The number of data points that belong to class $1$ in the left child is $50$. The labels are in ${1, 0}$.

Note for calculations: Use $\log_2$ for all calculations that involve logarithms. For all questions, enter your answer correct to three decimal places. Use three decimal places even while calculating intermediate quantities.

## MLT W0 #188 Q2 — Question 2 / 16 (1 mark) — Typed answer (numeric / short text)

What is the label assigned to the left child? Enter $1$ or $0$.

![screenshot of Q2](screenshots/q02.png)


**Correct answer:** 0

---

## MLT W0 #188 Q3 — Question 3 / 16 (1 mark) — Typed answer (numeric / short text)

What is the entropy of the parent?

![screenshot of Q3](screenshots/q03.png)


**Correct answer:** range: 0.92 – 1

---

## MLT W0 #188 Q4 — Question 4 / 16 (1 mark) — Typed answer (numeric / short text)

What is the entropy of the left child?

![screenshot of Q4](screenshots/q04.png)


**Correct answer:** range: 0.80 – 0.83

---

## MLT W0 #188 Q5 — Question 5 / 16 (1 mark) — Typed answer (numeric / short text)

What is the entropy of the right child?

![screenshot of Q5](screenshots/q05.png)


**Correct answer:** range: 0.62 – 0.68

---

## MLT W0 #188 Q6 — Question 6 / 16 (1 mark) — Typed answer (numeric / short text)

What is the information gain corresponding to the question at the parent node?

![screenshot of Q6](screenshots/q06.png)


**Correct answer:** range: 0.21 – 0.29

---

## MLT W0 #188 Q7 — Question 7 / 16 (1 mark) — Multiple choice (select all that apply)

Consider the following dataset for a binary classification problem in $\mathbb{R}^{2}$.

$\begin{aligned} &\mathbf{x}_1 = \begin{bmatrix}1\\0\end{bmatrix}, y_1 = +1 \quad \quad \quad \quad \ \ \ \mathbf{x}_2 = \begin{bmatrix}0\\1\end{bmatrix}, y_2 = +1\\\\ &\mathbf{x}_3 = \begin{bmatrix}-1\\0\end{bmatrix}, y_3 = -1 \quad \quad \quad \quad \mathbf{x}_4 = \begin{bmatrix}0\\-1\end{bmatrix}, y_4 = -1 \end{aligned}$

Choose all linear classifiers that result in zero misclassifications on this dataset. Here, $\mathbf{w}$ is the weight vector for the linear classifier.

![screenshot of Q7](screenshots/q07.png)

- **A.** $\mathbf{w} = \begin{bmatrix} 1\\2 \end{bmatrix}$
- **B.** $\mathbf{w} = \begin{bmatrix} 10\\19 \end{bmatrix}$
- **C.** $\mathbf{w} = \begin{bmatrix} -1\\-4 \end{bmatrix}$
- **D.** $\mathbf{w} = \begin{bmatrix} -5\\3 \end{bmatrix}$
- **E.** $\mathbf{w} = \begin{bmatrix} 5\\-3 \end{bmatrix}$

**Correct answer:** A, B

---

## MLT W0 #188 Q8 — Question 8 / 16 (1 mark) — Typed answer (numeric / short text)

Suppose you have a three-class classification problem where class label $y \in {0, 1, 2}$ and each training example $x_i$ has 3 binary features $f_1, f_2, f_3 ∈ {0, 1}$. How many parameters do you need to know to classify an example using the Naive Bayes classifier?

![screenshot of Q8](screenshots/q08.png)


**Correct answer:** 11

---

## Shared context

The information below is common to Questions 9 to 11

Consider a naive Bayes model is trained on the following data matrix $X$ of shape $(d, n)$ and corresponding label vector $y$:

$X = \begin{bmatrix} 1 & 0 & 0& 0\\ 0 & 1 & 0& 0\\ 0& 1& 1& 0 \end{bmatrix} ~~~ y = [ 1~~~ 0 ~~~1~~ ~0]^T$

Assume that $\hat{p}$ and $\hat{p}^{y_i}_j$ are estimates for $P(y=1)$ and $P(f_j=1|y=y_i)$, respectively. Here, $f_i;~ i = 1, 2, 3$ is the $i^{th}$ feature. These parameters are estimated using MLE.

## MLT W0 #188 Q9 — Question 9 / 16 (1 mark) — Typed answer (numeric / short text)

What is the value of $\hat{p}_3^{0}$? Assume that no smoothing is done.

![screenshot of Q9](screenshots/q09.png)


**Correct answer:** 0.5

---

## MLT W0 #188 Q10 — Question 10 / 16 (1 mark) — Typed answer (numeric / short text)

What will be the predicted label for the point $[1~~ 0~~ 0]^T$? Assume that no smoothing is done.

![screenshot of Q10](screenshots/q10.png)


**Correct answer:** 1

---

## MLT W0 #188 Q11 — Question 11 / 16 (1 mark) — Single choice

You know the distribution $P(X, y)$ for a given dataset ${X, y}$. Can you always find the distribution $P(y|X)$ for the same dataset ${X, y}$?

![screenshot of Q11](screenshots/q11.png)

- **A.** Yes
- **B.** No

**Correct answer:** A

---

## MLT W0 #188 Q12 — Question 12 / 16 (1 mark) — Single choice

Consider a training data-set of $n$ points for a regression problem. Assume that the model is linear. Let $w_1$ and $w_2$ be the optimal weight vectors obtained from solving the following optimization problems:
                        $w_1 = \text{arg} \min_w\sum\limits_{i=0}^{n}(w^Tx_i - y_i)^2$
                        $w_2 = \text{arg} \min_w\sum\limits_{i=0}^{n}(w^Tx_i - y_i)^3$
Choose the most appropriate answer.

![screenshot of Q12](screenshots/q12.png)

- **A.** a. $w_1$ will generalize better than $w_2$ on the test data-set.
- **B.** b. $w_22$ will generalize better than $w_1$ on the test data-set.
- **C.** c. Both models will show identical performance on the test data-set.

**Correct answer:** A

---

## MLT W0 #188 Q13 — Question 13 / 16 (1 mark) — Single choice

A linear regression model trained on a dataset $X \in \mathbb{R}^{d\times n}$ achieves zero training error for any label vector $y$. Which of the following options will necessarily hold true? Here $I$ denotes identity matrix of an appropriate size.

![screenshot of Q13](screenshots/q13.png)

- **A.** The rank of $X$ is $n$.
- **B.** b. $X^T(XX^T)^{-1}X = I$
- **C.** c. $(XX^T)^{-1}Xy $ is a vector of all ones.
- **D.** d. $(XX^T)^{-1}Xy $ is a vector of all zeros.

**Correct answer:** A

---

## MLT W0 #188 Q14 — Question 14 / 16 (1 mark) — Typed answer (numeric / short text)

Gaussian kernel regression with parameter $\sigma^2 = \frac{1}{2}$ was applied to the following dataset with two features:
$X = \begin{bmatrix} 1 & 0 & 1 & 0\\ 0 & 1 & 1 & 0 \end{bmatrix}, ~~~~~~~~~~~~~~~~~~~~~ y = \begin{bmatrix} 2.1 & 1 & 2& 1.2 \end{bmatrix}^T$ 
The weight vector can be written as $w = \phi(X)\alpha$, where $\phi$ is the transformation mapping corresponding to the kernel. The vector $\alpha$ is given by $\begin{bmatrix} 2.1 & -2.1 & 3& 0 \end{bmatrix}^T$ which is obtained as $(K)^{-1}y$, where $K$ is the kernel matrix. What will be the prediction for point $\begin{bmatrix} 1& 1 \end{bmatrix}^T$?

![screenshot of Q14](screenshots/q14.png)


**Correct answer:** 3

---

## MLT W0 #188 Q15 — Question 15 / 16 (1 mark) — Single choice

For a data set with 5000 data points and 500 features, I divide my dataset into training and testing part where I took $25\%$ of my data as test data and rest as training data. I started training model on training data, how many models will be trained during Leave-One-Out cross-validation?

![screenshot of Q15](screenshots/q15.png)

- **A.** a. 500
- **B.** b.5000
- **C.** c. 1250
- **D.** d. 3750

**Correct answer:** D

---

## MLT W0 #188 Q16 — Question 16 / 16 (1 mark) — Multiple choice (select all that apply)

Which of the following statements is/are true regarding solution of Ridge regression problem ?

![screenshot of Q16](screenshots/q16.png)

- **A.** a. If there are multiple $w$ solutions for minimizing mean square error, then $w_R$ will be the one with the least norm.
- **B.** b. If there are multiple $w$ solutions for minimizing mean square error, then $w_R$ will be the one with highest norm.
- **C.** c. Prior for $w$ is $N(0, \gamma^2 I)$ and $(y_i \mid x_i) \sim N(w^Tx_i, \sigma^2)$
- **D.** d. Prior for $w$ is $N(1, \gamma^2 I)$ and $(y_i \mid x_i) \sim N(0, \sigma^2)$

**Correct answer:** A, C

---
