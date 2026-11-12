# Sep 2026 - ML Foundations (ns_26t3_cs2004) — all saved questions



# AQ1.2: Activity Questions 2 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Section:** Week 1 · **Type:** Activity Questions · **Questions:** 2

## Question 1 / 2  (1 mark) — Single choice

Which of these is better suited to be solved using regression?

- **A.** The price of a house based on its area and distance from metro.
- **B.** Whether or not a house is closer than 5 KMs to metro based on its price and area.

**Correct answer:** A

---

## Question 2 / 2  (1 mark) — Single choice

Regression is used when the output variable is:

- **A.** Continuous
- **B.** Discrete
- **C.** of any type
- **D.** Categorical

**Correct answer:** A

---



# Graded Assignment 1

**Course:** Sep 2026 - ML Foundations · **Section:** Week 1 · **Type:** Graded · **Questions:** 18

## Question 1 / 18  (1 mark) — Single choice

$[2, 4, -5]$ belongs to which of the following?

- **A.** $\mathbb{R}$
- **B.** $\mathbb{R}^+$
- **C.** Both $\mathbb{R}^+$ and $\mathbb{R}^-$
- **D.** $\mathbb{R}^3$

**Correct answer:** D

---

## Question 2 / 18  (1 mark) — Single choice

Which of the following may not be an appropriate choice of loss function for regression?

- **A.** $\cfrac{1}{n} \cdot \sum \limits_{i=1}^{n}(f(x_i)-y_i)^2$
- **B.** $\cfrac{1}{n} \cdot \sum \limits_{i=1}^{n} |f(x_i)-y_i|$
- **C.** $\cfrac{1}{n} \cdot \sum \limits_{i=1}^{n} \mathbf{1} \left[f(x_i) \neq y_i\right]$

**Correct answer:** C

---

## Question 3 / 18  (1 mark) — Single choice

Identify which of the following requires use of classification technique.

- **A.** Predicting the amount of rainfall in May 2022 in North India based on precipitation data of the year 2021.
- **B.** Predicting the price of a land based on its area and distance from the market.
- **C.** Predicting whether an email is spam or not.
- **D.** Predicting the number of Covid cases on a given day based on previous month data.

**Correct answer:** C

---

## Question 4 / 18  (1 mark) — Multiple choice (select all that apply)

Mark all correct statements in the following. Note that 1[statement] is the indicator function which evaluates to 1 if the statement is true and 0 if it is false.

- **A.** 1[355%2 = 1] = 1
- **B.** 1[788%2 = 1] = 0
- **C.** 1[355%2 = 0] = 1
- **D.** 1[788%2 = 0] = 1

**Correct answer:** A, B, D

---

## Question 5 / 18  (1 mark) — Single choice

Which of the following is false regarding supervised and unsupervised machine learning?

- **A.** Unsupervised machine learning helps you to find different kinds of unknown patterns in data.
- **B.** Regression and classification are two types of supervised machine learning techniques while clustering and density estimation are two types of unsupervised learning.
- **C.** In unsupervised learning model, the data contains both input and output variables while in supervised learning model, the data contains only input data

**Correct answer:** C

---

## Question 6 / 18  (1 mark) — Single choice

The output of regression model is

- **A.** is discrete
- **B.** is continuous and always within a finite range.
- **C.** is continuous with any range.
- **D.** may be discrete or continuous.

**Correct answer:** C

---

## Question 7 / 18  (1 mark) — Multiple choice (select all that apply)

Which of the following is/are supervised learning task(s)?

- **A.** Making different groups of customers based on their purchase history.
- **B.** Predicting whether a loan client may default or not based on previous credit history.
- **C.** Grouping similar Wikipedia articles as per their content.
- **D.** Estimating the revenue of a company for a given year based on number of items sold.

**Correct answer:** B, D

---

## Question 8 / 18  (1 mark) — Single choice

Which of the following is used for predicting a continuous target variable?

- **A.** Classification
- **B.** Regression
- **C.** Density Estimation
- **D.** Dimensionality Reduction

**Correct answer:** B

---

## Question 9 / 18  (1 mark) — Single choice

Consider the following: “The is _____ used to fit the model; the _____ is used for model selection; the _____ is used for computing the generalization error.” Which of the following will fill the above blanks correctly?

- **A.** Test set; Validation set; training set
- **B.** Training set; Test set; Validation set
- **C.** Training set; Validation set; Test set
- **D.** Test set; Training set; Validation set

**Correct answer:** C

---

## Question 10 / 18  (1 mark) — Single choice

Consider the following loss functions:

$\dfrac{1}{n}\sum_{i=1}^{n}-log(P(X^i))$
$\dfrac{1}{n}\sum_{i=1}^{n}||g(f(X^i))-X^i||^2$
$\dfrac{1}{n}\sum_{i=1}^{n}(f(X^i)-Y^i)^2$
$\dfrac{1}{n}\sum_{i=1}^{n}\mathbf{1}(f(X^i)\neq Y^i)$

The above loss functions pertain to which of the following ML techniques (in that order)?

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

![image](images/Screenshot_20from_202021-08-30_2010-02-44.png)
Consider the loss function to be $\dfrac{1}{n}\sum_{i=1}^{n}{||g(f(x^i))-x^i||}^2$.

Pair 1: $f(x)=(x_1-x_2)$, $g(u)=[u/2,u/2]$,
Pair 2: $f(x)=(x_1+x_2)/2$, $g(u)=[u/2,u/2]$

Here f(x) is the encoder function and g(x) is the decoder function.

## Question 11 / 18  (1 mark) — Typed answer (numeric / short text)

Loss for pair 1:


**Correct answer:** range: 15 – 16

---

## Question 12 / 18  (1 mark) — Typed answer (numeric / short text)

Loss for pair 2:


**Correct answer:** range: 3.61 – 4

---

## Question 13 / 18  (1 mark) — Single choice

Consider the following 4 training examples. We want to learn a function

