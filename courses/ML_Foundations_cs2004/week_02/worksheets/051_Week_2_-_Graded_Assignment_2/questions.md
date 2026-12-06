---
title: "Week 2 - Graded Assignment 2"
course: "Sep 2026 - ML Foundations"
course_code: "ns_26t3_cs2004"
week: "Week 2"
type: "Graded"
mode: "Graded"
deadline: "Oct 18, 2026 11:59 PM IST"
questions: 14
question_types: {"Multiple choice (select all that apply)": 3, "Single choice": 9, "Typed answer (numeric / short text)": 2}
answer_key: true
qid: "ML W2 #051"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=73"
---

# Week 2 - Graded Assignment 2

**Course:** Sep 2026 - ML Foundations · **Week:** Week 2 · **Type:** Graded · **Questions:** 14

**Answer key:** included (from the portal's Review page)

## ML W2 #051 Q1 — Question 1 / 14 (0 marks) — Multiple choice (select all that apply)

(0 marks) Which of the following functions is/are continuous? This question doesn't count towards grades. Ask the following questions.

(1) What is the domain of each function?

(2) What is the definition of continuity?

Have a discussion around these aspects in Discourse.

![screenshot of Q1](screenshots/q01.png)

- **A.** $\cfrac{1}{x-1}$
- **B.** $\cfrac{x^2-1}{x-1}$
- **C.** $\text{sign}(x-2)$
- **D.** $\sin(x)$

**Correct answer:** A, B, D

---

## ML W2 #051 Q2 — Question 2 / 14 (1 mark) — Single choice

Regarding a $d$-dimensional vector $x$, which of the following four options is not equivalent to the rest three options?

![screenshot of Q2](screenshots/q02.png)

- **A.** $x^Tx$
- **B.** $||x||^2$
- **C.** $\sum_{i=1}^{d}x_i^2$
- **D.** $xx^T$

**Correct answer:** D

---

## ML W2 #051 Q3 — Question 3 / 14 (1 mark) — Multiple choice (select all that apply)

Consider the following function:

$f(x)=$$ \begin{cases} 3x+3,& \text{if } x\geq 3\\ 2x+8, & \text{if } x < 3 \end{cases} $

Which of the following is/are true?

![screenshot of Q3](screenshots/q03.png)

- **A.** $f(x)$ is continuous at $x=3$.
- **B.** $f(x)$ is not continuous at $x=3$.
- **C.** $f(x)$ is differentiable at $x=3$.
- **D.** $f(x)$ is not differentiable at $x=3$.

**Correct answer:** B, D

---

## ML W2 #051 Q4 — Question 4 / 14 (1 mark) — Single choice

Find the best linear approximation of $e^{x}$ around $x=0$.

![screenshot of Q4](screenshots/q04.png)

- **A.** $e^x$
- **B.** $x$
- **C.** $1+x$
- **D.** $1-x$

**Correct answer:** C

---

## ML W2 #051 Q5 — Question 5 / 14 (1 mark) — Single choice

Find the best linear approximation to $\sqrt{x}$ around the point $x = 4$.

![screenshot of Q5](screenshots/q05.png)

- **A.** $\cfrac{1}{2} \cdot x$
- **B.** $\cfrac{1}{4} \cdot x + 1$
- **C.** $\cfrac{1}{4} \cdot x + 3$
- **D.** $\cfrac{1}{4} \cdot x - 1$

**Correct answer:** B

---

## ML W2 #051 Q6 — Question 6 / 14 (1 mark) — Multiple choice (select all that apply)

Which of the following pairs of vectors are perpendicular to each other?

![screenshot of Q6](screenshots/q06.png)

- **A.** [2, 3, 5] and [-2, 3, -1]
- **B.** [1, 0, 1] and [0, 1, 1]
- **C.** [2, 3, 5] and [-2, 3, -5]
- **D.** [0, 1, 0] and [0, 0, 1]
- **E.** [2, -3, 5] and [-2, 3, -5]
- **F.** [1, 0, 0] and [0, 1, 0]

**Correct answer:** A, D, F

---

## ML W2 #051 Q7 — Question 7 / 14 (1 mark) — Single choice

What is the linear approximation of $f(x,y) = x^3 + y^3$ around (2, 2)?

![screenshot of Q7](screenshots/q07.png)

- **A.** $4x+4y-8$
- **B.** $12x+12y-32$
- **C.** $12x+4y-8$
- **D.** $12x+12y+32$

**Correct answer:** B

---

## ML W2 #051 Q8 — Question 8 / 14 (1 mark) — Single choice

What is the gradient of $f(x, y) = x^3y^2$ at (1, 2)?

![screenshot of Q8](screenshots/q08.png)

- **A.** [12, 4]
- **B.** [4, 12]
- **C.** [1, 4]
- **D.** [4, 1]

**Correct answer:** A

---

## ML W2 #051 Q9 — Question 9 / 14 (1 mark) — Single choice

The gradient of $f=x^3+y^2+z^3$ at $x=0$, $y=1$ and $z=1$ is given by

![screenshot of Q9](screenshots/q09.png)

- **A.** [1, 2, 3]
- **B.** [-1, 2, 3]
- **C.** [0, 2, 3]
- **D.** [2, 0, 3]

**Correct answer:** C

---

## ML W2 #051 Q10 — Question 10 / 14 (1 mark) — Single choice

For two vectors a and b, which of the following is true as per Cauchy-Schwarz inequality?

(i) $a^T b \leq || a||*||b||$
(ii) $ a^Tb \geq - || a||*||b||$
(iii) $ a^T b \geq || a||*|| b||$
(iv) $ a^T b \leq - || a||*|| b||$

![screenshot of Q10](screenshots/q10.png)

- **A.** (i) only
- **B.** (ii) only
- **C.** (iii) only
- **D.** (iv) only
- **E.** (i) and (ii)
- **F.** (iii) and (iv)

**Correct answer:** E

---

## ML W2 #051 Q11 — Question 11 / 14 (1 mark) — Typed answer (numeric / short text)

The directional derivative of $f(x,y,z)=x^3+y^2+z^3$ at (1, 1, 1) in the direction of unit vector along $ v=[1, -2, 1]$ is (correct upto three decimal places)

![screenshot of Q11](screenshots/q11.png)


**Correct answer:** range: 0.775 – 0.856

---

## ML W2 #051 Q12 — Question 12 / 14 (1 mark) — Single choice

The direction of steepest ascent for the function $2x+y^3+4z$ at the point $(1, 0, 1)$ is

![screenshot of Q12](screenshots/q12.png)

- **A.** $\left[\begin{matrix} \frac{2}{\sqrt20}, & 0 & \frac{4}{\sqrt20}, \end{matrix}\right]$
- **B.** $\left[\begin{matrix} \frac{1}{\sqrt29}, & 0 & \frac{1}{\sqrt29}, \end{matrix}\right]$
- **C.** $\left[\begin{matrix} \frac{-2}{\sqrt29}, & 0 & \frac{4}{\sqrt29}, \end{matrix}\right]$
- **D.** $\left[\begin{matrix} \frac{2}{\sqrt20}, & 0 & \frac{-4}{\sqrt20}, \end{matrix}\right]$

**Correct answer:** A

---

## ML W2 #051 Q13 — Question 13 / 14 (1 mark) — Typed answer (numeric / short text)

The directional derivative of $f(x,y,z)=x+y+z$ at $(-1, 1, 0)$ in the direction of unit vector along [1, -1, 1] is  (correct upto three decimal places)

![screenshot of Q13](screenshots/q13.png)


**Correct answer:** range: 0.548 – 0.605

---

## ML W2 #051 Q14 — Question 14 / 14 (1 mark) — Single choice

Which of the following is the equation of the line passing through $[7, 8, 6]$ in the direction of vector $[1, 2, 3]$

![screenshot of Q14](screenshots/q14.png)

- **A.** $[1, 2, 3] + \alpha[-6, -6, 3]$
- **B.** $[7, 8, 9] + \alpha[-6, -6, 3]$
- **C.** $[1, 2, 3] + \alpha[6, 6, 3]$
- **D.** $[7, 8, 6] + \alpha[6, 6, 3]$
- **E.** $[7, 8, 6] + \alpha[1, 2, 3]$
- **F.** $[1, 2, 3] + \alpha[7, 8, 6]$

**Correct answer:** E

---
