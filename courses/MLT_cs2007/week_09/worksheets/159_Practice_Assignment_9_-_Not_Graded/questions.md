---
title: "Practice Assignment 9 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 9"
type: "Practice"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 9
question_types: {"Single choice": 9}
answer_key: false
qid: "MLT W9 #159"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=184"
---

# Practice Assignment 9 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 9 · **Type:** Practice · **Questions:** 9

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W9 #159 Q1 — Question 1 / 9 (1 mark) — Single choice

Which of the following data sets is/are linearly separable?

D1: $\left(\begin{bmatrix} 1 \\ 2 \end{bmatrix}, +1\right)$, $\left(\begin{bmatrix} 1 \\ -2 \end{bmatrix}, +1\right)$, $\left(\begin{bmatrix} -2 \\ 1 \end{bmatrix}, -1\right)$, $\left(\begin{bmatrix} -3 \\ 2 \end{bmatrix}, -1\right)$, $\left(\begin{bmatrix} 3 \\ 2 \end{bmatrix}, +1\right)$ $\left(\begin{bmatrix} -3 \\ 3 \end{bmatrix}, -1\right)$,

D2: $\left(\begin{bmatrix} 2 \\ 0 \end{bmatrix}, +1\right)$, $\left(\begin{bmatrix} 2 \\ 1 \end{bmatrix}, +1\right)$, $\left(\begin{bmatrix} 3 \\ 1 \end{bmatrix}, -1\right)$, $\left(\begin{bmatrix} -1 \\ 0 \end{bmatrix}, -1\right)$, $\left(\begin{bmatrix} -1 \\ -1 \end{bmatrix}, -1\right)$ $\left(\begin{bmatrix} -2 \\ 0 \end{bmatrix}, -1\right)$,

![screenshot of Q1](screenshots/q01.png)

- **A.** D1
- **B.** D2
- **C.** Both D1 and D2
- **D.** Neither D1 nor D2

---

## MLT W9 #159 Q2 — Question 2 / 9 (1 mark) — Single choice

Consider the following data set with three data points:

$\left(\begin{bmatrix} 0 \\ 2 \end{bmatrix}, +1\right)$, $\left(\begin{bmatrix} 0 \\ -2 \end{bmatrix}, +1\right)$, $\left(\begin{bmatrix} -2 \\ 1 \end{bmatrix}, -1\right)$

If the Perceptron algorithm is applied to this data with the initial weight vector $w^0$ to be a zero vector, what will be the outcome? While looking for mistakes, cycle through the points form left to right.

![screenshot of Q2](screenshots/q02.png)

- **A.** The algorithm will converge with $w = \begin{bmatrix} 2 \\ -1 \end{bmatrix}$
- **B.** The algorithm will converge with $w = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$
- **C.** The algorithm will converge with $w = \begin{bmatrix} -2 \\ 1 \end{bmatrix}$
- **D.** The algorithm will never converge.

---

## MLT W9 #159 Q3 — Question 3 / 9 (1 mark) — Single choice

Assume that Perceptron algorithm is applied to a data set in which the maximum of the lengths of the data points is 4. Assume that the squared length of the weight vector in an iteration of the algorithm is 36. As per the given information, which of the following can be a valid squared length of the new weight vector obtained in the next iteration?

![screenshot of Q3](screenshots/q03.png)

- **A.** 45
- **B.** 55
- **C.** 60
- **D.** 65

---

## MLT W9 #159 Q4 — Question 4 / 9 (1 mark) — Single choice

Assume that Perceptron algorithm is applied to a data set in which the maximum of the lengths of the data points is 4 and the value of margin ($\gamma$) is 1. What is the maximum number of mistakes that can be made by the algorithm on this data?

![screenshot of Q4](screenshots/q04.png)

- **A.** 10
- **B.** 13
- **C.** 16
- **D.** 19

---

## MLT W9 #159 Q5 — Question 5 / 9 (1 mark) — Single choice

Assume that each of the four corners of a unit square represents a data point. Each of these data points can either be assigned a positive class or a negative class.

(a) How many different data sets (as per different assignments of positive and negative labels) will be possible using these data points?

(b) Out of those data sets, how many will the Perceptron algorithm be able to correctly classify?

![screenshot of Q5](screenshots/q05.png)

- **A.** (a): 8, (b): 4
- **B.** (a):8, (b): 6
- **C.** (a): 16, (b): 14
- **D.** (a):16, (b):12

---

## MLT W9 #159 Q6 — Question 6 / 9 (1 mark) — Single choice

Assume that you trained a Perceptron and after training got finished, you found that the data that was used for training had been accidentally labeled opposite to what it should have been, i.e., every example that was labelled +1 should have been a -1, and vice versa.

Assume that you no longer have the data and have no ability to change the code that uses the perceptron to flip its answers. All you have access to is the weight vector of the perceptron ($w_{incorrect}$). How would you change the weights to obtain $w_{updated}$ in order to flip all the answers? You may assume that there are no data points that fall exactly on the boundary between the two classes.

![screenshot of Q6](screenshots/q06.png)

- **A.** $w_{updated} = -1* w_{incorrect}$
- **B.** $w_{updated} = 1- w_{incorrect}$
- **C.** $w_{updated} = 1 + w_{incorrect}$
- **D.** $w_{updated} = -1/ w_{incorrect}$

---

## MLT W9 #159 Q7 — Question 7 / 9 (1 mark) — Single choice

Assume that in the truth tables of logic gates OR, AND and XOR, every occurrence of 0 is replaced by -1 and every occurrence of 1 is replaced by +1. In this way, three different data sets are generated respectively.

Perceptron algorithm will not be able to correctly classify the data set produced by which of the three gates?

In this question, assume that it is not necessary for the separator to pass through origin.

![screenshot of Q7](screenshots/q07.png)

- **A.** OR
- **B.** AND
- **C.** XOR
- **D.** None of these
- **E.** All of these

---

## MLT W9 #159 Q8 — Question 8 / 9 (1 mark) — Single choice

Consider the following three data sets, where a white circle represents a negative class and a black circle represents a positive class:

![image](images/4589955642818560.png)

Which of these data sets will the Perceptron Algorithm be able to correctly classify?

![screenshot of Q8](screenshots/q08.png)

- **A.** 1 only
- **B.** 1 and 3
- **C.** 2 only
- **D.** 3 only
- **E.** All of these
- **F.** None of these

---

## MLT W9 #159 Q9 — Question 9 / 9 (1 mark) — Single choice

Consider two points $x_1$ and $x_2$ with $w^Tx$ value of 10 and -10 respectively. Let $p_{x_1}$ and $p_{x_2}$ be the probabilities returned by Logistic Regression for these two data points. Which of the following is correct?

![screenshot of Q9](screenshots/q09.png)

- **A.** $p_{x_1}$ will be same as $p_{x_2}$.
- **B.** $p_{x_2}$ will be much higher than $p_{x_1}$.
- **C.** $p_{x_1}$ will be much higher than $p_{x_2}$.

---