![image](images/Screenshot_20from_202021-08-30_2010-21-42.png)

$f(x) = ax + b$ which is parameterized by $(a,b)$. Using average squared error as the loss function, which of the following parameters would be best to model the given data?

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
![image](images/Screenshot_20from_202021-08-30_2010-24-51.png)
What will be the amount of loss when the functions $g = 3x_1+1$ and $h=2x_1+2$ are used to represent the regression line. Consider the average squared error as loss function.

## Question 14 / 18  (1 mark) — Typed answer (numeric / short text)

Loss for g:


**Correct answer:** range: 2.82 – 3.11

---

## Question 15 / 18  (1 mark) — Typed answer (numeric / short text)

Loss for h:


**Correct answer:** range: 11.32 – 12.52

---

## Shared context

The information below is common to Questions 16 to 17
Consider the below information and answer the questions (16 & 17)

Consider the following input data points:

$ \begin{array}{c|c} \textbf{X} & y \\ \hline [\, 4,2 ]\, & +1\\ [\, 8,4 ]\, & +1\\ [\, 2,6 ]\, & -1\\ [\, 4,10 ]\, & -1\\ [\, 10,2 ]\, & +1 \\ [\, 12,8 ]\, & -1 \\ \end{array} $
What will be the average misclassification error when the functions $g(X) = sign(x_1 - x_2 -2)$ and $h(X)=sign(x_1 + x_2 -10)$ are used to classify the data points into classes $+1$ or $-1$.

## Question 16 / 18  (1 mark) — Typed answer (numeric / short text)

Loss for g:


**Correct answer:** range: 0.158 – 0.175

---

## Question 17 / 18  (1 mark) — Typed answer (numeric / short text)

Loss for h:


**Correct answer:** range: 0.475 – 0.525

---

## Question 18 / 18  (1 mark) — Typed answer (numeric / short text)

$f(x_1,x_2,x_3)=\frac{x_1+2x_2}{2}$ is used as encoder function and $g(u)=[u,2u,3u]$ is used as decoder function for dimensionality reduction of following data set.

![image](images/W1.15.png)
Give the reconstruction error for this encoder decoder pair. The reconstruction error is the mean of the squared distance between actual input and reconstructed input.


**Correct answer:** range: 32.78 – 36.22

---



# AQ2.1: Activity Questions 1 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Section:** Week 2 · **Type:** Activity Questions · **Questions:** 6

## Question 1 / 6  (1 mark) — Single choice

Let $A = \{-5, -0.5, 5, 3.5, 0.5, 0\}$. $A$ is a subset of which of the following?

- **A.** $\mathbb{Z}$
- **B.** $(-5, 5)$
- **C.** $\mathbb{R}^6$
- **D.** $\mathbb{R}$

**Correct answer:** D

---

## Question 2 / 6  (1 mark) — Single choice

Which of the following correctly represent $[a, b]^d$?

- **A.** $\{(a,b): a,b\in \mathbb{R}^d\}$
- **B.** $\{(x_1, x_2, ..., x_d): x_i \in \mathbb{R}, \forall 1 < i \leq d\}$
- **C.** $\{x \in \mathbb{R}^d: x_i \in \{a, b\}, i \in \{1, 2, ..., d\}\}$
- **D.** $\{x \in \mathbb{R}^d: x_i \in [a, b], i \in \{1, 2, ..., d\}\}$

**Correct answer:** D

---

## Question 3 / 6  (1 mark) — Single choice

If the vectors u and v belong to a vector space V, then,

- **A.** their linear combination belongs to V.
- **B.** their linear combination is perpendicular to V.
- **C.** their linear combination is zero.
- **D.** their linear combination may belong to any vector space other than V.

**Correct answer:** A

---

## Question 4 / 6  (1 mark) — Single choice

Which of the following statements are correct as per De Morgan’s law?

- **A.** $(A \cup B)^C = A^C \cap B^C$
- **B.** $(A \cap B)^C = A^C \cup B^C$
- **C.** $(A^C \cup B^C)^C = A \cap B$
- **D.** $(A^C \cap B^C)^C = A \cup B$
- **E.** All of these.

**Correct answer:** E

---

## Question 5 / 6  (1 mark) — Multiple choice (select all that apply)

Two vectors x and y are perpendicular to each other if

- **A.** $x.y = 0$
- **B.** $x.y = 1$
- **C.** $x^Ty=0$
- **D.** $x^Ty=1$

**Correct answer:** A, C

---

## Question 6 / 6  (1 mark) — Single choice

For a real-valued function, which of the following is true?

- **A.** Domain is $\mathbb{R}$
- **B.** Co-domain is $\mathbb{R}$
- **C.** Both domain and co-domain are $\mathbb{R}$

**Correct answer:** B

---



# AQ2.2: Activity Questions 2 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Section:** Week 2 · **Type:** Activity Questions · **Questions:** 4

## Question 1 / 4  (1 mark) — Single choice

A function is said to be continuous in $\mathbb{R}$ if:

- **A.** it is continuous at atleast one point in $\mathbb{R}$.
- **B.** it is continuous at atmost one point in $\mathbb{R}$.
- **C.** it is continuous at all points in $\mathbb{R}$.

**Correct answer:** C

---

## Question 2 / 4  (1 mark) — Single choice

The function $|x|$ is continuous but not differentiable at $x=0$.

- **A.** True
- **B.** False

**Correct answer:** A

---

## Question 3 / 4  (1 mark) — Multiple choice (select all that apply)

Choose the correct statement/s from the following:

- **A.** If a function is continuous at a point, then it is also differentiable at that point.
- **B.** If a function is differentiable at a point, then it is also continuous at that point.
- **C.** If a function is not continuous at a point, then it is not differentiable at that point.
- **D.** If a function is not differentiable at a point, then it may or may not be continuous at that point.

**Correct answer:** B, C, D

---

## Question 4 / 4  (1 mark) — Single choice

