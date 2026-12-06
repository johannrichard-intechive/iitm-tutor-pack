---
title: "Practice Assignment 5 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 5"
type: "Practice"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 10
question_types: {"Single choice": 6, "Code / long answer": 3, "Multiple choice (select all that apply)": 1}
answer_key: false
qid: "MLT W5 #098"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=119"
---

# Practice Assignment 5 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 5 · **Type:** Practice · **Questions:** 10

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W5 #098 Q1 — Question 1 / 10 (1 mark) — Single choice

(1) In the following assignment, $X$ denotes the data matrix of shape $(d, n)$ where d and n are the number of features and samples, respectively.

(2) $x_i$ denotes the $i^{th}$ sample and $y_i$ denotes the corresponding label.

(3) $w$ denotes the weights (parameter) in the linear regression model.

![screenshot of Q1](screenshots/q01.png)

- **A.** Model 1
- **B.** Model 2

---

## MLT W5 #098 Q2 — Question 2 / 10 (1 mark) — Single choice

Common Data for the Questions 2 & 3

Consider the following linear regression model:

$y_i|x_i = w^Tx_i +\epsilon$

where the noise $\epsilon$ follows the following distribution:

$f_{\Epsilon}(\epsilon; \mu, b) \propto \exp(\dfrac{-|\epsilon-\mu|}{b})$

with $\mu = 0$. $b$ is a parameter.

![screenshot of Q2](screenshots/q02.png)

- **A.** $\log( L(w;~x_1, x_2, ...x_n, y_1, y_2,...,y_n) )= \sum\limits_{i=1}^{n} \left(\dfrac{-w^Tx_i}{b}\right)$
- **B.** $\log(L(w;~x_1, x_2, ...x_n, y_1, y_2,...,y_n)) = \sum\limits_{i=1}^{n} \left(\dfrac{-|w^Tx_i|}{b}\right)$
- **C.** $\log(L(w;~x_1, x_2, ...x_n, y_1, y_2,...,y_n)) = \sum\limits_{i=1}^{n} \left(\dfrac{w^Tx_i-y_i}{b}\right)$
- **D.** $\log(L(w;~x_1, x_2, ...x_n, y_1, y_2,...,y_n)) = \sum\limits_{i=1}^{n} \left(\dfrac{-|w^Tx_i-y_i|}{b}\right)$

---

## MLT W5 #098 Q3 — Question 3 / 10 (1 mark) — Single choice

Common Data for the Questions 2 & 3

Consider the following linear regression model:

$y_i|x_i = w^Tx_i +\epsilon$

where the noise $\epsilon$ follows the following distribution:

$f_{\Epsilon}(\epsilon; \mu, b) \propto \exp(\dfrac{-|\epsilon-\mu|}{b})$

with $\mu = 0$. $b$ is a parameter.

![screenshot of Q3](screenshots/q03.png)

- **A.** ML estimator assuming noise following the above distribution is the same as linear regression with squared error.
- **B.** ML estimator assuming noise following the above distribution is the same as linear regression with absolute error.

---

## MLT W5 #098 Q4 — Question 4 / 10 (1 mark) — Single choice

Common Data for Questions 4, 5 & 6

Consider the following dataset with one feature and corresponding label:

| x_1 | Label (y) || 2 | 2.2 | | 0 | -0.1 | | -3 | -2.5 | | 1 | 1 |

![screenshot of Q4](screenshots/q04.png)

- **A.** $y = 1.5x_1$
- **B.** $y = 2.9x_1$
- **C.** $y = 0.9x_1$
- **D.** $y = 1.6x_1$

---

## MLT W5 #098 Q5 — Question 5 / 10 (1 mark) — Code / long answer

Common Data for Questions 4, 5 & 6

Consider the following dataset with one feature and corresponding label:

| x_1 | Label (y) || 2 | 2.2 | | 0 | -0.1 | | -3 | -2.5 | | 1 | 1 |

![screenshot of Q5](screenshots/q05.png)


Question 5 / 10
Flag for review
1 mark

What will be the prediction for the point $x_1 = 4$? Write your answer correct to two decimal places.

Your answer

Only numeric input is accepted for this question.

---

## MLT W5 #098 Q6 — Question 6 / 10 (1 mark) — Code / long answer

Common Data for Questions 4, 5 & 6

Consider the following dataset with one feature and corresponding label:

| x_1 | Label (y) || 2 | 2.2 | | 0 | -0.1 | | -3 | -2.5 | | 1 | 1 |

![screenshot of Q6](screenshots/q06.png)


Question 6 / 10
Flag for review
1 mark

Find the root mean squared error (RMSE) for the training dataset. Write your answer correct to two decimal places.

$\text{RMSE} = \left(\dfrac{1}{n}\sum\limits_{i=1}^{n}(\hat{y}_i-y_i)^2\right)^{1/2}$

Your answer

Only numeric input is accepted for this question.

---

## MLT W5 #098 Q7 — Question 7 / 10 (1 mark) — Multiple choice (select all that apply)

Common Data for Questions 4, 5 & 6

Consider the following dataset with one feature and corresponding label:

| x_1 | Label (y) || 2 | 2.2 | | 0 | -0.1 | | -3 | -2.5 | | 1 | 1 |

![screenshot of Q7](screenshots/q07.png)

- **A.** Gradient descent can never converge to the global minima.
- **B.** If the number of training samples is large, then the gradient descent assuming constant learning will take a long time to converge because a weight update is only happening once per data cycle.
- **C.** The larger your dataset, the more nuanced the gradients become, and the more time is used, and eventually, there will not be much learning.

---

## MLT W5 #098 Q8 — Question 8 / 10 (1 mark) — Code / long answer

Common Data for Questions 4, 5 & 6

Consider the following dataset with one feature and corresponding label:

| x_1 | Label (y) || 2 | 2.2 | | 0 | -0.1 | | -3 | -2.5 | | 1 | 1 |

![screenshot of Q8](screenshots/q08.png)


Question 8 / 10
Flag for review
1 mark

Gaussian kernel regression with parameter $\sigma^2 = 1/2$ was applied to the following dataset with two features:

$X = \begin{bmatrix}1& 0 & 1 & 0\\ 0 & 1&1 &0 \end{bmatrix} ~~~~~~y = [2.1, 1, 2, 1.2]^T$

The weight vector can be written as $w = X\alpha$. The vector $\alpha$ is given by $[1.4, -1.4, 2, 0]^T$ which is obtained as $(K)^{-1}y$, where $K$ is the kernel matrix. What will be the prediction for point $[1, 1]^T$?

Your answer

Only numeric input is accepted for this question.

---

## MLT W5 #098 Q9 — Question 9 / 10 (1 mark) — Single choice

Common Data for Questions 4, 5 & 6

Consider the following dataset with one feature and corresponding label:

| x_1 | Label (y) || 2 | 2.2 | | 0 | -0.1 | | -3 | -2.5 | | 1 | 1 |

![screenshot of Q9](screenshots/q09.png)

- **A.** True
- **B.** False

---

## MLT W5 #098 Q10 — Question 10 / 10 (1 mark) — Single choice

Common Data for Questions 4, 5 & 6

Consider the following dataset with one feature and corresponding label:

| x_1 | Label (y) || 2 | 2.2 | | 0 | -0.1 | | -3 | -2.5 | | 1 | 1 |

![screenshot of Q10](screenshots/q10.png)

- **A.** mean-center the dataset.
- **B.** Add a dummy feature $x_0 = 1$ in the dataset and learn the model $y_i = w^Tx_i +w_0$.

---
