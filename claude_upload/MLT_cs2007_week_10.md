# Sep 2026 - MLT — Week 10

Images are referenced by path inside the pack; upload the week's images or screenshots alongside this file if a question depends on a figure.

# Lessons

# L10.1 Perceptrons and Margin

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=189

**Video:** https://www.youtube.com/watch?v=-guLBqucS_I

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# L10.2 Maximum margin: Formulation

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=191

**Video:** https://www.youtube.com/watch?v=ZzWFdt_6KLA

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# L10.3 Constrained Optimization

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=193

**Video:** https://www.youtube.com/watch?v=7Th2YgPMnk0

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# L10.4 Formulating the Dual Problem

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=195

**Video:** https://www.youtube.com/watch?v=85BxDKkiK4c

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# L10.5 Support Vector Machine

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=197

**Video:** https://www.youtube.com/watch?v=2LnQ2r7Q3-0

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# L10.6 Soft Margin SVM

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Kind:** Video
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=199

**Video:** https://www.youtube.com/watch?v=leolYGmaFLM

Objectives

Objectives not available for this lesson

Video Transcript

Transcript not available for this lesson.


# Tutorial Session - Week 10

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Kind:** Lesson
**Source:** https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=204

Click here to view the Session <https://drive.google.com/file/d/1pOsR2-ZJMgPtMPGCe0aPkbmkkG9jIz_7/view?usp=sharing>


# Worksheets


# AQ10.1: Activity Questions 1 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W10 #164 Q1 — Question 1 / 4 (1 mark) — Single choice

Given a linearly separable dataset, consider two different runs of the perceptron algorithm. The weight vectors obtained at convergence are $\mathbf{w}_1$ and $\mathbf{w}_2$ respectively for these two runs. The margins for these two classifiers are $1$ and $5$ respectively. Which of the following statements is true?

![screenshot of Q1](courses/MLT_cs2007/week_10/worksheets/164_AQ10.1_Activity_Questions_1_-_Not_Graded/screenshots/q01.png)

- **A.** $\mathbf{w}_1$ is a better choice than $\mathbf{w}_2$
- **B.** $\mathbf{w}_2$ is a better choice than $\mathbf{w}_1$
- **C.** Both are equally good choices

---

## MLT W10 #164 Q2 — Question 2 / 4 (1 mark) — Single choice

In the previous question, let $\mathbf{w^{*}}$ be the optimal weight vector with the largest possible margin which is $10$. What can you say about the number of mistakes made by the perceptron in the first and second runs? Assume that the radius of the ball within which all points lie is $R = 20$.

![screenshot of Q2](courses/MLT_cs2007/week_10/worksheets/164_AQ10.1_Activity_Questions_1_-_Not_Graded/screenshots/q02.png)

- **A.** The first perceptron makes at most $400$ mistakes while the second one makes at most $16$ mistakes
- **B.** Both of them make at most $4$ mistakes
- **C.** Both of them make at most $400$ mistakes
- **D.** Both of them make at most $16$ mistakes

---

## MLT W10 #164 Q3 — Question 3 / 4 (1 mark) — Single choice

Is the following statement true or false:

The weight vector output by the perceptron algorithm on a linearly separable dataset is the one that has the largest margin.

![screenshot of Q3](courses/MLT_cs2007/week_10/worksheets/164_AQ10.1_Activity_Questions_1_-_Not_Graded/screenshots/q03.png)

- **A.** True
- **B.** False

---

## MLT W10 #164 Q4 — Question 4 / 4 (1 mark) — Single choice

For classifiers trained on linearly separable data, why is a large margin preferable?

![screenshot of Q4](courses/MLT_cs2007/week_10/worksheets/164_AQ10.1_Activity_Questions_1_-_Not_Graded/screenshots/q04.png)

- **A.** Large margin classifiers are capable of generalizing better to unseen data
- **B.** Training a large margin classifier is trivial
- **C.** Perceptrons always produce classifiers with the largest margin and training a perceptron is quite easy

---



# AQ10.2: Activity Questions 2 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Type:** Activity Questions · **Questions:** 6

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W10 #166 Q1 — Question 1 / 6 (1 mark) — Multiple choice (select all that apply)

What are the constraints for the data-point $(x_i, y_i)$ given a linearly separable data with $\gamma$ margin? Exactly two options are correct. The two correct options are equivalent ways of formulating the same constraint.

![screenshot of Q1](courses/MLT_cs2007/week_10/worksheets/166_AQ10.2_Activity_Questions_2_-_Not_Graded/screenshots/q01.png)

- **A.** $(\mathbf{w}^T \mathbf{x}_i)y_i \geq \gamma$
- **B.** $\begin{aligned} \mathbf{w}^T \mathbf{x_i} &\geq \gamma,\quad \text{ if }\ y_i = 1\\ \mathbf{w}^T \mathbf{x_i} &\geq \gamma,\quad \text{ if }\ y_i = -1 \end{aligned}$
- **C.** $\begin{aligned} \mathbf{w}^T \mathbf{x_i} &\geq \gamma,\quad \text{ if }\ y_i = 1\\ \mathbf{w}^T \mathbf{x_i} &\leq \gamma,\quad \text{ if }\ y_i = -1 \end{aligned}$
- **D.** $\begin{aligned} \mathbf{w}^T \mathbf{x_i} &\leq \gamma,\quad \text{ if }\ y_i = 1\\ \mathbf{w}^T \mathbf{x_i} &\leq \gamma,\quad \text{ if }\ y_i = -1 \end{aligned}$
- **E.** $\begin{aligned} \mathbf{w}^T \mathbf{x_i} &\geq \gamma,\quad \ \ \ \text{ if }\ y_i = 1\\ \mathbf{w}^T \mathbf{x_i} &\leq -\gamma,\quad \text{ if }\ y_i = -1 \end{aligned}$