A function $f(x)$ is continuous at a point $x_0$ if

- **A.** for any sequence of $x_i$ converging to $x_0$, $f(x_i)$ converges to $x_0$.
- **B.** for any sequence of $x_i$ converging to $x_0$, $f(x_i)$ converges to $f(x_0)$.
- **C.** for any sequence of $x_i$ converging to $x_0$, $f(x_i)$ converge to zero.

**Correct answer:** B

---



# AQ2.4: Activity Questions 4 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Section:** Week 2 · **Type:** Activity Questions · **Questions:** 4

## Question 1 / 4  (1 mark) — Single choice

Which of the following represents a multivariate function?

- **A.** $f: \mathbb{R} \rightarrow \mathbb{R}$
- **B.** $f: \mathbb{R}^d \rightarrow \mathbb{R}$
- **C.** $f: \mathbb{R} \rightarrow \mathbb{R}^d$
- **D.** $f: \mathbb{R} \rightarrow \mathbb{R}\times \mathbb{R}$

**Correct answer:** B

---

## Question 2 / 4  (1 mark) — Single choice

A hyperplane normal to a vector $w$ with offset value $b$ is given by $\{x:w^Tx=b\}$.

- **A.** True
- **B.** False

**Correct answer:** A

---

## Question 3 / 4  (1 mark) — Single choice

The critical point for the function $f(x)=x^2-x$ is

- **A.** 0
- **B.** 0.5
- **C.** 1
- **D.** -1

**Correct answer:** B

---

## Question 4 / 4  (1 mark) — Single choice

For the function $f(x)=x^2-x$,

- **A.** the critical point represents maxima.
- **B.** the critical point represents minima.
- **C.** the critical point is a saddle point.

**Correct answer:** B

---



# Week 2 - Graded Assignment 2

**Course:** Sep 2026 - ML Foundations · **Section:** Week 2 · **Type:** Graded · **Questions:** 14

## Question 1 / 14  (0 marks) — Multiple choice (select all that apply)

(0 marks) Which of the following functions is/are continuous? This question doesn't count towards grades. Ask the following questions.

(1) What is the domain of each function?

(2) What is the definition of continuity?

Have a discussion around these aspects in Discourse.

- **A.** $\cfrac{1}{x-1}$
- **B.** $\cfrac{x^2-1}{x-1}$
- **C.** $\text{sign}(x-2)$
- **D.** $\sin(x)$

**Correct answer:** A, B, D

---

## Question 2 / 14  (1 mark) — Single choice

Regarding a $d$-dimensional vector $x$, which of the following four options is not equivalent to the rest three options?

- **A.** $x^Tx$
- **B.** $||x||^2$
- **C.** $\sum_{i=1}^{d}x_i^2$
- **D.** $xx^T$

**Correct answer:** D

---

## Question 3 / 14  (1 mark) — Multiple choice (select all that apply)

Consider the following function:

$f(x)=$$ \begin{cases} 3x+3,& \text{if } x\geq 3\\ 2x+8, & \text{if } x < 3 \end{cases} $

Which of the following is/are true?

- **A.** $f(x)$ is continuous at $x=3$.
- **B.** $f(x)$ is not continuous at $x=3$.
- **C.** $f(x)$ is differentiable at $x=3$.
- **D.** $f(x)$ is not differentiable at $x=3$.

**Correct answer:** B, D

---

## Question 4 / 14  (1 mark) — Single choice

Find the best linear approximation of $e^{x}$ around $x=0$.

- **A.** $e^x$
- **B.** $x$
- **C.** $1+x$
- **D.** $1-x$

**Correct answer:** C

---

## Question 5 / 14  (1 mark) — Single choice

Find the best linear approximation to $\sqrt{x}$ around the point $x = 4$.

- **A.** $\cfrac{1}{2} \cdot x$
- **B.** $\cfrac{1}{4} \cdot x + 1$
- **C.** $\cfrac{1}{4} \cdot x + 3$
- **D.** $\cfrac{1}{4} \cdot x - 1$

**Correct answer:** B

---

## Question 6 / 14  (1 mark) — Multiple choice (select all that apply)

Which of the following pairs of vectors are perpendicular to each other?

- **A.** [2, 3, 5] and [-2, 3, -1]
- **B.** [1, 0, 1] and [0, 1, 1]
- **C.** [2, 3, 5] and [-2, 3, -5]
- **D.** [0, 1, 0] and [0, 0, 1]
- **E.** [2, -3, 5] and [-2, 3, -5]
- **F.** [1, 0, 0] and [0, 1, 0]

**Correct answer:** A, D, F

---

## Question 7 / 14  (1 mark) — Single choice

What is the linear approximation of $f(x,y) = x^3 + y^3$ around (2, 2)?

- **A.** $4x+4y-8$
- **B.** $12x+12y-32$
- **C.** $12x+4y-8$
- **D.** $12x+12y+32$

**Correct answer:** B

---

## Question 8 / 14  (1 mark) — Single choice

What is the gradient of $f(x, y) = x^3y^2$ at (1, 2)?

- **A.** [12, 4]
- **B.** [4, 12]
- **C.** [1, 4]
- **D.** [4, 1]

**Correct answer:** A

---

## Question 9 / 14  (1 mark) — Single choice

The gradient of $f=x^3+y^2+z^3$ at $x=0$, $y=1$ and $z=1$ is given by

- **A.** [1, 2, 3]
- **B.** [-1, 2, 3]
- **C.** [0, 2, 3]
- **D.** [2, 0, 3]

**Correct answer:** C

---

## Question 10 / 14  (1 mark) — Single choice

For two vectors a and b, which of the following is true as per Cauchy-Schwarz inequality?

(i) $a^T b \leq || a||*||b||$
(ii) $ a^Tb \geq - || a||*||b||$
(iii) $ a^T b \geq || a||*|| b||$
(iv) $ a^T b \leq - || a||*|| b||$

