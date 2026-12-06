---
title: "Practice assignment 9 - Not Graded"
course: "Sep 2026 - ML Foundations"
course_code: "ns_26t3_cs2004"
week: "Week 9"
type: "Practice"
mode: "Practice"
deadline: "Jan 31, 2027 11:59 PM IST"
questions: 15
question_types: {"Single choice": 9, "Multiple choice (select all that apply)": 5, "Code / long answer": 1}
answer_key: false
qid: "ML W9 #153"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=191"
---

# Practice assignment 9 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Week:** Week 9 · **Type:** Practice · **Questions:** 15

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## ML W9 #153 Q1 — Question 1 / 15 (1 mark) — Single choice

Given if $x_1, x_2, \frac{x_1 + x_2}{2} \in S$ then $\frac{3}{4}x_1 + \frac{1}{4}x_2 \in S$. Is this a true statement?

![screenshot of Q1](screenshots/q01.png)

- **A.** Yes
- **B.** No

---

## ML W9 #153 Q2 — Question 2 / 15 (1 mark) — Multiple choice (select all that apply)

Which of the following is a convex function?

![screenshot of Q2](screenshots/q02.png)

- **A.** $f(x) = ax + b$ over $\mathbb{R}$ where $a,b \in \mathbb{R}$
- **B.** $f(x) = e^{ax}$ over $\mathbb{R}$ where $a \in \mathbb{R}$
- **C.** $f(x) = x^{2}$ over $\mathbb{R}$
- **D.** $f(x) = x^{3}$ over $\mathbb{R}$

---

## ML W9 #153 Q3 — Question 3 / 15 (1 mark) — Single choice

What is the value of $a$, the function $f:\mathbb{R} \rightarrow \mathbb{R}, f(x,y) = ax^4+8y$ is a convex function

![screenshot of Q3](screenshots/q03.png)

- **A.** $a \geqslant 0$
- **B.** $a < 1$
- **C.** $a \ge 1$
- **D.** None of these

---

## ML W9 #153 Q4 — Question 4 / 15 (1 mark) — Single choice

Which of the following hessian matrix corresponds to the convex function?

![screenshot of Q4](screenshots/q04.png)

- **A.** $\begin{bmatrix} -2 & 2 \\ 2 & -2 \end{bmatrix}$
- **B.** $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$
- **C.** $\begin{bmatrix} -2 & 2 \\ 2 & 0 \end{bmatrix}$
- **D.** $\begin{bmatrix} -2 & 2 \\ 2 & 2 \end{bmatrix}$

---

## ML W9 #153 Q5 — Question 5 / 15 (1 mark) — Multiple choice (select all that apply)

Let $A$ be a symmetric matrix and let the function $f: \mathbb{R}^d \rightarrow \mathbb{R}, f(x) = x^TAx$. $f$ is convex if

![screenshot of Q5](screenshots/q05.png)

- **A.** A is positive definite matrix
- **B.** A is positive semi-definite matrix
- **C.** A is negative definite matrix
- **D.** A is negative semi-definite matrix

---

## ML W9 #153 Q6 — Question 6 / 15 (1 mark) — Multiple choice (select all that apply)

A twice differentiable function $f: \mathbb{R}^n \rightarrow \mathbb{R}$ is convex if and only if for all $x, y \in \mathbb{R}^n$

![screenshot of Q6](screenshots/q06.png)

- **A.** Hessian matrix is positive definite
- **B.** Hessian matrix is positive semi-definite
- **C.** Hessian matrix is negative definite
- **D.** Hessian matrix is negative semi-definite

---

## ML W9 #153 Q7 — Question 7 / 15 (1 mark) — Single choice

Given a function $f: \mathbb{R}^n \rightarrow \mathbb{R}$, the linear approximation of a function $f$ at the point $(x + \epsilon d)$ is:

![screenshot of Q7](screenshots/q07.png)

- **A.** $f(x) + \epsilon \ d^T \nabla f(x)$
- **B.** $f(x) + \epsilon \ \nabla f(x)$
- **C.** $f(x) + d^T \nabla f(x)$
- **D.** None of these

---