---

## MLT W10 #166 Q2 — Question 2 / 6 (1 mark) — Multiple choice (select all that apply)

Select all true statements.

![screenshot of Q2](courses/MLT_cs2007/week_10/worksheets/166_AQ10.2_Activity_Questions_2_-_Not_Graded/screenshots/q02.png)

- **A.** $\mathbf{w}^T \mathbf{x} = 0$ is the equation of a hyperplane passing through the origin.
- **B.** $\mathbf{w}^T \mathbf{x} = \gamma$ is the equation of a hyperplane parallel to the one given in option-(a)
- **C.** $(2\mathbf{w})^T \mathbf{x} = 2 \cdot \gamma$ is the same hyperplane as the one given option-(b)

---

## MLT W10 #166 Q3 — Question 3 / 6 (1 mark) — Single choice

What is the optimal value of $\gamma^{*}$ for the following optimization problem?

$\max \limits_{\mathbf{w}, \gamma}\quad \gamma\\ \text{sub. to}\quad (\mathbf{w}^T \mathbf{x}_i) y_i \geq \gamma$

![screenshot of Q3](courses/MLT_cs2007/week_10/worksheets/166_AQ10.2_Activity_Questions_2_-_Not_Graded/screenshots/q03.png)

- **A.** It is the $\gamma$ corresponding to the classifier that has the maximum margin (width).
- **B.** $0$
- **C.** $1$
- **D.** $\infty$

---

## MLT W10 #166 Q4 — Question 4 / 6 (1 mark) — Code / long answer

What is the width (distance) between the two bounding planes $\mathbf{w}^T \mathbf{x} = -1$ and $\mathbf{w}^T \mathbf{x} = 1$ for $\mathbf{w} = [1 \quad \sqrt{2} \quad -\sqrt{13}]^T$?

Note: the exact value of the width is different from the solution to the optimization problem that is discussed in the lecture.