- **A.** (i) only
- **B.** (ii) only
- **C.** (iii) only
- **D.** (iv) only
- **E.** (i) and (ii)
- **F.** (iii) and (iv)

**Correct answer:** E

---

## Question 11 / 14  (1 mark) — Typed answer (numeric / short text)

The directional derivative of $f(x,y,z)=x^3+y^2+z^3$ at (1, 1, 1) in the direction of unit vector along $ v=[1, -2, 1]$ is (correct upto three decimal places)


**Correct answer:** range: 0.775 – 0.856

---

## Question 12 / 14  (1 mark) — Single choice

The direction of steepest ascent for the function $2x+y^3+4z$ at the point $(1, 0, 1)$ is

- **A.** $\left[\begin{matrix} \frac{2}{\sqrt20}, & 0 & \frac{4}{\sqrt20}, \end{matrix}\right]$
- **B.** $\left[\begin{matrix} \frac{1}{\sqrt29}, & 0 & \frac{1}{\sqrt29}, \end{matrix}\right]$
- **C.** $\left[\begin{matrix} \frac{-2}{\sqrt29}, & 0 & \frac{4}{\sqrt29}, \end{matrix}\right]$
- **D.** $\left[\begin{matrix} \frac{2}{\sqrt20}, & 0 & \frac{-4}{\sqrt20}, \end{matrix}\right]$

**Correct answer:** A

---

## Question 13 / 14  (1 mark) — Typed answer (numeric / short text)

The directional derivative of $f(x,y,z)=x+y+z$ at $(-1, 1, 0)$ in the direction of unit vector along [1, -1, 1] is  (correct upto three decimal places)


**Correct answer:** range: 0.548 – 0.605

---

## Question 14 / 14  (1 mark) — Single choice

Which of the following is the equation of the line passing through $[7, 8, 6]$ in the direction of vector $[1, 2, 3]$

- **A.** $[1, 2, 3] + \alpha[-6, -6, 3]$
- **B.** $[7, 8, 9] + \alpha[-6, -6, 3]$
- **C.** $[1, 2, 3] + \alpha[6, 6, 3]$
- **D.** $[7, 8, 6] + \alpha[6, 6, 3]$
- **E.** $[7, 8, 6] + \alpha[1, 2, 3]$
- **F.** $[1, 2, 3] + \alpha[7, 8, 6]$

**Correct answer:** E

---



# Week 3 - Graded Assignment 3

**Course:** Sep 2026 - ML Foundations · **Section:** Week 3 · **Type:** Graded · **Questions:** 13

## Question 1 / 13  (1 mark) — Single choice

The inner product of $\begin{bmatrix} 1\\ 2\\ 3\\ \end{bmatrix}$ and $\begin{bmatrix} -1\\ 1\\ 5\\ \end{bmatrix}$ is

- **A.** 11
- **B.** 16
- **C.** 14
- **D.** 12

**Correct answer:** B

---

## Question 2 / 13  (2 marks) — Single choice

5 peaches and 6 oranges cost 150 rupees. 10 peaches and 12 oranges cost 300 rupees. Form a matrix out of the given information and find its rank.

- **A.** Rank = 2
- **B.** Rank = 1
- **C.** Rank = 0
- **D.** Rank = 4

**Correct answer:** B

---

## Question 3 / 13  (1 mark) — Single choice

Which of the following vector is orthogonal to $\begin{bmatrix} 1\\ -1\\ 3\\ \end{bmatrix}$?

- **A.** [-1 1 -3]
- **B.** [-1 1 -3]
- **C.** [-3 0 1]
- **D.** [1 2 1]

**Correct answer:** C

---

## Question 4 / 13  (1 mark) — Single choice

Find projection of [2,-4,4] along [2,-2,1]

- **A.** $\begin{bmatrix} \frac{-32}{9} & \frac{-32}{9} & \frac{16}{9}\\ \end{bmatrix}$
- **B.** $\begin{bmatrix} \frac{32}{9} & \frac{-32}{9} & \frac{16}{9}\\ \end{bmatrix}$
- **C.** $\begin{bmatrix} \frac{32}{9} & \frac{16}{9} & \frac{-32}{9}\\ \end{bmatrix}$
- **D.** $\begin{bmatrix} \frac{32}{9} & \frac{-16}{9} & \frac{32}{9}\\ \end{bmatrix}$

**Correct answer:** B

---

## Question 5 / 13  (1 mark) — Single choice

Find projection of [5,-4,1] along [3,-2,4]

- **A.** $\begin{bmatrix} \frac{27}{29} & \frac{18}{29} & \frac{36}{29}\\ \end{bmatrix}$
- **B.** $\begin{bmatrix} \frac{27}{29} & \frac{-18}{29} & \frac{36}{29}\\ \end{bmatrix}$
- **C.** $\begin{bmatrix} \frac{81}{29} & \frac{-54}{29} & \frac{108}{29}\\ \end{bmatrix}$
- **D.** $\begin{bmatrix} \frac{81}{29} & \frac{54}{29} & \frac{108}{29}\\ \end{bmatrix}$

**Correct answer:** C

---

## Question 6 / 13  (3 marks) — Single choice

Which of the following represents the null space of the matrix $\begin{bmatrix} 2 & 4 & 6 & 8\\ 1 & 3 & 0 & 5\\ 1 & 1 & 6 & 3\\ \end{bmatrix}$

- **A.** Span $\Bigg\{\begin{bmatrix} 9\\ 3\\ 1\\0\\ \end{bmatrix},\begin{bmatrix} -2\\ 1\\ 0\\1\\ \end{bmatrix} \Bigg\}$
- **B.** Span $\Bigg\{\begin{bmatrix} 9\\ 3\\ 1\\0\\ \end{bmatrix},\begin{bmatrix} 2\\ 1\\ 0\\1\\ \end{bmatrix} \Bigg\}$
- **C.** Span $\Bigg\{\begin{bmatrix} -9\\ 3\\ 1\\0\\ \end{bmatrix},\begin{bmatrix} -2\\ -1\\ 0\\1\\ \end{bmatrix} \Bigg\}$
- **D.** Span $\Bigg\{\begin{bmatrix} 1\\ 3\\ 1\\0\\ \end{bmatrix},\begin{bmatrix} 0\\ -1\\ 0\\1\\ \end{bmatrix} \Bigg\}$

