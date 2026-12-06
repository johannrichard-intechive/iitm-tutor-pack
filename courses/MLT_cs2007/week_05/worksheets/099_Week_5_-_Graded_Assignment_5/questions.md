---
title: "Week 5 - Graded Assignment 5"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 5"
type: "Graded"
mode: "Graded"
deadline: "Nov 11, 2026 11:59 PM IST"
questions: 12
question_types: {"Single choice": 7, "Typed answer (numeric / short text)": 4, "Multiple choice (select all that apply)": 1}
answer_key: true
qid: "MLT W5 #099"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=120"
---

# Week 5 - Graded Assignment 5

**Course:** Sep 2026 - MLT · **Week:** Week 5 · **Type:** Graded · **Questions:** 12

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 2

(1) In the following assignment, $X$ denotes the data matrix of shape $(d, n)$ where $d$ and $n$ are the number of features and samples, respectively.

(2) $x_i$ denotes the $i^{th}$ sample and $y_i$ denotes the corresponding label.

(3) $w$ denotes the weight vector (parameter) in the linear regression model.

## MLT W5 #099 Q1 — Question 1 / 12 (1 mark) — Single choice

An ML engineer comes up with two different models for the same dataset. The performances of these two models on the training dataset and test dataset are as follows:

Model 1: Training error = $0.9$; Test error = $0.1$
Model 2: Training error = $0.1$; Test error = $10$

Which model you would select?

![screenshot of Q1](screenshots/q01.png)

- **A.** Model 1
- **B.** Model 2

**Correct answer:** A

---

## MLT W5 #099 Q2 — Question 2 / 12 (1 mark) — Single choice

Consider a model $h$ for a given $d$-dimensional training data points ${x_1, x_2, ..., x_n}$ and corresponding labels ${y_1, y_2, ..., y_n}$ as follows:

$h: \mathbb{R}^d \rightarrow \mathbb{R}\\ h(x_i) = \overline y$

where $\overline y$ is the average of all the labels. Which of the following error function will always give the zero training error for the above model?

![screenshot of Q2](screenshots/q02.png)

- **A.** $\sum\limits_{i=1}^{n}(h(x_i) - y_i)^2$
- **B.** $\sum\limits_{i=1}^{n}| (h(x_i)-y_i)|$
- **C.** $\sum\limits_{i=1}^{n} (h(x_i)-y_i)$
- **D.** $\sum\limits_{i=1}^{n} (h(x_i)-y_i)^3$

**Correct answer:** C

---

## Shared context

The information below is common to Questions 3 to 5

Common Data for Questions 3 & 4

Consider the following dataset with one feature

$ \begin{array}{ll} x_1 & label(y) \\ -1 & 5 \\ 0 & 7 \\ 1 & 6 \end{array} $

## MLT W5 #099 Q3 — Question 3 / 12 (1 mark) — Typed answer (numeric / short text)

We want to fit a linear regression model of the form $y_i = w^Tx_i$. Assume that the initial weight vector is $w = [2]$. What will be the weight after one iteration using the gradient descent algorithm assuming squared loss function? Assume the learning rate is $\eta = 1$.

![screenshot of Q3](screenshots/q03.png)


**Correct answer:** -4

---

## MLT W5 #099 Q4 — Question 4 / 12 (1 mark) — Typed answer (numeric / short text)

If we stop the algorithm at the weight calculated in question 1, what will be the prediction for the data point $x_1 = -2$?

![screenshot of Q4](screenshots/q04.png)


**Correct answer:** 8

---

## MLT W5 #099 Q5 — Question 5 / 12 (1 mark) — Single choice

Assume that $w^t$ denotes the updated weight after the $t^{th}$ iteration in the stochastic gradient descent. At each step, a random sample of the data points is considered for weight update. What will be the final weight $w$ after $T$ iterations?

![screenshot of Q5](screenshots/q05.png)

- **A.** $w^T$
- **B.** $w^1+w^2+...+w^T$
- **C.** $\dfrac{1}{T}\sum\limits_{i=1}^{T}w^i$
- **D.** any of the $w^t$