![screenshot of Q4](courses/MLT_cs2007/week_10/worksheets/166_AQ10.2_Activity_Questions_2_-_Not_Graded/screenshots/q04.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #166 Q5 — Question 5 / 6 (1 mark) — Single choice

If we have two classifiers $\mathbf{w}_1$ and $\mathbf{w}_2$ with $||\mathbf{w}_1||^2 > ||\mathbf{w}_2||^2$, what can you say about their corresponding widths?

![screenshot of Q5](courses/MLT_cs2007/week_10/worksheets/166_AQ10.2_Activity_Questions_2_-_Not_Graded/screenshots/q05.png)

- **A.** The first classifier will have a wider width.
- **B.** The second classifier will have a wider width.
- **C.** The two classifiers will have equal width.

---

## MLT W10 #166 Q6 — Question 6 / 6 (1 mark) — Single choice

What is the final form of the optimization problem for the max-margin classifier?

![screenshot of Q6](courses/MLT_cs2007/week_10/worksheets/166_AQ10.2_Activity_Questions_2_-_Not_Graded/screenshots/q06.png)

- **A.** $\max \limits_{\mathbf{w}}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2$
- **B.** $\min \limits_{\mathbf{w}}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2$
- **C.** $\min \limits_{\mathbf{w}}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2\\ \text{sub. to} \quad (\mathbf{w}^T \mathbf{x}_i) \cdot y_i \geq 1, \quad \forall i$
- **D.** $\min \limits_{\mathbf{w}, \gamma}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2\\ \text{sub. to} \quad (\mathbf{w}^T \mathbf{x}_i) \cdot y_i \geq \gamma, \quad \forall i$

---



# AQ10.3: Activity Questions 3 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Type:** Activity Questions · **Questions:** 8

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W10 #168 Q1 — Question 1 / 8 (1 mark) — Single choice

Consider the following optimization problem involving the variable $\mathbf{w} = [w_1\quad w_2\quad w_3]^T$:

$\min \limits_{\mathbf{w}}\quad 3w_1 + 2w_2 - 5 w_3^2\\\\ \text{sub. to} \quad w_1^2 + w_2^2 + w_3^2\geq 1$

What is the Lagrangian corresponding to this? Use the standard form of the optimization problem mentioned in the lecture.

![screenshot of Q1](courses/MLT_cs2007/week_10/worksheets/168_AQ10.3_Activity_Questions_3_-_Not_Graded/screenshots/q01.png)

- **A.** $L(\mathbf{w}, \alpha) = 3w_1 + 2w_2 -5w_3^2 + \alpha(w_1^2 + w_2^2 + w_3^2)$
- **B.** $L(\mathbf{w}, \alpha) = 3w_1 + 2w_2 -5w_3^2 + \alpha(w_1^2 + w_2^2 + w_3^2 - 1)$
- **C.** $L(\mathbf{w}, \alpha) = 3w_1 + 2w_2 -5w_3^2 + \alpha(1 - w_1^2 - w_2^2 - w_3^2)$
- **D.** $L(\mathbf{w}, \alpha) = 3w_1 + 2w_2 - 5w_3^2$

---

## MLT W10 #168 Q2 — Question 2 / 8 (1 mark) — Single choice

Consider the following optimization problem involving the variable $\mathbf{w} = [w_1\quad w_2]^T$:

$\min \limits_{\mathbf{w}}\quad w_1^2 - 3 w_2\\\\ \text{sub. to} \quad w_1 + 7w_2 \leq 5$

It is given that for a fixed $\mathbf{w}^{\prime} = [w_1^{\prime} \quad w_2^{\prime}]^T$, the following relationship holds:

$w_1^{\prime} + 7 w_2^{\prime} > 5$

What is the output of the following expression? Here, $L(\mathbf{w}^{\prime}, \alpha)$ is the Lagrangian function for this optimization problem evaluated at $\mathbf{w}^{\prime}$.

$\max \limits_{\alpha \geq 0}\quad L(\mathbf{w}^{\prime}, \alpha)$

![screenshot of Q2](courses/MLT_cs2007/week_10/worksheets/168_AQ10.3_Activity_Questions_3_-_Not_Graded/screenshots/q02.png)

- **A.** $(w_1^{\prime})^2 - 3 (w_2^{\prime})$
- **B.** $0$
- **C.** $- \infty$
- **D.** $\infty$

---

## MLT W10 #168 Q3 — Question 3 / 8 (1 mark) — Single choice

Consider the following optimization problem involving the variable $\mathbf{w} = [w_1\quad w_2]^T$:

$\min \limits_{\mathbf{w}}\quad 5w_1 + 8w_2\\\\ \text{sub. to} \quad (w_1 - 2)^2 + (w_2 - 5)^2 \leq 100$

If $\mathbf{w}^{\prime}$ is any point inside or on the circle of radius $10$ centered at $(2, 5)$, what is the value of the following expression? Here, $L(\mathbf{w}^{\prime}, \alpha)$ is the Lagrangian function for this optimization problem evaluated at $\mathbf{w}^{\prime}$.

$\max \limits_{\alpha \geq 0}\quad L(\mathbf{w}^{\prime}, \alpha)$

![screenshot of Q3](courses/MLT_cs2007/week_10/worksheets/168_AQ10.3_Activity_Questions_3_-_Not_Graded/screenshots/q03.png)

- **A.** $-\infty$
- **B.** $\infty$
- **C.** $5 w_1^{\prime} + 8 w_2^{\prime}$
- **D.** $0$

---

## MLT W10 #168 Q4 — Question 4 / 8 (1 mark) — Code / long answer

In the previous question, what is the value of $\alpha$ that will maximize the Lagrangian if the point $\mathbf{w}^{\prime}$ lies strictly in the interior of the circle?

![screenshot of Q4](courses/MLT_cs2007/week_10/worksheets/168_AQ10.3_Activity_Questions_3_-_Not_Graded/screenshots/q04.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #168 Q5 — Question 5 / 8 (1 mark) — Single choice

Consider the following optimization problem involving the variable $\mathbf{w} = [w_1\quad w_2\quad w_3]^T$:

$\min \limits_{\mathbf{w}}\quad 3w_1 + 2w_2 - 5 w_3^2\\\\ \text{sub. to} \quad w_1^2 + w_2^2 + w_3^2\geq 1$

This is equivalent to which of the following formulations?

![screenshot of Q5](courses/MLT_cs2007/week_10/worksheets/168_AQ10.3_Activity_Questions_3_-_Not_Graded/screenshots/q05.png)

- **A.** $\min \limits_{\mathbf{w}} \quad 3w_1 + 2w_2 - 5w_3^2 + \alpha(1 - w_1^2 - w_2^2 - w_3^2) $
- **B.** $\max \limits_{\alpha \geq 0} \quad 3w_1 + 2w_2 - 5w_3^2 + \alpha(1 - w_1^2 - w_2^2 - w_3^2)$
- **C.** $\min \limits_{\mathbf{w}} \left[ \max \limits_{\alpha \geq 0} \quad 3w_1 + 2w_2 - 5w_3^2 + \alpha(1 - w_1^2 - w_2^2 - w_3^2) \right]$
- **D.** $\min \limits_{\mathbf{w}} \left[ \min \limits_{\alpha \geq 0} \quad 3w_1 + 2w_2 - 5w_3^2 + \alpha(1 - w_1^2 - w_2^2 - w_3^2) \right]$

---

## MLT W10 #168 Q6 — Question 6 / 8 (1 mark) — Multiple choice (select all that apply)

Consider the following formulations:

Formulation-1

$\min \limits_{\mathbf{w}} \quad f(\mathbf{w})\\\\ \text{sub. to}\quad g(\mathbf{w}) \leq 0$

Formulation-2

$\min \limits_{\mathbf{w}} \left[ \max \limits_{\alpha \geq 0} \quad f(\mathbf{w}) + \alpha \cdot g(\mathbf{w}) \right]$

Formulation-3

$\max \limits_{\alpha \geq 0} \left[\min \limits_{\mathbf{w}} \quad f(\mathbf{w}) + \alpha \cdot g(\mathbf{w}) \right]$

![screenshot of Q6](courses/MLT_cs2007/week_10/worksheets/168_AQ10.3_Activity_Questions_3_-_Not_Graded/screenshots/q06.png)

- **A.** Formulations 1 and 2 are always equivalent
- **B.** Formulations 2 and 3 are always equivalent
- **C.** Formulations 2 and 3 are equivalent only if $f$ and $g$ are convex functions
- **D.** All three formulations are always equivalent

---

## MLT W10 #168 Q7 — Question 7 / 8 (1 mark) — Single choice

What is the Lagrangian for the following optimization problem with $n$ constraints?

$\min \limits_{\mathbf{w}} \quad f(\mathbf{w})\\\\ \text{sub. to}\quad g_i(\mathbf{w}) \leq 0, \quad 1 \leq i \leq n$

![screenshot of Q7](courses/MLT_cs2007/week_10/worksheets/168_AQ10.3_Activity_Questions_3_-_Not_Graded/screenshots/q07.png)

- **A.** $L(\mathbf{w}, \alpha) = f(\mathbf{w}) + \alpha \sum \limits_{i = 1}^{n} g_i(\mathbf{w})$
- **B.** $L(\mathbf{w}, \boldsymbol{\alpha}) = f(\mathbf{w}) + \sum \limits_{i = 1}^{n} \alpha_i \cdot g_i(\mathbf{w})$

---

## MLT W10 #168 Q8 — Question 8 / 8 (1 mark) — Single choice

Is the following statement true or false?

In the case of multiple constraints, while formulating the min-max problem in terms of the Lagrangian, the multiplier $\alpha_i$ corresponding to each constraint should be greater than or equal to zero.

![screenshot of Q8](courses/MLT_cs2007/week_10/worksheets/168_AQ10.3_Activity_Questions_3_-_Not_Graded/screenshots/q08.png)

- **A.** True
- **B.** False

---



# AQ10.4: Activity Questions 4 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Type:** Activity Questions · **Questions:** 9

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W10 #170 Q1 — Question 1 / 9 (1 mark) — Single choice

Consider:

S1: $f(\mathbf{w}) = \mathbf{w}^T \mathbf{w}$ is a convex function

S2: $g_i(\mathbf{w}) = 1 - (\mathbf{w}^T \mathbf{x}_i) y_i$ is a convex function

![screenshot of Q1](courses/MLT_cs2007/week_10/worksheets/170_AQ10.4_Activity_Questions_4_-_Not_Graded/screenshots/q01.png)

- **A.** S1 is true but S2 is false
- **B.** S1 is false but S2 is true
- **C.** Both S1 and S2 are true
- **D.** Both S1 and S2 are false

---

## MLT W10 #170 Q2 — Question 2 / 9 (1 mark) — Multiple choice (select all that apply)

Consider:

$\min \limits_{\mathbf{w}} \quad \cfrac{1}{2} \cdot \mathbf{||w||}^2\\\\ \text{sub. to}\quad (\mathbf{w}^T \mathbf{x}_i)y_i \geq 1, \quad 1 \leq i \leq n$

Select all formulations equivalent to this.

![screenshot of Q2](courses/MLT_cs2007/week_10/worksheets/170_AQ10.4_Activity_Questions_4_-_Not_Graded/screenshots/q02.png)

- **A.** $\min \limits_{\mathbf{w}} \left[ \max \limits_{\boldsymbol{\alpha} \geq 0}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2 + \sum \limits_{i = 1}^{n} \alpha_i \cdot \left[1 - (\mathbf{w}^T \mathbf{x}_i)y_i \right] \right]$
- **B.** $\max \limits_{\mathbf{w}} \left[ \min \limits_{\boldsymbol{\alpha} \geq 0}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2 + \sum \limits_{i = 1}^{n} \alpha_i \cdot \left[1 - (\mathbf{w}^T \mathbf{x}_i)y_i \right] \right]$
- **C.** $\max \limits_{\boldsymbol{\alpha} \geq 0} \left[ \min \limits_{\mathbf{w}}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2 + \sum \limits_{i = 1}^{n} \alpha_i \cdot \left[1 - (\mathbf{w}^T \mathbf{x}_i)y_i \right] \right]$
- **D.** $\min \limits_{\boldsymbol{\alpha} \geq 0} \left[ \max \limits_{\mathbf{w}}\quad \cfrac{1}{2} \cdot ||\mathbf{w}||^2 + \sum \limits_{i = 1}^{n} \alpha_i \cdot \left[1 - (\mathbf{w}^T \mathbf{x}_i)y_i \right] \right]$

---

## MLT W10 #170 Q3 — Question 3 / 9 (1 mark) — Single choice

Is the following statement true or false?

For a given $\boldsymbol{\alpha}$, the $\mathbf{w}_{\boldsymbol{\alpha}}^{*}$ is a linear combination of the data-points.

![screenshot of Q3](courses/MLT_cs2007/week_10/worksheets/170_AQ10.4_Activity_Questions_4_-_Not_Graded/screenshots/q03.png)

- **A.** True
- **B.** False

---

## MLT W10 #170 Q4 — Question 4 / 9 (1 mark) — Single choice

Show that the following expressions for $\mathbf{w}^{*}_{\boldsymbol{\alpha}} $ are equivalent:

Expression-1

$\sum \limits_{i = 1}^{n} \alpha_i \mathbf{x_i} y_i$

Expression-2

$\begin{bmatrix} \Large\vert & & \Large\vert\\ \mathbf{x}_1 & \cdots & \mathbf{x}_n\\ \Large\vert & & \Large\vert\\ \end{bmatrix} \begin{bmatrix} y_1 & & \large{0}\\ & \ddots &\\ \large{0} & & y_n \end{bmatrix} \begin{bmatrix} \alpha_1\\ \large\vdots\\ \alpha_n \end{bmatrix}$

Were you able to prove this?

![screenshot of Q4](courses/MLT_cs2007/week_10/worksheets/170_AQ10.4_Activity_Questions_4_-_Not_Graded/screenshots/q04.png)

- **A.** Yes
- **B.** No

---

## MLT W10 #170 Q5 — Question 5 / 9 (1 mark) — Single choice

Show that the objective function of the dual has the form:

$\boldsymbol{\alpha}^T \mathbf{1} - \cfrac{1}{2} \cdot \boldsymbol{\alpha}^T(\mathbf{Y}^T \mathbf{X}^T \mathbf{X} \mathbf{Y}) \boldsymbol{\alpha}$

Were you able to derive this?

![screenshot of Q5](courses/MLT_cs2007/week_10/worksheets/170_AQ10.4_Activity_Questions_4_-_Not_Graded/screenshots/q05.png)

- **A.** Yes
- **B.** No

---

## MLT W10 #170 Q6 — Question 6 / 9 (1 mark) — Multiple choice (select all that apply)

Which of the following statements about the matrix $\mathbf{Y}^T \mathbf{X}^T \mathbf{X} \mathbf{Y}$ are true?

![screenshot of Q6](courses/MLT_cs2007/week_10/worksheets/170_AQ10.4_Activity_Questions_4_-_Not_Graded/screenshots/q06.png)

- **A.** It has dimensions is $n \times n$
- **B.** It has dimensions $d \times d$
- **C.** It is a symmetric matrix, but we cannot comment on its positive semi-definiteness
- **D.** It is a symmetric, positive semi-definite matrix

---

## MLT W10 #170 Q7 — Question 7 / 9 (1 mark) — Multiple choice (select all that apply)

What is the dimensionality of the space over which you are searching in the case of the primal and dual problems?

![screenshot of Q7](courses/MLT_cs2007/week_10/worksheets/170_AQ10.4_Activity_Questions_4_-_Not_Graded/screenshots/q07.png)

- **A.** The search space has dimension $d$ for the primal problem.
- **B.** The search space has dimension $n$ for the primal problem.
- **C.** The search space has dimension $d$ for the dual problem.
- **D.** The search space has dimension $n$ for the dual problem.

---

## MLT W10 #170 Q8 — Question 8 / 9 (1 mark) — Single choice

In which of the following scenarios is solving the dual problem using gradient based techniques computationally more advantageous?

![screenshot of Q8](courses/MLT_cs2007/week_10/worksheets/170_AQ10.4_Activity_Questions_4_-_Not_Graded/screenshots/q08.png)

- **A.** $n \gg d$
- **B.** $n \ll d$

---

## MLT W10 #170 Q9 — Question 9 / 9 (1 mark) — Multiple choice (select all that apply)

Consider the expression for optimal $\mathbf{w}^{*}$:

$\mathbf{w}^{*} = \sum \limits_{i = 1}^{n} \alpha_i^{*} \mathbf{x}_i y_i$

Which of the statements given below are true?

![screenshot of Q9](courses/MLT_cs2007/week_10/worksheets/170_AQ10.4_Activity_Questions_4_-_Not_Graded/screenshots/q09.png)

- **A.** $\alpha_i^{*}$ encodes the importance of the $i^{th}$ data-point in forming the weight vector
- **B.** $\alpha_i^{*}$ is strictly positive for all $i$
- **C.** $\alpha_i^{*}$ is non-negative for all $i$

---



# AQ10.5: Activity Questions 5 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Type:** Activity Questions · **Questions:** 10

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W10 #172 Q1 — Question 1 / 10 (1 mark) — Multiple choice (select all that apply)

Consider the primal problem:

$\min \limits_{\mathbf{w}}\ \left[ \max \limits_{\alpha \geq 0}\ f(\mathbf{w}) + \alpha g(\mathbf{w}) \right]$

If $\mathbf{w}^*$ is the primal solution, which of the following statements are true?

![screenshot of Q1](courses/MLT_cs2007/week_10/worksheets/172_AQ10.5_Activity_Questions_5_-_Not_Graded/screenshots/q01.png)

- **A.** The optimal value of the objective function is $f(\mathbf{w}^*)$
- **B.** Insufficient information to determine the optimal value of the objective function; we also need to know the value of $\alpha$
- **C.** $g(\mathbf{w}^{*}) = 0$
- **D.** $g(\mathbf{w}^{*}) > 0$
- **E.** $g(\mathbf{w}^{*}) \leq 0$

---

## MLT W10 #172 Q2 — Question 2 / 10 (1 mark) — Multiple choice (select all that apply)

Consider the dual problem:

$\max \limits_{\alpha \geq 0} \ \left[ \min \limits_{\mathbf{w}} \ f(\mathbf{w}) + \alpha g(\mathbf{w}) \right]$

If $\alpha^*$ is the dual solution, which of the following statements are true?

![screenshot of Q2](courses/MLT_cs2007/week_10/worksheets/172_AQ10.5_Activity_Questions_5_-_Not_Graded/screenshots/q02.png)

- **A.** The optimal value of the objective function is $f(\mathbf{w}) + \alpha g(\mathbf{w})$, where $\mathbf{w}$ is an arbitrary vector in $\mathbb{R}^{d}$
- **B.** The optimal value of the objective function is $\min \limits_{\mathbf{w}} \ f(\mathbf{w}) + \alpha g(\mathbf{w})$, where $\alpha$ is some arbitrary real number greater than zero
- **C.** The optimal value of the objective function is $\min \limits_{\mathbf{w}} \ f(\mathbf{w}) + \alpha^{*} g(\mathbf{w})$
- **D.** $\alpha^{*} \geq 0$

---

## MLT W10 #172 Q3 — Question 3 / 10 (1 mark) — Single choice

If $\mathbf{w}^{*}$ and $\alpha^{*}$ are optimal for the primal and dual problems, then which of the following represents the complementary slackness condition?

![screenshot of Q3](courses/MLT_cs2007/week_10/worksheets/172_AQ10.5_Activity_Questions_5_-_Not_Graded/screenshots/q03.png)

- **A.** $g(\mathbf{w}^{*}) \leq 0$
- **B.** $\alpha^{*} \geq 0$
- **C.** $\alpha^{*} g(\mathbf{w}^{*}) = 0$

---

## MLT W10 #172 Q4 — Question 4 / 10 (1 mark) — Multiple choice (select all that apply)

Using the complementary slackness condition satisfied by the primal and dual solutions $\mathbf{w}^*$ and $\alpha^{*}$, select all true statements concerning the following optimization problem.

$\min \limits_{\mathbf{w}}\ L(\mathbf{w}, \alpha^{*})$

Here, $L(\mathbf{w}, \alpha^{*})$ is the Lagrangian evaluated at some $\mathbf{w} \in \mathbb{R}^{d}$ and $\alpha^{*}$.

![screenshot of Q4](courses/MLT_cs2007/week_10/worksheets/172_AQ10.5_Activity_Questions_5_-_Not_Graded/screenshots/q04.png)

- **A.** $f(\mathbf{w}^{*}) = \min \limits_{\mathbf{w}}\ L(\mathbf{w}, \alpha^{*})$
- **B.** $L(\mathbf{w}^{*}, \alpha^{*}) = f(\mathbf{w}^{*})$
- **C.** $\mathbf{w}^{*}$ solves the given optimization problem
- **D.** $\nabla_{\mathbf{w}} L(\mathbf{w}, \alpha^{*})\ |_{\mathbf{w}^*} = 0$

---

## MLT W10 #172 Q5 — Question 5 / 10 (1 mark) — Single choice

In the context of SVMs, if $\alpha_i^{*} > 0$ for the $i^{th}$ data-point, which of the following statements is true?

![screenshot of Q5](courses/MLT_cs2007/week_10/worksheets/172_AQ10.5_Activity_Questions_5_-_Not_Graded/screenshots/q05.png)

- **A.** $\mathbf{w^{*}}^T \mathbf{x}_i = 1$
- **B.** $\mathbf{w^{*}}^T \mathbf{x}_i = -1$
- **C.** $(\mathbf{w^{*}}^T \mathbf{x}_i)y_i = 1$

---

## MLT W10 #172 Q6 — Question 6 / 10 (1 mark) — Code / long answer

Consider the following set:

$M = \{i\ |\ (\mathbf{w^{*}}^T \mathbf{x}_i)y_i > 1 \}$

In words, $M$ has the set of indices of the data-points for which $(\mathbf{w^{*}}^T \mathbf{x}_i) y_i > 1$. What is the value of the following expression?

$\sum \limits_{i \in M} \alpha_i^{*}$

![screenshot of Q6](courses/MLT_cs2007/week_10/worksheets/172_AQ10.5_Activity_Questions_5_-_Not_Graded/screenshots/q06.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #172 Q7 — Question 7 / 10 (1 mark) — Code / long answer

How many points lie in the region between the two supporting planes $\mathbf{w^{*}}^{T} \mathbf{x} = -1$ and $\mathbf{w^{*}}^T \mathbf{x} = 1$? Note that we are not talking about the points that lie on the supporting planes.

![screenshot of Q7](courses/MLT_cs2007/week_10/worksheets/172_AQ10.5_Activity_Questions_5_-_Not_Graded/screenshots/q07.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #172 Q8 — Question 8 / 10 (1 mark) — Single choice

An SVM has been trained for a binary classification problem with linearly separable data. The optimal solution of the dual is given by $\boldsymbol{\alpha}^{*}$. What is the predicted label for a test-point $\mathbf{x}_{\text{test}}$?

![screenshot of Q8](courses/MLT_cs2007/week_10/worksheets/172_AQ10.5_Activity_Questions_5_-_Not_Graded/screenshots/q08.png)

- **A.** $\sum \limits_{i = 1}^{n} \alpha_i^{*} (\mathbf{x}_i^T \mathbf{x}_{\text{test}}) y_i$
- **B.** $\text{sign}\left( \sum \limits_{i = 1}^{n} \alpha_i^{*} \cdot (\mathbf{x}_i^T \mathbf{x}_{\text{test}}) \cdot y_i \right)$

---

## MLT W10 #172 Q9 — Question 9 / 10 (1 mark) — Single choice

A kernel-SVM has been trained for a binary classification problem with kernel $k: \mathbb{R}^{d \times d} \rightarrow \mathbb{R}$. The optimal solution of the dual is given by $\boldsymbol{\alpha}^{*}$. What is the predicted label for a test-point $\mathbf{x}_{\text{test}}$?

![screenshot of Q9](courses/MLT_cs2007/week_10/worksheets/172_AQ10.5_Activity_Questions_5_-_Not_Graded/screenshots/q09.png)

- **A.** $\sum \limits_{i = 1}^{n} \alpha_i^{*} (\mathbf{x}_i^T \mathbf{x}_{\text{test}}) y_i$
- **B.** $\sum \limits_{i = 1}^{n} \alpha_i^{*} \cdot k(\mathbf{x}_i, \mathbf{x}_{\text{test}}) \cdot y_i$
- **C.** $\text{sign}\left( \sum \limits_{i = 1}^{n} \alpha_i^{*} \cdot k(\mathbf{x}_i, \mathbf{x}_{\text{test}}) \cdot y_i \right)$

---

## MLT W10 #172 Q10 — Question 10 / 10 (1 mark) — Single choice

Is the following statement true or false?

Kernel-SVM is the right solution to overcome the problem of outlliers in a dataset that is otherwise linearly separable.

![screenshot of Q10](courses/MLT_cs2007/week_10/worksheets/172_AQ10.5_Activity_Questions_5_-_Not_Graded/screenshots/q10.png)

- **A.** True
- **B.** False

---



# AQ10.6: Activity Questions 6 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Type:** Activity Questions · **Questions:** 4

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W10 #174 Q1 — Question 1 / 4 (1 mark) — Code / long answer

For a dataset with $100$ data-points, how many constraints does the soft-margin SVM have?

![screenshot of Q1](courses/MLT_cs2007/week_10/worksheets/174_AQ10.6_Activity_Questions_6_-_Not_Graded/screenshots/q01.png)


Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #174 Q2 — Question 2 / 4 (1 mark) — Single choice

Which of the following are hyperparameters in the soft-margin SVM problem?

![screenshot of Q2](courses/MLT_cs2007/week_10/worksheets/174_AQ10.6_Activity_Questions_6_-_Not_Graded/screenshots/q02.png)

- **A.** $\mathbf{w}$
- **B.** $\xi_i$
- **C.** $C$

---

## MLT W10 #174 Q3 — Question 3 / 4 (1 mark) — Single choice

When $C = 0$, what is the optimal value of the objective function of the soft-margin problem?

![screenshot of Q3](courses/MLT_cs2007/week_10/worksheets/174_AQ10.6_Activity_Questions_6_-_Not_Graded/screenshots/q03.png)

- **A.** $\infty$
- **B.** $-\infty$
- **C.** $0$

---

## MLT W10 #174 Q4 — Question 4 / 4 (1 mark) — Single choice

If we use a soft-margin SVM for data that is linearly separable, for what value of $C$ does the soft-margin formulation turn into a hard-margin one?

![screenshot of Q4](courses/MLT_cs2007/week_10/worksheets/174_AQ10.6_Activity_Questions_6_-_Not_Graded/screenshots/q04.png)

- **A.** $\infty$
- **B.** $-\infty$
- **C.** $0$

---



# Practice Assignment 10 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 10 · **Type:** Practice · **Questions:** 12

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W10 #175 Q1 — Question 1 / 12 (1 mark) — Code / long answer

Consider a hard-margin SVM trained on a dataset in $\mathbb{R}^{2}$ for a binary classification task. Red and green points belong to the training dataset. Red points belong to class $-1$ and green points belong to class $+1$. The black-point is a test data-point. The dotted lines are the supporting hyperplanes for the SVM.

Note: We don't have access to the test data-point during training; it is given to us after the model has been learned on the training dataset.

![image](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/images/5727102257070080.png)

![screenshot of Q1](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/screenshots/q01.png)


Question 1 / 12
Flag for review
1 mark

What is the maximum number of support vectors that the model could have?

Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #175 Q2 — Question 2 / 12 (1 mark) — Multiple choice (select all that apply)

Consider a hard-margin SVM trained on a dataset in $\mathbb{R}^{2}$ for a binary classification task. Red and green points belong to the training dataset. Red points belong to class $-1$ and green points belong to class $+1$. The black-point is a test data-point. The dotted lines are the supporting hyperplanes for the SVM.

Note: We don't have access to the test data-point during training; it is given to us after the model has been learned on the training dataset.

![image](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/images/5727102257070080.png)

![screenshot of Q2](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/screenshots/q02.png)

- **A.** $\mathbf{w} = \begin{bmatrix} 5 / 21\\ 2 / 7 \end{bmatrix}$
- **B.** $\mathbf{w} = \begin{bmatrix} 5 / 3\\ 2 \end{bmatrix}$
- **C.** $\mathbf{w} = \begin{bmatrix} 7 / 2\\ 21 / 5 \end{bmatrix}$
- **D.** $\mathbf{w} = \begin{bmatrix} 1 / 2\\ 3 / 5 \end{bmatrix}$

---

## MLT W10 #175 Q3 — Question 3 / 12 (1 mark) — Multiple choice (select all that apply)

Consider a hard-margin SVM trained on a dataset in $\mathbb{R}^{2}$ for a binary classification task. Red and green points belong to the training dataset. Red points belong to class $-1$ and green points belong to class $+1$. The black-point is a test data-point. The dotted lines are the supporting hyperplanes for the SVM.

Note: We don't have access to the test data-point during training; it is given to us after the model has been learned on the training dataset.

![image](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/images/5727102257070080.png)

![screenshot of Q3](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/screenshots/q03.png)

- **A.** $\cfrac{5}{21} x_1 + \cfrac{2}{7} x_2 = 0$
- **B.** $\cfrac{5}{3} x_1 + 2 x_2 = 0$
- **C.** $7 x_1 + 5 x_2 = 0$
- **D.** $\cfrac{1}{2} x_1 + 5 x_2 = 0$

---

## MLT W10 #175 Q4 — Question 4 / 12 (1 mark) — Code / long answer

Consider a hard-margin SVM trained on a dataset in $\mathbb{R}^{2}$ for a binary classification task. Red and green points belong to the training dataset. Red points belong to class $-1$ and green points belong to class $+1$. The black-point is a test data-point. The dotted lines are the supporting hyperplanes for the SVM.

Note: We don't have access to the test data-point during training; it is given to us after the model has been learned on the training dataset.

![image](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/images/5727102257070080.png)

![screenshot of Q4](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/screenshots/q04.png)


Question 4 / 12
Flag for review
1 mark

What is the width of the separation between the two supporting hyperplanes? Enter your answer correct to three decimal places.

Note: the exact value of the width is different from the solution to the optimization problem that is discussed in the lecture.

Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #175 Q5 — Question 5 / 12 (1 mark) — Code / long answer

Consider a hard-margin SVM trained on a dataset in $\mathbb{R}^{2}$ for a binary classification task. Red and green points belong to the training dataset. Red points belong to class $-1$ and green points belong to class $+1$. The black-point is a test data-point. The dotted lines are the supporting hyperplanes for the SVM.

Note: We don't have access to the test data-point during training; it is given to us after the model has been learned on the training dataset.

![image](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/images/5727102257070080.png)

![screenshot of Q5](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/screenshots/q05.png)


Question 5 / 12
Flag for review
1 mark

What is the predicted label of the black test-point?

Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #175 Q6 — Question 6 / 12 (1 mark) — Single choice

Consider a hard-margin SVM trained on a dataset in $\mathbb{R}^{2}$ for a binary classification task. Red and green points belong to the training dataset. Red points belong to class $-1$ and green points belong to class $+1$. The black-point is a test data-point. The dotted lines are the supporting hyperplanes for the SVM.

Note: We don't have access to the test data-point during training; it is given to us after the model has been learned on the training dataset.

![image](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/images/5727102257070080.png)

![screenshot of Q6](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/screenshots/q06.png)

- **A.** True
- **B.** False

---

## MLT W10 #175 Q7 — Question 7 / 12 (1 mark) — Single choice

SVM is a ----

![screenshot of Q7](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/screenshots/q07.png)

- **A.** generative model
- **B.** discriminative model

---

## MLT W10 #175 Q8 — Question 8 / 12 (1 mark) — Code / long answer

Consider a soft-margin SVM that has been trained on a dataset in $\mathbb{R}^{2}$. A subset of the data-points and the decision boundary (solid line) is shown below:

![image](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/images/4739702001238016.png)

For each point, consider $\xi_i$ to be the minimum bribe that has to be paid to take it to the correct supporting hyperplane.

![screenshot of Q8](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/screenshots/q08.png)


Question 8 / 12
Flag for review
1 mark

What is the value of $\xi_1$?

Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #175 Q9 — Question 9 / 12 (1 mark) — Code / long answer

Consider a soft-margin SVM that has been trained on a dataset in $\mathbb{R}^{2}$. A subset of the data-points and the decision boundary (solid line) is shown below:

![image](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/images/4739702001238016.png)

For each point, consider $\xi_i$ to be the minimum bribe that has to be paid to take it to the correct supporting hyperplane.

![screenshot of Q9](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/screenshots/q09.png)


Question 9 / 12
Flag for review
1 mark

What is the value of $\xi_2$?

Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #175 Q10 — Question 10 / 12 (1 mark) — Code / long answer

Consider a soft-margin SVM that has been trained on a dataset in $\mathbb{R}^{2}$. A subset of the data-points and the decision boundary (solid line) is shown below:

![image](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/images/4739702001238016.png)

For each point, consider $\xi_i$ to be the minimum bribe that has to be paid to take it to the correct supporting hyperplane.

![screenshot of Q10](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/screenshots/q10.png)


Question 10 / 12
Flag for review
1 mark

What is the value of $\xi_4$?

Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #175 Q11 — Question 11 / 12 (1 mark) — Code / long answer

Consider a soft-margin SVM that has been trained on a dataset in $\mathbb{R}^{2}$. A subset of the data-points and the decision boundary (solid line) is shown below:

![image](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/images/4739702001238016.png)

For each point, consider $\xi_i$ to be the minimum bribe that has to be paid to take it to the correct supporting hyperplane.

![screenshot of Q11](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/screenshots/q11.png)


Question 11 / 12
Flag for review
1 mark

What is the value of $\xi_6$?

Your answer

Only numeric input is accepted for this question.

---

## MLT W10 #175 Q12 — Question 12 / 12 (1 mark) — Multiple choice (select all that apply)

Consider a soft-margin SVM that has been trained on a dataset in $\mathbb{R}^{2}$. A subset of the data-points and the decision boundary (solid line) is shown below:

![image](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/images/4739702001238016.png)

For each point, consider $\xi_i$ to be the minimum bribe that has to be paid to take it to the correct supporting hyperplane.

![screenshot of Q12](courses/MLT_cs2007/week_10/worksheets/175_Practice_Assignment_10_-_Not_Graded/screenshots/q12.png)

- **A.** $\xi_3 < 0$
- **B.** $0 < \xi_3 < 1$
- **C.** $0 < \xi_5 < 1$
- **D.** $1 < \xi_5 < 2$
- **E.** $\xi_7 > 2$
- **F.** $\xi_7 < 0$

---