**Correct answer:** C

---

## Question 7 / 13  (1 mark) — Single choice

Which of the two vectors are orthogonal to each other?

- **A.** [1 2 1],[-1 0 -1]
- **B.** [1 2 3],[-1 -2 3]
- **C.** [1 2 3],[2 4 6]
- **D.** [1 2 1],[0 -1 2]
- **E.** [1 2 5],[1 2 3]

**Correct answer:** D

---

## Question 8 / 13  (2 marks) — Single choice

The rank of the following matrix $\begin{bmatrix} 1 & 2 & 3\\ 2 & 4 & 6\\ 3 & 6 & 9\\ \end{bmatrix}$ is

- **A.** 2
- **B.** 3
- **C.** 4
- **D.** 1

**Correct answer:** D

---

## Question 9 / 13  (1 mark) — Single choice

The rank of a $4\times3$ matrix is 1, what is the dimension of its null space?

- **A.** 2
- **B.** 3
- **C.** 1
- **D.** 4

**Correct answer:** A

---

## Question 10 / 13  (1 mark) — Single choice

The length of the vector $\begin{bmatrix} 1\\ 2\\ -1\\ \end{bmatrix}$ is

- **A.** 2.440
- **B.** 2.308
- **C.** 2.449
- **D.** 2.342

**Correct answer:** C

---

## Question 11 / 13  (2 marks) — Single choice

Consider a dataset $D=\{( 1,6) ,( -1,3) ,( 3,15)\}$ having three data-points where each data-point is of the form $( x_{i} ,y_{i})$. Find the line of the form $y=wx+b$ that minimizes the least squares error. Enter $( w,b)$ as the answer.

- **A.** (4,3)
- **B.** (6,-1)
- **C.** (3,4)
- **D.** (3,5)

**Correct answer:** D

---

## Question 12 / 13  (2 marks) — Single choice

The projection matrix for the matrix $v$ = $\begin{bmatrix} 2 \\ 1 \\ 3\\ \end{bmatrix}$ is

- **A.** $\frac{1}{14}\begin{bmatrix} 4 & 2 & 6\\ 2 & 1 & 3\\ 6 & 3 & 9\\ \end{bmatrix}$
- **B.** $\frac{1}{14}\begin{bmatrix} 2 & 2 & -6\\ 2 & -1 & 5\\ 5 & 7 & 9\\ \end{bmatrix}$
- **C.** $\frac{1}{14}\begin{bmatrix} 4 & 3 & 6\\ 2 & 2 & 3\\ 9 & 3 & 9\\ \end{bmatrix}$
- **D.** $\frac{1}{14}\begin{bmatrix} 4 & -2 & 6\\ 3 & 1 & 3\\ 6 & 6 & 9\\ \end{bmatrix}$

**Correct answer:** A

---

## Question 13 / 13  (1 mark) — Single choice

Which of the following would be the smallest subspace containing the first quadrant of the space $\mathbb{R}^2$?

- **A.** The first quadrant
- **B.** The whole space $\mathbb{R}^2$
- **C.** The first and the third quadrant
- **D.** The first and second quadrant

**Correct answer:** B

---



# Week 4 - Graded Assignment 4

**Course:** Sep 2026 - ML Foundations · **Section:** Week 4 · **Type:** Graded · **Questions:** 20

## Shared context

The information below is common to Questions 1 to 4

Let $P_S$ be a projection matrix that projects vectors in $\mathbb{R}^{5}$ onto a subspace $S$ of dimension $3$. Let $S^{\perp}$ be the set of all vectors in $\mathbb{R}^{5}$ orthogonal to $S$.

## Question 1 / 20  (1 mark) — Multiple choice (select all that apply)

If $u$ is a non-zero vector in $S$, then which of the following is true?

- **A.** $P_Su = u$
- **B.** $u$ is an eigenvector of $P_S$ with eigenvalue $0$.
- **C.** $P_Su = 0$
- **D.** $u$ is an eigenvector of $P_S$ with eigenvalue $1$.

**Correct answer:** A, D

---

## Question 2 / 20  (1 mark) — Multiple choice (select all that apply)

If $v$ is a non-zero vector in $S^{\perp}$, then which of the following is true?

- **A.** $P_Sv = v$
- **B.** $v$ is an eigenvector of $P_S$ with eigenvalue $0$.
- **C.** $v$ is an eigenvector of $P_S$ with eigenvalue $1$.
- **D.** $P_Sv = 0$

**Correct answer:** B, D

---

## Question 3 / 20  (1 mark) — Single choice

Is the following statement true or false?

$S^{\perp}$ is the nullspace of $P_S$

- **A.** False
- **B.** True

**Correct answer:** B

---

## Question 4 / 20  (1 mark) — Single choice

Is the following statement true or false?

$P_S$ is not diagonalizable.

- **A.** False
- **B.** True

**Correct answer:** A

---

## Question 5 / 20  (1 mark) — Single choice

Consider the following statements regarding a real symmetric matrix A

The eigenvalues of A are always real.
The eigenvalues of A may be imaginary.
The eigenvectors corresponding to different eigenvalues of A are linearly independent.
The eigenvectors corresponding to different eigenvalues of A are not linearly independent.
A is orthogonally diagonalizable.
A is not diagonalizable.

Which of the above statements are true?

- **A.** 2, 4 and 6
- **B.** 1, 3 and 5
- **C.** 1, 4 and 5
- **D.** 2, 3 and 5

**Correct answer:** B

---

## Question 6 / 20  (1 mark) — Multiple choice (select all that apply)

