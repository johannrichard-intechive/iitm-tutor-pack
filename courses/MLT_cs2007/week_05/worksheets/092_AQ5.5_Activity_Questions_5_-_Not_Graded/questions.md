---
title: "AQ5.5: Activity Questions 5 - Not Graded"
course: "Sep 2026 - MLT"
course_code: "ns_26t3_cs2007"
week: "Week 5"
type: "Activity_Questions"
mode: "Practice"
deadline: "Dec 31, 2027 11:59 PM IST"
questions: 7
question_types: {"Single choice": 7}
answer_key: false
qid: "MLT W5 #092"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2007/outline?id=113"
---

# AQ5.5: Activity Questions 5 - Not Graded

**Course:** Sep 2026 - MLT · **Week:** Week 5 · **Type:** Activity Questions · **Questions:** 7

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## MLT W5 #092 Q1 — Question 1 / 7 (1 mark) — Single choice

What is the time complexity of finding linear regression solutions using the first derivative test? The first derivative test involves steps of finding the derivative of the objective function and then finding the points of minima (or maxima) by equating the derivative to zero. Here, $n$ and $d$ are the number of examples and number of features, respectively.

![screenshot of Q1](screenshots/q01.png)

- **A.** $O(n^2)$
- **B.** $O(n^3)$
- **C.** $O(d^2)$
- **D.** $O(d^3)$

---

## MLT W5 #092 Q2 — Question 2 / 7 (1 mark) — Single choice

Are all the given steps correct about the first iteration of the gradient descent algorithm?

Start at a random point on the objective function.

Find the gradient of the function at that point.

Move in the direction of the gradient.

![screenshot of Q2](screenshots/q02.png)

- **A.** Yes
- **B.** No

---

## MLT W5 #092 Q3 — Question 3 / 7 (1 mark) — Single choice

What is the update in the parameters at $(t+1)^{th}$ iteration using gradient descent?

![screenshot of Q3](screenshots/q03.png)

- **A.** $w^{t+1} = \eta^tw^{t} -\nabla f(w^t)$
- **B.** $w^{t+1} = w^{t}(\nabla f(w^t))$
- **C.** $w^{t+1} = w^{t} - \eta^t(\nabla f(w^t))$
- **D.** $w^{t+1} = w^{t} - w^t(\nabla f(w^t))^T$

---

## MLT W5 #092 Q4 — Question 4 / 7 (1 mark) — Single choice

The update of parameters at the $t^{th}$ iteration using gradient descent is given by

$w^{t+1} = w^{t} - \eta^t(\nabla f(w^t))$

where notations have their usual meanings. What is the role of scalar $\eta^t$ in the update rule?

![screenshot of Q4](screenshots/q04.png)

- **A.** It decides on which direction to move in the objective function.
- **B.** It decides how much to move in the direction of the negative gradient.
- **C.** It is used just to absorb the constants in the gradient.

---

## MLT W5 #092 Q5 — Question 5 / 7 (1 mark) — Single choice

Is the following statement true or false?

Gradient descent takes more number of iterations to converge to local minima than stochastic gradient descent.

![screenshot of Q5](screenshots/q05.png)

- **A.** True
- **B.** False

---

## MLT W5 #092 Q6 — Question 6 / 7 (1 mark) — Single choice

Consider the following graph of the loss function $L(w)$ versus the parameter $w$:

![image](images/5646657888714752.png)

Which point on the loss function is most likely to be the optimal solution for the gradient descent algorithm if we initialize the algorithm at the green point? Assume that an appropriate learning rate $\eta$ is used.

![screenshot of Q6](screenshots/q06.png)

- **A.** $Q$
- **B.** $R$
- **C.** $S$
- **D.** $T$
- **E.** $U$

---

## MLT W5 #092 Q7 — Question 7 / 7 (1 mark) — Single choice

Which point on the loss function is most likely to be the optimal solution of the gradient descent algorithm if we initialize the algorithm at the red point in question 6? Assume that an appropriate learning rate $\eta$ is used.

![screenshot of Q7](screenshots/q07.png)

- **A.** $Q$
- **B.** $R$
- **C.** $S$
- **D.** $T$
- **E.** $U$

---
