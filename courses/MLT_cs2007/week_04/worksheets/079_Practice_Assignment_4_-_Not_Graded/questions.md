---
title: "Practice Assignment 4 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 4"
type: "Practice"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 9
question_types: {"Single choice": 4, "Code / long answer": 5}
answer_key: false
qid: "MLT W4 #079"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=99"
---

# Practice Assignment 4 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 4 · **Type:** Practice · **Questions:** 9

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W4 #079 Q1 — Question 1 / 9 (1 mark) — Single choice

Consider a dataset that has only $100$ points, out of which $20$ points have the value $1$, $50$ have value $2$ and $30$ have value $3$. We use a categorical distribution <https://en.wikipedia.org/wiki/Categorical_distribution> to model this data. The parameters of the distribution are:

$p = P(x = 1),\quad q = P(x = 2),\quad r = P(x = 3)$

If the distribution seems unfamiliar to you, think about an imaginary dice with three faces. What is the likelihood function for this data under this distribution?

![screenshot of Q1](screenshots/q01.png)

- **A.** $p^{30} \cdot q^{50} \cdot r^{20}$
- **B.** $(p + q + r)^{100}$
- **C.** $p^{20} \cdot q^{50} \cdot r^{30}$

---

## MLT W4 #079 Q2 — Question 2 / 9 (1 mark) — Code / long answer

What is the value of $p + q + r$? Enter your answer correct to two decimal places.

![screenshot of Q2](screenshots/q02.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W4 #079 Q3 — Question 3 / 9 (1 mark) — Code / long answer

What is the maximum likelihood estimate of $p$? Enter your answer correct to two decimal places.

![screenshot of Q3](screenshots/q03.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W4 #079 Q4 — Question 4 / 9 (1 mark) — Single choice

Consider a dataset of $n$ data-points, $D = {x_1, \cdots, x_n}$. If we assume these points to have been generated from a Gaussian distribution, $\mathcal{N}(\mu, \sigma^2)$, what is the expression for the log-likelihood after removing constant terms?

(1) Constant terms are those that don't depend on either $\mu$ or $\sigma^2$

(2) $\log$ always means $\log_e$ unless otherwise specified.

![screenshot of Q4](screenshots/q04.png)

- **A.** $\cfrac{1}{2 \sigma^2} \cdot \sum \limits_{i = 1}^{n} (x_i - \mu)^2$
- **B.** $-\log \sigma - \cfrac{1}{2 \sigma^2} \cdot \sum \limits_{i = 1}^{n} (x_i - \mu)^2$
- **C.** $-n \log \sigma - \cfrac{1}{2 \sigma^2} \cdot \sum \limits_{i = 1}^{n} (x_i - \mu)^2$
- **D.** $n \log \sigma + \cfrac{1}{2 \sigma^2} \cdot \sum \limits_{i = 1}^{n} (x_i - \mu)^2$

---

## MLT W4 #079 Q5 — Question 5 / 9 (1 mark) — Code / long answer

Consider a dataset of heights of $300$ individuals. The first $100$ are drawn from the active pool of basketball players in the NBA. The next $100$ are drawn from the list of chess grand masters. The last $100$ are drawn randomly from the city of Chennai. All $300$ individuals are in the age-group of $20$ to $25$. If we use a GMM to understand this data, what is a good choice of $K$, the number of mixtures?

![screenshot of Q5](screenshots/q05.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W4 #079 Q6 — Question 6 / 9 (1 mark) — Code / long answer

Consider the histogram of one million points sampled from a GMM with three mixtures as shown in the figure below. The mixtures are labeled from left to right as $1$, $2$ and $3$. The mean for each mixture is one of the ticks displayed on the x-axis. All the mixtures have unit variance:

![image](images/6215635056984064.png)

![screenshot of Q6](screenshots/q06.png)


Question 6 / 9
Flag for review
1 mark

What is the mean of mixture-3? Note that the mean is an integer here.

Your answer

Only numeric input is accepted for this question.

---

## MLT W4 #079 Q7 — Question 7 / 9 (1 mark) — Single choice

Consider the histogram of one million points sampled from a GMM with three mixtures as shown in the figure below. The mixtures are labeled from left to right as $1$, $2$ and $3$. The mean for each mixture is one of the ticks displayed on the x-axis. All the mixtures have unit variance:

![image](images/6215635056984064.png)

![screenshot of Q7](screenshots/q07.png)

- **A.** $\pi_1 = \pi_2 = \pi_3 = \frac{1}{3}$
- **B.** $\pi_1 = 0.4, \pi_2 = 0.1, \pi_3 = 0.4$
- **C.** $\pi_1 = 0.7, \pi_2 = 0.2, \pi_1 = 0.1$
- **D.** $\pi_1 = 0.4, \pi_2 = 0.4, \pi_3 = 0.1$

---

## MLT W4 #079 Q8 — Question 8 / 9 (1 mark) — Code / long answer

Consider the histogram of one million points sampled from a GMM with three mixtures as shown in the figure below. The mixtures are labeled from left to right as $1$, $2$ and $3$. The mean for each mixture is one of the ticks displayed on the x-axis. All the mixtures have unit variance:

![image](images/6215635056984064.png)

![screenshot of Q8](screenshots/q08.png)


Question 8 / 9
Flag for review
1 mark

If the point $-3$ is observed, what is the probability that it has come from mixture-2? Use the values of $\pi_1, \pi_2, \pi_3$ obtained from the previous question. Enter your answer correct to two decimal places.

Your answer

Only numeric input is accepted for this question.

---

## MLT W4 #079 Q9 — Question 9 / 9 (1 mark) — Single choice

Consider the histogram of one million points sampled from a GMM with three mixtures as shown in the figure below. The mixtures are labeled from left to right as $1$, $2$ and $3$. The mean for each mixture is one of the ticks displayed on the x-axis. All the mixtures have unit variance:

![image](images/6215635056984064.png)

![screenshot of Q9](screenshots/q09.png)

- **A.** $\hat{\mu}_1$ is very close to $\hat{\mu}_2$ but both are not close to $0$
- **B.** $\hat{\mu}_1$ is not close to $\hat{\mu}_2$ and neither of them is close to $0$
- **C.** $\hat{\mu}_1$ is very close to $\hat{\mu}_2$ and both are close to $0$

---