Let $A$ be a square matrix of order $n$. $(\lambda_1, u_1)$ and $(\lambda_2, u_2)$ are eigenvalue-eigenvector pairs of $A$. Which of the following is/are true?

- **A.** $A u_1 = \lambda_2 u_2$
- **B.** If $u_1, u_2$ are linearly independent, then $\lambda_1 \neq \lambda_2$
- **C.** $u_1, u_2$ are linearly independent even if $\lambda_1 = \lambda_2$.
- **D.** If $\lambda_1 \neq \lambda_2$, then $u_1, u_2$ are linearly independent.

**Correct answer:** D

---

## Question 7 / 20  (1 mark) — Single choice

Which of the following is true for a square matrix of order $3$ with eigenvalues $\lambda_1 = -1, \lambda_2 = 2, \lambda_3 = 3$?

- **A.** The determinant is $4$ and trace is $-6$.
- **B.** The determinant is $-6$ and trace is $4$.
- **C.** The determinant is $4$ and trace is $-4$.
- **D.** The determinant is $6$ and trace is $-4$.

**Correct answer:** B

---

## Question 8 / 20  (1 mark) — Single choice

The characteristic polynomial for the matrix $A$= $\begin{bmatrix} 1 & 1 \\ 1 & 3 \\ \end{bmatrix}$ is

- **A.** $\lambda^2+4\lambda+2$
- **B.** $\lambda^2-4\lambda$
- **C.** $\lambda^2-4\lambda+1$
- **D.** $\lambda^2-4\lambda+2$
- **E.** $\lambda^2-4\lambda-2$

**Correct answer:** D

---

## Question 9 / 20  (1 mark) — Single choice

The eigenvalues of matrix $A$= $\begin{bmatrix} 1 & 1 \\ 2 & 3\\ \end{bmatrix}$ are

- **A.** $\sqrt5,-\sqrt5$
- **B.** $2+\sqrt3,2-\sqrt3$
- **C.** $\sqrt3,-\sqrt3$
- **D.** 0,1

**Correct answer:** B

---

## Question 10 / 20  (2 marks) — Single choice

If the eigenvalues of a matrix $A$ are $0, -1$ and $5$, then the eigenvalues of $A^3$ are

- **A.** $0, -1$ and $125$
- **B.** $0, -1$ and $5$
- **C.** $0, 1$ and $-125$
- **D.** $0, 1$ and $-5$

**Correct answer:** A

---

## Question 11 / 20  (1 mark) — Single choice

$F_n$ is the $n^{\text{th}}$ term of the Fibonacci sequence with $F_0 = 0, F_1 = 1$. $F_{110}$ is approximately equal to which of the following quantities?

- **A.** $\cfrac{1}{\sqrt 5}\left(\cfrac{1-\sqrt 5}{2}\right)^{110}$
- **B.** $-\cfrac{1}{\sqrt 5}\left(\cfrac{1+\sqrt 5}{2}\right)^{110}$
- **C.** $\cfrac{1}{\sqrt 5}\left(\cfrac{1+\sqrt 5}{2}\right)^{-110}$
- **D.** $\cfrac{1}{\sqrt 5}\left(\cfrac{1+\sqrt 5}{2}\right)^{110}$

**Correct answer:** D

---

## Question 12 / 20  (1 mark) — Multiple choice (select all that apply)

Let $A$ be a square matrix of order $n$. Which of the following statements is/are true?

- **A.** If $u$ is an eigenvector of $A$, then so are all the non-zero multiples of $u$.
- **B.** If $A$ is invertible and $\lambda$ is an eigenvalue of $A$ with eigenvector $v$, then $\cfrac{1}{\lambda}$ is an eigenvalue of $A^{-1}$ with eigenvector $\cfrac{1}{v}$.
- **C.** If $A$ is invertible and $\lambda$ is an eigenvalue of $A$ with eigenvector $v$, then $\cfrac{1}{\lambda}$ is an eigenvalue of $A^{-1}$ with eigenvector $v$.
- **D.** If one of the eigenvalues of $A$ is zero, then $|A| \neq 0$.
- **E.** If $0$ is an eigenvalue of $A$, then $A$ is not invertible.

**Correct answer:** A, C, E

---

## Question 13 / 20  (2 marks) — Multiple choice (select all that apply)

The eigenvalues of the matrix $\begin{bmatrix} 1 & 2 \\ 2 & 4\\ \end{bmatrix}$ are

- **A.** 0
- **B.** 2
- **C.** 3
- **D.** 5

**Correct answer:** A, D

---

## Question 14 / 20  (2 marks) — Multiple choice (select all that apply)

Which of the following vectors is/are the eigenvectors of the matrix $\begin{bmatrix} 1 & 2 \\ 2 & 4\\ \end{bmatrix}$?

- **A.** $\begin{bmatrix} 1\\1\end{bmatrix}$
- **B.** $\begin{bmatrix} -2\\1\end{bmatrix}$
- **C.** $\begin{bmatrix} 1\\-2\end{bmatrix}$
- **D.** $\begin{bmatrix} 1\\2\end{bmatrix}$

**Correct answer:** B, D

---

## Question 15 / 20  (3 marks) — Multiple choice (select all that apply)

Suppose that $A, P$ are $3 \times 3$ matrices, and $P$ is an invertible matrix. If $P^{-1}AP=\begin{bmatrix} -1 & 0 & 3\\ 0 & 3 & 8\\ 0 & 0 & 4\\ \end{bmatrix}$, then the eigenvalues of the matrix $A^2$ are

- **A.** 9
- **B.** 16
- **C.** 1
- **D.** 12

**Correct answer:** A, B, C

---

## Question 16 / 20  (2 marks) — Single choice

The best second degree polynomial that fits the data set

$ \begin{array}{c|c} x & y \\ \hline 0 & 0 \\ 1.3 & 1.5\\ 4 & 1.2\\ \end{array} $

is

