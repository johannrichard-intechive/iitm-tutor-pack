---
title: "AQ7.1: Activity Questions 1 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 7"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 7
question_types: {"Single choice": 5, "Code / long answer": 1, "Multiple choice (select all that apply)": 1}
answer_key: false
qid: "MLT W7 #120"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=143"
---

# AQ7.1: Activity Questions 1 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 7 · **Type:** Activity Questions · **Questions:** 7

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W7 #120 Q1 — Question 1 / 7 (1 mark) — Single choice

Which of the following is the set of labels used in a binary classification problem?

![screenshot of Q1](screenshots/q01.png)

- **A.** It is always ${0, 1}$
- **B.** It is always ${-1, 1}$
- **C.** Either ${0, 1}$ or ${1, -1}$

---

## MLT W7 #120 Q2 — Question 2 / 7 (1 mark) — Single choice

If $h$ is a function that we are trying to learn in a binary classification problem with $d$ features, which of the following is true?

![screenshot of Q2](screenshots/q02.png)

- **A.** $h: \mathbb{R}^{d} \rightarrow [0, 1]$
- **B.** $h: \mathbb{R}^{d} \rightarrow \mathbb{R}$
- **C.** $h: \mathbb{R} \rightarrow \mathbb{R}$
- **D.** $h: \mathbb{R}^{d} \rightarrow \{0, 1\}$

---

## MLT W7 #120 Q3 — Question 3 / 7 (1 mark) — Single choice

Consider the following indicator function:

$\mathbb{1}(z \text{ is a prime number})$

Select all true statements.

![screenshot of Q3](screenshots/q03.png)

- **A.** $\mathbb{1}(3) = 0,\quad \mathbb{1}(10) = 1$
- **B.** $\mathbb{1}(3) = 1,\quad \mathbb{1}(10) = 0$
- **C.** $\mathbb{1}(3) = 1,\quad \mathbb{1}(10) = 1$
- **D.** $\mathbb{1}(3) = 0,\quad \mathbb{1}(10) = 0$

---

## MLT W7 #120 Q4 — Question 4 / 7 (1 mark) — Single choice

Which of the following is the expression for the loss function of a classifier $h$ for a binary classification problem on a dataset of $n$ points?

![screenshot of Q4](screenshots/q04.png)

- **A.** $\cfrac{1}{n} \cdot \sum \limits_{i = 1}^{n}\mathbb{1}\left( h(x_i) \neq y_i \right)$
- **B.** $\cfrac{1}{n} \cdot \sum \limits_{i = 1}^{n}\mathbb{1}\left( h(x_i) = y_i \right)$

---

## MLT W7 #120 Q5 — Question 5 / 7 (1 mark) — Code / long answer

Consider a classifier $h$ trained on a dataset for a binary classification problem. $h$ is tested on a dataset of $200$ points out of which it correctly classifies $120$ of them. What is the value of the loss function for $h$ on this dataset?

![screenshot of Q5](screenshots/q05.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W7 #120 Q6 — Question 6 / 7 (1 mark) — Single choice

What is the range of values that the $0-1$ loss function can take on the training dataset?

![screenshot of Q6](screenshots/q06.png)

- **A.** $(-\infty, \infty)$
- **B.** $[0, \infty)$
- **C.** $[-1, 1]$
- **D.** $[0, 1]$
- **E.** $(0, 1)$

---

## MLT W7 #120 Q7 — Question 7 / 7 (1 mark) — Multiple choice (select all that apply)

Consider a dataset in $\mathbb{R}^{3}$ for a binary classification problem. The feature vector is represented by $\mathbf{x} = \begin{bmatrix}x_1 & x_2 & x_3\end{bmatrix}^T$. Select all functions $h$ that belong to $\mathcal{H}_{\text{linear}}$.

![screenshot of Q7](screenshots/q07.png)

- **A.** $\text{sign}(3x_1 + 5x_2 - 10x_3)$
- **B.** $\text{sign}(x_1 + x_2)$
- **C.** $\text{sign}(x_1 + 2x_1x_2 - 5x_1x_3 + x_3)$
- **D.** $\text{sign}(x_1^2 + 2x_1x_2 + x_3^2)$

---