**Correct answer:** C

---

## Shared context

The information below is common to Questions 6 to 10

Common data for questions 6 and 7

Kernel regression with a polynomial kernel of degree two is applied on a data set ${X, y}$. Let the weight vector be

$w = X[0.3, 1.6, 4.2, -0.5, 0.9]$

## MLT W5 #099 Q6 — Question 6 / 12 (1 mark) — Typed answer (numeric / short text)

Which data point plays the most important role in predicting the outcome for an unseen data point? Write the data point index as per matrix $X$ assuming indices start from 1.

![screenshot of Q6](screenshots/q06.png)


**Correct answer:** 3

---

## MLT W5 #099 Q7 — Question 7 / 12 (1 mark) — Typed answer (numeric / short text)

What will be the prediction for the data point $[0, 0, 0, 0, 0]^T$?

![screenshot of Q7](screenshots/q07.png)


**Correct answer:** 6.5

---

## MLT W5 #099 Q8 — Question 8 / 12 (1 mark) — Single choice

If $w^{\ast}$ be the solution to the optimization problem of the linear regression model, which of the following expression is always correct?

![screenshot of Q8](screenshots/q08.png)

- **A.** $y^TX^Tw^{\ast} = 0$
- **B.** $(y-X^Tw^{\ast})^T(X^Tw^{\ast}) = 0$
- **C.** $(X^Tw^{\ast})(X^Tw^{\ast}) = 0$
- **D.** $y-X^Tw^{\ast} = 0$

**Correct answer:** B

---

## MLT W5 #099 Q9 — Question 9 / 12 (1 mark) — Single choice

The gradient descent with a constant learning rate of $\eta = 1$ for a convex function starts oscillating around the local minima. What should be the ideal response in this case?

![screenshot of Q9](screenshots/q09.png)

- **A.** Increase the value of $\eta$
- **B.** Decrease the value of $\eta$

**Correct answer:** B

---

## MLT W5 #099 Q10 — Question 10 / 12 (1 mark) — Single choice

Is the following statement true or false?

Error in the linear regression model is assumed to have constant variance.

![screenshot of Q10](screenshots/q10.png)

- **A.** True
- **B.** False

**Correct answer:** A

---

## MLT W5 #099 Q11 — Question 11 / 12 (1 mark) — Single choice

A student $P$ minimizes the SSE loss:

$$L(w) = \frac{1}{2}\sum_{i=1}^n \left(w^{\mathsf{T}}x_i - y_i\right)^2,$$

A student $Q$ minimizes the MSE loss:

$$L'(w) = \frac{1}{2n}\sum_{i=1}^n \left(w^{\mathsf{T}}x_i - y_i\right)^2,$$

Both use gradient descent with the same learning rate $\eta$ from the same $w_0$. Choose the correct option.

![screenshot of Q11](screenshots/q11.png)

- **A.** They converge to different minimizers, because the losses differ.
- **B.** They converge to the same minimizer, but $Q$'s steps are $n$ times smaller.
- **C.** They converge to the same minimizer, and their iterates coincide at every step.
- **D.** They converge to the same minimizer, but $Q$'s steps are $n$ times larger.

**Correct answer:** B

---

## MLT W5 #099 Q12 — Question 12 / 12 (1 mark) — Multiple choice (select all that apply)

A dataset has $n = 3$ data points and $d = 2$ features. The two feature vectors are:

$$f_1 = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}, \qquad f_2 = \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix}.$$

For which label vectors $y$ is the linear model $f(x) = w^{\mathsf{T}}x$ guaranteed to achieve exactly zero training error?

![screenshot of Q12](screenshots/q12.png)

- **A.** $y = [\,1,\ 2,\ 3\,]^{\mathsf{T}}$
- **B.** $y = [\,1,\ 2,\ 4\,]^{\mathsf{T}}$
- **C.** $y = [\,2,\ 1,\ 4\,]^{\mathsf{T}}$
- **D.** $y = [\,0,\ 0,\ 1\,]^{\mathsf{T}}$

**Correct answer:** A

---