- **A.** $1.35x^2+0.3x$
- **B.** $-0.316x^2+1.56x$
- **C.** $1.25x^2+0.45x$
- **D.** $-0.25x^2+0.5$

**Correct answer:** B

---

## Question 17 / 20  (1 mark) — Multiple choice (select all that apply)

Which of the following is/are true?

- **A.** Every square matrix is diagonalizable.
- **B.** If a square matrix of order $n$ has $n$ distinct eigenvalues, then it is diagonalizable.
- **C.** Only symmetric matrices are diagonalizable.
- **D.** If a square matrix of order $n$ is diagonalizable, then it has $n$ distinct eigenvalues.
- **E.** Every diagonal matrix is diagonalizable.

**Correct answer:** B, E

---

## Question 18 / 20  (1 mark) — Single choice

Consider the following matrices:
$$ \begin{equation*} \begin{aligned} A & =\begin{bmatrix} 1 & 1\\ 0 & 1 \end{bmatrix}\\ & \\ B & =\begin{bmatrix} 2 & 0 & 0\\ 0 & 0 & 1\\ 0 & 1 & 0 \end{bmatrix} \end{aligned} \end{equation*} $$
Which of the following is true?

- **A.** $A$ is diagonalizable, $B$ is not diagonalizable.
- **B.** $A$ is not diagonalizable, $B$ is diagonalizable.
- **C.** Neither $A$ nor $B$ is diagonalizable
- **D.** Both $A$ and $B$ are diagonalizable.

**Correct answer:** B

---

## Question 19 / 20  (1 mark) — Multiple choice (select all that apply)

If $A$ is a diagonalizable matrix of order $n$, which of the following is/are true?

- **A.** $A$ is invertible.
- **B.** There is a basis for $\mathbb{R}^{n}$ that is made up of eigenvectors of $A$.
- **C.** There exists an invertible matrix $P$ of order $n$ and a diagonal matrix $D$ of order $n$ such that $AP=PD$.
- **D.** $A^{2}$ is a diagonalizable matrix.

**Correct answer:** B, C, D

---

## Question 20 / 20  (1 mark) — Single choice

Is the following matrix diagonalizable?
$$ \begin{bmatrix} 5 & 1 & -1\\ 1 & 3 & -1\\ 2 & 0 & 2 \end{bmatrix} $$

- **A.** Yes
- **B.** No

**Correct answer:** B

---



# Week 5 - Graded Assignment 5

**Course:** Sep 2026 - ML Foundations · **Section:** Week 5 · **Type:** Graded · **Questions:** 14

## Question 1 / 14  (1 mark) — Multiple choice (select all that apply)

Let $x, y \in \mathbb{C}^{n}$ be two vectors. Note that $x^{*} = \overline{x}^T$. Which of the following is/are true?

- **A.** $x^{*}y$ is a valid inner product
- **B.** $x^{T}y$ is a valid inner product
- **C.** $x^{*} y = y^{*}x$
- **D.** $x^{*} y$ is always a real number
- **E.** $\overline{x^{*} y} =y^{*} x$

**Correct answer:** A, E

---

## Question 2 / 14  (1 mark) — Single choice

The inner product of two distinct vectors $x$ and $y$ that are from $\mathbb{C}^{100}$ is $0.8-0.37i$.The vector $x$ is scaled by a scalar $1-2i$ to obtain a new vector $z$, then the inner product between $z$ and $y$ is

- **A.** $0.06 - 1.97i$
- **B.** $1.54-1.23i$
- **C.** $1.54+1.23i$
- **D.** $0.8-0.37i$
- **E.** Not possible to calculate

**Correct answer:** C

---

## Question 3 / 14  (1 mark) — Single choice

The matrix $S = \begin{bmatrix} 1 & 1+i & -2-2i\\ 1-i & 1 & -i \\ -2+2i & i & 1 \\ \end{bmatrix}$ is

- **A.** Hermitian and Symmetric
- **B.** Symmetric but not Hermitian
- **C.** Neithet Hermitian nor Symmetric
- **D.** Hermitian but not Symmetric

**Correct answer:** D

---

## Question 4 / 14  (1 mark) — Single choice

Select the correct statement(s).The Eigenvalue decomposition for the matrix

$A = \begin{bmatrix} 0&-1 \\ 1&0\\ \end{bmatrix} $

- **A.** doesn't exist over $\mathbb{R}$ but exists over $\mathbb{C}$
- **B.** doesn't exist over $\mathbb{C}$ but exists over $\mathbb{R}$
- **C.** neither exists over $\mathbb{R}$ nor exists over $\mathbb{C}$
- **D.** exists over both $\mathbb{C}$ and $\mathbb{R}$

**Correct answer:** A

---

## Question 5 / 14  (1 mark) — Multiple choice (select all that apply)

If $U$ is a unitary matrix of order $n$, which of the following is/are true?

- **A.** $U$ is invertible.
- **B.** The eigenvalues of $U$ are either $1$ or $-1$.
- **C.** If $\lambda$ is an eigenvalue of $U$, then its absolute value is $1$, that is, $|\lambda|=1$.
- **D.** The columns of $U$ form an orthonormal basis for $\mathbb{C}^{n}$.

**Correct answer:** A, C, D

---

## Question 6 / 14  (3 marks) — Single choice

The eigenvectors of matrix $A=\begin{bmatrix} 3 & 2-i & -3i\\ 2+i & 0 & 1-i\\3i & 1+i & 0\\ \end{bmatrix}$ are

