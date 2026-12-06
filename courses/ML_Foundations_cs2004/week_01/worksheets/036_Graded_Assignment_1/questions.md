---
title: "Graded Assignment 1"
course: "Sep 2026 - ML Foundations"
course_code: "ns_26t3_cs2004"
week: "Week 1"
type: "Graded"
mode: "Graded"
deadline: "Oct 11, 2026 11:59 PM IST"
questions: 18
question_types: {"Single choice": 9, "Multiple choice (select all that apply)": 2, "Typed answer (numeric / short text)": 7}
answer_key: true
qid: "ML W1 #036"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=57"
---

# Graded Assignment 1

**Course:** Sep 2026 - ML Foundations · **Week:** Week 1 · **Type:** Graded · **Questions:** 18

**Answer key:** included (from the portal's Review page)

## ML W1 #036 Q1 — Question 1 / 18 (1 mark) — Single choice

$[2, 4, -5]$ belongs to which of the following?

![screenshot of Q1](screenshots/q01.png)

- **A.** $\mathbb{R}$
- **B.** $\mathbb{R}^+$
- **C.** Both $\mathbb{R}^+$ and $\mathbb{R}^-$
- **D.** $\mathbb{R}^3$

**Correct answer:** D

---

## ML W1 #036 Q2 — Question 2 / 18 (1 mark) — Single choice

Which of the following may not be an appropriate choice of loss function for regression?

![screenshot of Q2](screenshots/q02.png)

- **A.** $\cfrac{1}{n} \cdot \sum \limits_{i=1}^{n}(f(x_i)-y_i)^2$
- **B.** $\cfrac{1}{n} \cdot \sum \limits_{i=1}^{n} |f(x_i)-y_i|$
- **C.** $\cfrac{1}{n} \cdot \sum \limits_{i=1}^{n} \mathbf{1} \left[f(x_i) \neq y_i\right]$

**Correct answer:** C

---

## ML W1 #036 Q3 — Question 3 / 18 (1 mark) — Single choice

Identify which of the following requires use of classification technique.

![screenshot of Q3](screenshots/q03.png)

- **A.** Predicting the amount of rainfall in May 2022 in North India based on precipitation data of the year 2021.
- **B.** Predicting the price of a land based on its area and distance from the market.
- **C.** Predicting whether an email is spam or not.
- **D.** Predicting the number of Covid cases on a given day based on previous month data.

**Correct answer:** C

---

## ML W1 #036 Q4 — Question 4 / 18 (1 mark) — Multiple choice (select all that apply)

Mark all correct statements in the following. Note that 1[statement] is the indicator function which evaluates to 1 if the statement is true and 0 if it is false.

![screenshot of Q4](screenshots/q04.png)

- **A.** 1[355%2 = 1] = 1
- **B.** 1[788%2 = 1] = 0
- **C.** 1[355%2 = 0] = 1
- **D.** 1[788%2 = 0] = 1

**Correct answer:** A, B, D

---

## ML W1 #036 Q5 — Question 5 / 18 (1 mark) — Single choice

Which of the following is false regarding supervised and unsupervised machine learning?

![screenshot of Q5](screenshots/q05.png)

- **A.** Unsupervised machine learning helps you to find different kinds of unknown patterns in data.
- **B.** Regression and classification are two types of supervised machine learning techniques while clustering and density estimation are two types of unsupervised learning.
- **C.** In unsupervised learning model, the data contains both input and output variables while in supervised learning model, the data contains only input data

**Correct answer:** C

---

## ML W1 #036 Q6 — Question 6 / 18 (1 mark) — Single choice

The output of regression model is

![screenshot of Q6](screenshots/q06.png)

- **A.** is discrete
- **B.** is continuous and always within a finite range.
- **C.** is continuous with any range.
- **D.** may be discrete or continuous.

**Correct answer:** C

---

## ML W1 #036 Q7 — Question 7 / 18 (1 mark) — Multiple choice (select all that apply)

Which of the following is/are supervised learning task(s)?

![screenshot of Q7](screenshots/q07.png)

- **A.** Making different groups of customers based on their purchase history.
- **B.** Predicting whether a loan client may default or not based on previous credit history.
- **C.** Grouping similar Wikipedia articles as per their content.
- **D.** Estimating the revenue of a company for a given year based on number of items sold.

**Correct answer:** B, D

---

## ML W1 #036 Q8 — Question 8 / 18 (1 mark) — Single choice

Which of the following is used for predicting a continuous target variable?

![screenshot of Q8](screenshots/q08.png)

- **A.** Classification
- **B.** Regression
- **C.** Density Estimation
- **D.** Dimensionality Reduction

**Correct answer:** B

---

## ML W1 #036 Q9 — Question 9 / 18 (1 mark) — Single choice

Consider the following: “The is _____ used to fit the model; the _____ is used for model selection; the _____ is used for computing the generalization error.” Which of the following will fill the above blanks correctly?

![screenshot of Q9](screenshots/q09.png)

- **A.** Test set; Validation set; training set
- **B.** Training set; Test set; Validation set
- **C.** Training set; Validation set; Test set
- **D.** Test set; Training set; Validation set

**Correct answer:** C

---

## ML W1 #036 Q10 — Question 10 / 18 (1 mark) — Single choice

Consider the following loss functions:

$\dfrac{1}{n}\sum_{i=1}^{n}-log(P(X^i))$
$\dfrac{1}{n}\sum_{i=1}^{n}||g(f(X^i))-X^i||^2$
$\dfrac{1}{n}\sum_{i=1}^{n}(f(X^i)-Y^i)^2$
$\dfrac{1}{n}\sum_{i=1}^{n}\mathbf{1}(f(X^i)\neq Y^i)$

The above loss functions pertain to which of the following ML techniques (in that order)?

![screenshot of Q10](screenshots/q10.png)

- **A.** Dimensionality Reduction, Regression, Classification, Density Estimation
- **B.** Dimensionality Reduction, Classification, Density Estimation, Regression
- **C.** Density Estimation, Dimensionality Reduction, Regression, Classification
- **D.** Classification, Density Estimation, Dimensionality Reduction, Regression
- **E.** Classification, Dimensionality Reduction, Regression, Density Estimation

**Correct answer:** C

---

## Shared context

The information below is common to Questions 11 to 12
Consider the below information and answer the questions (11 & 12)

Compute the loss when Pair 1 and Pair 2 (shown below) are used for dimensionality reduction for the data given in the following Table:

![image](images/5313651256852480.png)
Consider the loss function to be $\dfrac{1}{n}\sum_{i=1}^{n}{||g(f(x^i))-x^i||}^2$.

Pair 1: $f(x)=(x_1-x_2)$, $g(u)=[u/2,u/2]$,
Pair 2: $f(x)=(x_1+x_2)/2$, $g(u)=[u/2,u/2]$

Here f(x) is the encoder function and g(x) is the decoder function.

## ML W1 #036 Q11 — Question 11 / 18 (1 mark) — Typed answer (numeric / short text)

Loss for pair 1:

![screenshot of Q11](screenshots/q11.png)


**Correct answer:** range: 15 – 16

---

## ML W1 #036 Q12 — Question 12 / 18 (1 mark) — Typed answer (numeric / short text)

Loss for pair 2:

![screenshot of Q12](screenshots/q12.png)


**Correct answer:** range: 3.61 – 4

---

## ML W1 #036 Q13 — Question 13 / 18 (1 mark) — Single choice

Consider the following 4 training examples. We want to learn a function

![image](images/5831297559691264.png)

$f(x) = ax + b$ which is parameterized by $(a,b)$. Using average squared error as the loss function, which of the following parameters would be best to model the given data?

![screenshot of Q13](screenshots/q13.png)

- **A.** (1, 1)
- **B.** (1, 2)
- **C.** (2, 1)
- **D.** (2, 2)

**Correct answer:** A

---

## Shared context

The information below is common to Questions 14 to 15
Consider the below information and answer the questions (14 & 15)

Consider the following input data points:
![image](images/5763856104161280.png)
What will be the amount of loss when the functions $g = 3x_1+1$ and $h=2x_1+2$ are used to represent the regression line. Consider the average squared error as loss function.

## ML W1 #036 Q14 — Question 14 / 18 (1 mark) — Typed answer (numeric / short text)

Loss for g:

![screenshot of Q14](screenshots/q14.png)


**Correct answer:** range: 2.82 – 3.11

---

## ML W1 #036 Q15 — Question 15 / 18 (1 mark) — Typed answer (numeric / short text)

Loss for h:

![screenshot of Q15](screenshots/q15.png)


**Correct answer:** range: 11.32 – 12.52

---

## Shared context

The information below is common to Questions 16 to 17
Consider the below information and answer the questions (16 & 17)

Consider the following input data points:

$ \begin{array}{c|c} \textbf{X} & y \\ \hline [\, 4,2 ]\, & +1\\ [\, 8,4 ]\, & +1\\ [\, 2,6 ]\, & -1\\ [\, 4,10 ]\, & -1\\ [\, 10,2 ]\, & +1 \\ [\, 12,8 ]\, & -1 \\ \end{array} $
What will be the average misclassification error when the functions $g(X) = sign(x_1 - x_2 -2)$ and $h(X)=sign(x_1 + x_2 -10)$ are used to classify the data points into classes $+1$ or $-1$.

## ML W1 #036 Q16 — Question 16 / 18 (1 mark) — Typed answer (numeric / short text)

Loss for g:

![screenshot of Q16](screenshots/q16.png)


**Correct answer:** range: 0.158 – 0.175

---

## ML W1 #036 Q17 — Question 17 / 18 (1 mark) — Typed answer (numeric / short text)

Loss for h:

![screenshot of Q17](screenshots/q17.png)


**Correct answer:** range: 0.475 – 0.525

---

## ML W1 #036 Q18 — Question 18 / 18 (1 mark) — Typed answer (numeric / short text)

$f(x_1,x_2,x_3)=\frac{x_1+2x_2}{2}$ is used as encoder function and $g(u)=[u,2u,3u]$ is used as decoder function for dimensionality reduction of following data set.

![image](images/5143398853902336.png)
Give the reconstruction error for this encoder decoder pair. The reconstruction error is the mean of the squared distance between actual input and reconstructed input.

![screenshot of Q18](screenshots/q18.png)


**Correct answer:** range: 32.78 – 36.22

---
