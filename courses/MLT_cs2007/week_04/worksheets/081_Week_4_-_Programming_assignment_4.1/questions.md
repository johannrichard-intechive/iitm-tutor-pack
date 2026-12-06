---
title: "Week 4 - Programming assignment 4.1"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 4"
type: "Programming"
mode: "Graded"
deadline: "Nov 01, 2026 11:59 PM IST"
questions: 10
question_types: {"Typed answer (numeric / short text)": 10}
answer_key: true
qid: "MLT W4 #081"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=101"
---

# Week 4 - Programming assignment 4.1

**Course:** Sep 2026 - MLT · **Week:** Week 4 · **Type:** Programming · **Questions:** 10

**Answer key:** included (from the portal's Review page)

## Shared context

The information below is common to Questions 1 to 10
Link to colab: https://colab.research.google.com/drive/1s8khUEQX74nLxHbyTJcAt1FPJDnWa4lp?usp=sharing

## MLT W4 #081 Q1 — Question 1 / 10 (1 mark) — Typed answer (numeric / short text)

For the dataset X given below, what is the maximum likelihood estimate of the mean if we use a Bernoulli distribution with parameter $p$ to model this data? Perform all your operations in the cell given below. Do not change the seed value. Enter your answer correct to three decimal places.

![screenshot of Q1](screenshots/q01.png)


**Correct answer:** range: 0.5 – 0.6

---

## MLT W4 #081 Q2 — Question 2 / 10 (1 mark) — Typed answer (numeric / short text)

Sample $1000$ points from a Bernoulli distribution whose parameter is $p = 0.7$. Compute the maximum likelihood estimate of the parameter given this sample. Perform all your operations in the cell given below. Enter your answer correct to three decimal places.

Note

(1) The parameter $p$ of a Bernoulli distribution always points to $P(x = 1)$.

(2) It may seem pointless to compute the MLE when the parameter is already known to us. But this is a good exercise to verify our understanding of concepts with such toy-datasets.

![screenshot of Q2](screenshots/q02.png)


**Correct answer:** range: 0.7 – 0.8

---

## MLT W4 #081 Q3 — Question 3 / 10 (1 mark) — Typed answer (numeric / short text)

Plot a bar graph of the above sample. You can use the plt.bar method. To know more about a method in Google Colab type plt.bar? in a cell and run it.

![screenshot of Q3](screenshots/q03.png)


**Correct answer:** 0

---

## MLT W4 #081 Q4 — Question 4 / 10 (1 mark) — Typed answer (numeric / short text)

What is the impact of the size of the dataset on the MLE? Generate datasets of the following sizes:

(1) $n = 10$

(2) $n = 100$

(3) $n = 1000$

(4) $n = 10000$

(5) $n = 100000$

(6) $n = 1000000$

Sample each dataset from a Bernoulli distribution with parameter $p = 0.2$. For each dataset, first compute the MLE and then compute the difference (abs value) between the MLE and the true parameter. That is, compute the value $d$ for different values of $n$

$d(n) = |\hat{p}_{ML} - p|$

Plot $d(n)$ with respect to $n$. What do you observe?

![screenshot of Q4](screenshots/q04.png)


**Correct answer:** 0

---

## MLT W4 #081 Q5 — Question 5 / 10 (1 mark) — Typed answer (numeric / short text)

Sample $1000$ points from a six sided, biased die with faces: $1, 2, 3, 4, 5, 6$. The parameters corresponding to the six faces are:

$[0.1, 0.2, 0.3, 0.3, 0.05, 0.05]$

Note that this is a categorical distribution. Refer to the practice assignment for a similar problem. Find the maximum likelihood estimate of the parameter $p_3$ (corresponds to the third face). Perform all your operations in the cell given below. Enter your answer correct to three decimal places.

![screenshot of Q5](screenshots/q05.png)


**Correct answer:** range: 0.3 – 0.4

---

## MLT W4 #081 Q6 — Question 6 / 10 (1 mark) — Typed answer (numeric / short text)

Plot the bar graph for the above sample.

![screenshot of Q6](screenshots/q06.png)


**Correct answer:** 0

---

## MLT W4 #081 Q7 — Question 7 / 10 (1 mark) — Typed answer (numeric / short text)

Consider the following Gaussian distribution:

$\mathcal{N}(3, 1.5)$

Compute the density of the point $5$ with respect to this distribution. Enter your answer correct to three decimal places.

![screenshot of Q7](screenshots/q07.png)


**Correct answer:** range: 0.1 – 0.2

---

## MLT W4 #081 Q8 — Question 8 / 10 (1 mark) — Typed answer (numeric / short text)

Generate a dataset of $1000$ points from a Gaussian distribution with mean $3$ and standard deviation $1.5$. Find the maximum likelihood estimate of the mean for this dataset. Enter your answer correct to three decimal places. Use the cell given below for all your computations. You can search for the method to use from the NumPy docs. It is quite similar to what we did for the case of the Bernoulli and categorical distributions.

![screenshot of Q8](screenshots/q08.png)


**Correct answer:** range: 2.9 – 3

---

## MLT W4 #081 Q9 — Question 9 / 10 (1 mark) — Typed answer (numeric / short text)

Plot the histogram of the dataset given above. Use the plt.hist method.

![screenshot of Q9](screenshots/q09.png)


**Correct answer:** 0

---

## MLT W4 #081 Q10 — Question 10 / 10 (1 mark) — Typed answer (numeric / short text)

Plot the beta distribution for the following values:

(1) $\alpha = 5, \beta = 5$

(2) $\alpha = 5, \beta = 1.5$

(3) $\alpha = 1.5, \beta = 5$

(4) $\alpha = 0.5, \beta = 0.5$

Do not worry about the normalization constant. Use plt.subplot(2, 2, i) to plot all four distributions in a single figure. i should take the values 1, 2, 3 and 4 for these four subplots. If you are not sure how it works, google it. Stackoverflow will be of great help here.

![screenshot of Q10](screenshots/q10.png)


**Correct answer:** 0

---