- **A.** $\begin{bmatrix} -1\\ 1+2i\\ 1\\ \end{bmatrix}$, $\begin{bmatrix} 1-21i\\ 6-9i\\ 13\\ \end{bmatrix}$, $\begin{bmatrix} 1+3i\\ -2-i\\ 5\\ \end{bmatrix}$
- **B.** $\begin{bmatrix} 1\\ 1-2i\\ 1\\ \end{bmatrix}$, $\begin{bmatrix} 1-21i\\ 6-9i\\ 13\\ \end{bmatrix}$, $\begin{bmatrix} 1+3i\\ -2-i\\ 5\\ \end{bmatrix}$
- **C.** $\begin{bmatrix} -1\\ 1-2i\\ -1\\ \end{bmatrix}$, $\begin{bmatrix} 1-21i\\ 6-9i\\ 13\\ \end{bmatrix}$, $\begin{bmatrix} 1+3i\\ -2-i\\ 5\\ \end{bmatrix}$
- **D.** $\begin{bmatrix} -1\\ 1+2i\\ 1\\ \end{bmatrix}$, $\begin{bmatrix} 1-21i\\ 6-9i\\ 13\\ \end{bmatrix}$, $\begin{bmatrix} 1-3i\\ 2-i\\ -5\\ \end{bmatrix}$

**Correct answer:** A

---

## Question 7 / 14  (1 mark) — Typed answer (numeric / short text)

For what value of $k$ is $A=\frac{1}{2}\begin{bmatrix} k+i & \sqrt2 \\ k-i & \sqrt2i\\ \end{bmatrix}$ unitary?


**Correct answer:** 1

---

## Question 8 / 14  (3 marks) — Single choice

Let $A=\begin{bmatrix} 1 & 1+i \\ 1-i & 1\\ \end{bmatrix}.$ If $A $ can be factorized as $A=UDU^*$, with $U$ denoting a unitary matrix and $D$ denoting a diagonal matrix. Then, $U$ and $D$ are

- **A.** $U= \frac{1}{2}\begin{bmatrix} 1+i & -1-i \\ \sqrt{2} & \sqrt{2}\\ \end{bmatrix}$, $D=\begin{bmatrix} 1+\sqrt2 & 0\\ 0 & 1-\sqrt2\\ \end{bmatrix}$
- **B.** $U= \frac{1}{4}\begin{bmatrix} 1+i & -1-i \\ \sqrt{2} & \sqrt{2}\\ \end{bmatrix}$, $D=\begin{bmatrix} 1+\sqrt2 & 0\\ 0 & 1-\sqrt2\\ \end{bmatrix}$
- **C.** $U=\frac{1}{2}\begin{bmatrix} -1+i & \sqrt 2 \\ \sqrt 2 & -1-i\\ \end{bmatrix}$, $D=\begin{bmatrix} 1+\sqrt2 & 0\\ 0 & 1-\sqrt2\\ \end{bmatrix}$
- **D.** $U=\frac{1}{4}\begin{bmatrix} 1+i & \sqrt 2 \\ \sqrt 2 & 1-i\\ \end{bmatrix}$, $D=\begin{bmatrix} -1+\sqrt2 & 0\\ 0 & 1-\sqrt2\\ \end{bmatrix}$

**Correct answer:** A

---

## Question 9 / 14  (1 mark) — Multiple choice (select all that apply)

Which of the following matrices is/are unitary?

- **A.** $\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & -\cos\theta \end{bmatrix} $
- **B.** $\begin{bmatrix} \cos\theta & \sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} $
- **C.** $\begin{bmatrix} -\cos\theta & \sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} $
- **D.** $\begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix} $
- **E.** $\begin{bmatrix} -\cos\theta & \sin\theta \\ \sin\theta & -\cos\theta \end{bmatrix} $

**Correct answer:** C, D

---

## Question 10 / 14  (2 marks) — Single choice

Let $U$ and $V$ be two unitary matrices of order $n$. Then,

$UV$ is always unitary.
$U + V$ is always unitary.

- **A.** Both statements are true.
- **B.** Both statements are false.
- **C.** (1) is false and (2) is true.
- **D.** (1) is true and (2) is false.

**Correct answer:** D

---

## Question 11 / 14  (1 mark) — Multiple choice (select all that apply)

Which of the following is/are true for a Hermitian matrix?

- **A.** The eigenvalues of a Hermitian matrix are real.
- **B.** The eigenvalues of a Hermitian matrix are non-negative.
- **C.** Every Hermitian matrix is symmetric.
- **D.** Every real symmetric matrix is Hermitian.
- **E.** Eigenvectors corresponding to distinct eigenvalues of a Hermitian matrix are orthogonal.
- **F.** The elements on the main diagonal of a Hermitian matrix are real.

**Correct answer:** A, D, E, F

---

## Question 12 / 14  (1 mark) — Single choice

If $2 + 3i$ is an eigenvalue of a complex square matrix $A$, then which of the following is certainly an eigenvalue of $A^{*}$?

- **A.** $0$
- **B.** $2+3i$
- **C.** $2-3i$
- **D.** $4$

**Correct answer:** C

---

## Question 13 / 14  (1 mark) — Single choice

Consider a vector $u \in \mathbb{C}^{n}$ such that $u^{*} u = 1$. Let $A = I - 2 u u^*$, where $I$ is the identity matrix. Which of the following is true?

- **A.** $A$ is Hermitian and unitary.
- **B.** $A$ is Hermitian but not unitary.
- **C.** $A$ is unitary but not Hermitian.
- **D.** $A$ is neither Hermitian nor unitary.

**Correct answer:** A

---

## Question 14 / 14  (1 mark) — Multiple choice (select all that apply)

Consider the following matrix for $m \neq 0$:
$$B = \dfrac{1}{m}\begin{bmatrix}1& i \\i & 1\end{bmatrix}$$
Which of the following options is/are correct?

- **A.** $B$ is unitary for all real values of $m$ other than $0$.
- **B.** $B$ is unitary for $m = 2$.
- **C.** $B$ is unitary for $m = \sqrt{2}$.
- **D.** If $m = \sqrt{2}$, then all eigenvalues of $B$ satisfy $|\lambda| = 1$.
- **E.** If $m$ is any non-zero real value, then all eigenvalues of $B$ satisfy $|\lambda| = 1$.

**Correct answer:** C, D

---