## ML W9 #153 Q8 — Question 8 / 15 (1 mark) — Multiple choice (select all that apply)

A function in one variable is said to be convex function if it has:

![screenshot of Q8](screenshots/q08.png)

- **A.** Positive curvature
- **B.** Negative curvature
- **C.** Non-positive curvature
- **D.** Non-negative curvature

---

## ML W9 #153 Q9 — Question 9 / 15 (1 mark) — Single choice

What is the relationship between eigenvalues of the hessian matrix of twice differentiable convex function?

![screenshot of Q9](screenshots/q09.png)

- **A.** All eigenvalues are non-negative
- **B.** Eigenvalues are both positive and negative
- **C.** All eigenvalues are non-positive
- **D.** There is no relationship

---

## ML W9 #153 Q10 — Question 10 / 15 (1 mark) — Single choice

A batch of cookies requires 4 cups of flour, and a cake requires 7 cups of flour. What would be the constraint limiting the amount of cookies(a) and cakes(b) that can be made with 50 cups of flour.

![screenshot of Q10](screenshots/q10.png)

- **A.** $4a+7b \le 50$
- **B.** $7a+4b \le 50$
- **C.** $11(a+b) \le 50$
- **D.** $4a . 7b \le 50$

---

## ML W9 #153 Q11 — Question 11 / 15 (1 mark) — Single choice

If objective function which is to be minimised is $f(x,y,z)=x+z$ and the constrained equation is $g(x,y,z)=x^2+y^2+z^2=1$. The point where minimum value occurs will be

![screenshot of Q11](screenshots/q11.png)

- **A.** $(\frac{1}{\sqrt{2}},0,\frac{-1}{\sqrt{2}})$
- **B.** $(\frac{-1}{\sqrt{2}},0,\frac{1}{\sqrt{2}})$
- **C.** $(\frac{-1}{\sqrt{2}},0,\frac{-1}{\sqrt{2}})$
- **D.** $(\frac{1}{\sqrt{2}},0,\frac{1}{\sqrt{2}})$

---

## ML W9 #153 Q12 — Question 12 / 15 (1 mark) — Single choice

If objective function which is to be maximized is $f(x,y,z)=x+z$ and the constrained equation is $g(x,y,z)=x^2+y^2+z^2=1$. The point where maximum value occurs will be

![screenshot of Q12](screenshots/q12.png)

- **A.** $(\frac{1}{\sqrt{2}},0,\frac{-1}{\sqrt{2}})$
- **B.** $(\frac{-1}{\sqrt{2}},0,\frac{1}{\sqrt{2}})$
- **C.** $(\frac{-1}{\sqrt{2}},0,\frac{-1}{\sqrt{2}})$
- **D.** $(\frac{1}{\sqrt{2}},0,\frac{1}{\sqrt{2}})$

---

## ML W9 #153 Q13 — Question 13 / 15 (1 mark) — Single choice

Find the points on the surface $y^2 = 1 + xz$ that are closest to the origin.

![screenshot of Q13](screenshots/q13.png)

- **A.** $(0,-1,0)$
- **B.** $(1,1,1)$
- **C.** $(0,0,0)$
- **D.** $(0,2,0)$
- **E.** $(1,2,0)$

---

## ML W9 #153 Q14 — Question 14 / 15 (1 mark) — Code / long answer

The absolute minimum value of the function $f(x,y)=x y^2$ on the circle $x^2+y^2=1$ is _______

(Note: Enter answer upto two decimal points)

![screenshot of Q14](screenshots/q14.png)


Your answer

Only numeric input is accepted for this question.

---

## ML W9 #153 Q15 — Question 15 / 15 (1 mark) — Multiple choice (select all that apply)

The minimum value of the function $f(x,y)=x y^2$ on the circle $x^2+y^2=1$ occurs at the below points:

![screenshot of Q15](screenshots/q15.png)

- **A.** $(\sqrt{3}/3,\sqrt{6}/3,)$
- **B.** $(-\sqrt{3}/3,\sqrt{6}/3)$
- **C.** $(\sqrt{3}/3,-\sqrt{6}/3)$
- **D.** $(-\sqrt{3}/3,-\sqrt{6}/3)$

---
