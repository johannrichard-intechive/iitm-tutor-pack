---
title: "Practice Assignment 8 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 8"
type: "Practice"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 10
question_types: {"Code / long answer": 6, "Single choice": 4}
answer_key: false
qid: "MLT W8 #145"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=169"
---

# Practice Assignment 8 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 8 · **Type:** Practice · **Questions:** 10

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W8 #145 Q1 — Question 1 / 10 (1 mark) — Code / long answer

Consider a 3-class classification dataset with labels $0, 1,$ and $2$. The data points belong to $\{0, 1, 2\}^3$. If we apply the generative model-based algorithm on the same dataset, how many parameters need to be estimated? Assume that the features given the label are not independent.

![screenshot of Q1](screenshots/q01.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W8 #145 Q2 — Question 2 / 10 (1 mark) — Code / long answer

In question $1$, if the features are conditionally independent given the labels, how many parameters need to be estimated?

![screenshot of Q2](screenshots/q02.png)


Your answer

Only numeric input is accepted for this question.

---

## Shared context

Common data for questions 3, 4, and 5.

Statement

Consider a naive Bayes model trained on the following data matrix $X$ of shape $(d,n)$ and corresponding label vector $y$:

$$X = \begin{bmatrix} 1 & 1 & 0\\ 0 & 1 & 0 \end{bmatrix}, \qquad y = [1,1,0]^T$$

Assume that $\hat{p}$ and $\hat{p}_j^{y_i}$ are estimates for $P(y=1)$ and $P(f_j=1\mid y=y_i)$, respectively.

Here, $f_i,\ i=1,2$ is the $i^{\text{th}}$ feature.

These parameters are estimated using MLE.

## MLT W8 #145 Q3 — Question 3 / 10 (1 mark) — Single choice

If a test point has label $0$, what will be the probability that the point is $[0, 0]^T$?

![screenshot of Q3](screenshots/q03.png)

- **A.** $\hat{p}_1^{0}\times \hat{p}^0_2 \times (1-\hat{p})$
- **B.** $(1-\hat{p}_1^{0})\times (1-\hat{p}^0_2) \times (1-\hat{p})$
- **C.** $\hat{p}_1^{0}\times \hat{p}^0_2$
- **D.** $(1-\hat{p}_1^{0}) \times (1-\hat{p}_2^0)$

---

## MLT W8 #145 Q4 — Question 4 / 10 (1 mark) — Code / long answer

What is the value of $p_1^1$?

![screenshot of Q4](screenshots/q04.png)


---

## MLT W8 #145 Q5 — Question 5 / 10 (1 mark) — Code / long answer

What will be the probability that a test data point $[0, 1]$ is labeled as $0$? Assume no smoothing of data is done.

![screenshot of Q5](screenshots/q05.png)


---

## MLT W8 #145 Q6 — Question 6 / 10 (1 mark) — Code / long answer

Consider a spam classification problem that was modeled using naive Bayes. The features take a value of $1$ or $0$ depending on whether a word is present in the email or not. Assume that the probability of a mail being spam is 0.2. The following table gives the estimation for conditional probabilities for some of the words:

![image](images/4817382683967488.png)
![image](images/5056434255429632.png)

Consider a mail with the following sentence: "Hurray! win exciting prizes"

With what probability the mail will be predicted spam? Assume that these are the only possible words (that is there are four features) in a mail. Write your answer correct to two decimal places. A

![screenshot of Q6](screenshots/q06.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W8 #145 Q7 — Question 7 / 10 (1 mark) — Single choice

A binary classification dataset contains only one feature and the data points given the label follow the gaussian distributions whose means and variances are already estimated as:

$x|(y=0) \sim \text{N}(0, 1)\\ x|(y=1) \sim \text{N}(2, 2)$

What will be the decision boundary learned using the naive Bayes algorithm? Assume that $\hat{p}$, an estimate for $P(y=1)$, is $0.5$.

Hint: Solve $P(y=1|x) = P(y=0|x)$

![screenshot of Q7](screenshots/q07.png)

- **A.** $\dfrac{x^2}{2}-\dfrac{(x-2)^2}{4} = \dfrac{1}{2}\ln 2$
- **B.** $\dfrac{x^2}{4}= \dfrac{1}{2}\ln 2$
- **C.** $4x= \ln 2+4$
- **D.** $\dfrac{x^2}{4}-\dfrac{(x-2)^2}{2} = \ln 2$

---

## MLT W8 #145 Q8 — Question 8 / 10 (1 mark) — Code / long answer

What will be the value of $\hat{p}$?

![screenshot of Q8](screenshots/q08.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W8 #145 Q9 — Question 9 / 10 (1 mark) — Single choice

What will be the value of $\hat{\mu}_0$?

![screenshot of Q9](screenshots/q09.png)

- **A.** $1.5$
- **B.** $1.55$
- **C.** $(1.5, 1.6)$
- **D.** $(2.23, 1.56)$

---

## MLT W8 #145 Q10 — Question 10 / 10 (1 mark) — Single choice

What will be the value of $\hat{\mu}_1$?

![screenshot of Q10](screenshots/q10.png)

- **A.** $2.23$
- **B.** $1.56$
- **C.** $(1.5, 1.6)$
- **D.** $(2.23, 1.56)$

---
