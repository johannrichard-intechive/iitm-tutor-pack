---
title: "Practice assignment 1 - Not Graded"
course: "Sep 2026 - ML Foundations"
course_code: "ns_26t3_cs2004"
week: "Week 1"
type: "Practice"
mode: "Practice"
deadline: "Jan 31, 2027 11:59 PM IST"
questions: 13
question_types: {"Single choice": 8, "Multiple choice (select all that apply)": 3, "Code / long answer": 2}
answer_key: false
qid: "ML W1 #035"
source: "https://seek.onlinedegree.iitm.ac.in/courses/ns_26t3_cs2004/outline?id=56"
---

# Practice assignment 1 - Not Graded

**Course:** Sep 2026 - ML Foundations · **Week:** Week 1 · **Type:** Practice · **Questions:** 13

**Answer key:** not available yet — the set is not submitted. Re-run the scraper after submitting or after the deadline to add it.

## ML W1 #035 Q1 — Question 1 / 13 (1 mark) — Single choice

Which of the following is true about a model?

A model is a mathematical representation of reality.
A model is an exact representation of a system.
A model uses no assumptions.

![screenshot of Q1](screenshots/q01.png)

- **A.** 1 and 2
- **B.** 2 and 3
- **C.** only 1
- **D.** only 2

---

## ML W1 #035 Q2 — Question 2 / 13 (1 mark) — Single choice

Identify which of the following problem requires regression algorithm.

![screenshot of Q2](screenshots/q02.png)

- **A.** Predicting the country that a person belongs to based on his physical features.
- **B.** Predicting the animal present in a given image based on sample images of various animals.
- **C.** Predicting the topic of a given Wikipedia article based on article’s keywords.
- **D.** Predicting the stock price of a company on a given day based on revenue growth and profit after tax.

---

## ML W1 #035 Q3 — Question 3 / 13 (1 mark) — Single choice

For spam detection, if we use traditional programming rather than a machine learning approach, which problems may be faced?

![screenshot of Q3](screenshots/q03.png)

- **A.** The need to check for a long list of possible patterns that may be present.
- **B.** Difficulty in maintaining the program containing the complex hard-coded rules.
- **C.** The need to keep writing new rules as the spammers become innovative.
- **D.** All of these.

---

## ML W1 #035 Q4 — Question 4 / 13 (1 mark) — Single choice

In a regression model, the parameters $w_j$'s and $b$ of the function $f(X)=\sum_{j=1}^{d}w_jx_j+b$ where $X=[x_1,x_2,....,x_d]$

![screenshot of Q4](screenshots/q04.png)

- **A.** are strictly integers.
- **B.** always lie in the range [0,1].
- **C.** are any real value.
- **D.** are any imaginary value.

---

## ML W1 #035 Q5 — Question 5 / 13 (1 mark) — Multiple choice (select all that apply)

Identify classification problem in the following statements

![screenshot of Q5](screenshots/q05.png)

- **A.** Find the gender of a person by analyzing writing style.
- **B.** Predict the price of a car based on engine power, mileage etc.
- **C.** Predict whether there will be abnormally heavy rainfall tomorrow or not based on previous data.
- **D.** Predict the number of street accidents that will happen this month based on traffic volume count.

---

## ML W1 #035 Q6 — Question 6 / 13 (1 mark) — Single choice

Identify task that needs the use of regression in the following

![screenshot of Q6](screenshots/q06.png)

- **A.** Predict the height of a person based on his weight.
- **B.** Predict the country a person belongs to based on his linguistic features.
- **C.** Predict whether the price of gold will increase tomorrow or not based on data of last 25 day.
- **D.** Predict whether a movie is comedy or tragedy based on its reviews.

---

## ML W1 #035 Q7 — Question 7 / 13 (1 mark) — Multiple choice (select all that apply)

Which of the following are examples of unsupervised learning problems?

![screenshot of Q7](screenshots/q07.png)

- **A.** Grouping tweets based on topic similarity
- **B.** Making clusters of cells having similar appearance under microscope.
- **C.** Checking whether an email is spam or not.
- **D.** Identify the gender of online customers based on buying behaviour.

---

## ML W1 #035 Q8 — Question 8 / 13 (1 mark) — Multiple choice (select all that apply)

Which of the following is/are incorrect?

![screenshot of Q8](screenshots/q08.png)

- **A.** $\boldsymbol{1}(2~is~even) = 1$
- **B.** $\boldsymbol{1}(10\%3=0) = 0$
- **C.** $\boldsymbol{1}(0.5 \notin \mathbb{R}) = 0$
- **D.** $\boldsymbol{1}(2 \in \{2,3,4\}) = 0$

---

## ML W1 #035 Q9 — Question 9 / 13 (1 mark) — Single choice

Which of the following functions corresponds to a classification model?

![screenshot of Q9](screenshots/q09.png)

- **A.** $f:\mathbb{R}^d\rightarrow \mathbb{R}$
- **B.** $f:\mathbb{R}^d\rightarrow \{+1, -1\}$
- **C.** $f:\mathbb{R}^d\rightarrow \mathbb{R}^{d'} where d'\textless d$

---

## ML W1 #035 Q10 — Question 10 / 13 (1 mark) — Single choice

Which of the following can form a good encoder decoder pair for d dimensional data ?

![screenshot of Q10](screenshots/q10.png)

- **A.** $f:\mathbb{R}^{d}\rightarrow \mathbb{R}^{d'}$ where $d' < d$
$g:\mathbb{R}^{d'}\rightarrow \mathbb{R}^{d}$ where $d' > d$
- **B.** $f:\mathbb{R}^{d}\rightarrow \mathbb{R}^{d'}$ where $d' > d$
$g:\mathbb{R}^{d'}\rightarrow \mathbb{R}^{d}$ where $d' < d$
- **C.** $f:\mathbb{R}^{d}\rightarrow \mathbb{R}^{d'}$ where $d' < d$
$g:\mathbb{R}^{d'}\rightarrow \mathbb{R}^{d}$ where $d' < d$
- **D.** $f:\mathbb{R}^{d}\rightarrow \mathbb{R}^{d'}$ where $d' > d$
$f:\mathbb{R}^{d'}\rightarrow \mathbb{R}^{d}$ where $d' > d$

---

## ML W1 #035 Q11 — Question 11 / 13 (2 marks) — Single choice

Consider the following two scenarios:

Given the details of a person’s sample, the lab technician wants to find whether the person is suffering from cancer or not.
You are the manufacturer of a mobile company. You wish to know how many of the mobiles are expected to be sold in the next six months.

![screenshot of Q11](screenshots/q11.png)

- **A.** Both (1) and (2) are suited for regression.
- **B.** Both (1) and (2) are suited for classification.
- **C.** Problem (1) is better suited for classification while (2) is better suited for regression.
- **D.** Problem (2) is better suited for classification while (1) is better suited for regression.

---

## ML W1 #035 Q12 — Question 12 / 13 (1 mark) — Code / long answer

Consider the following data set where each data point consists of three features $x_1$, $x_2$ and $x_3$:

![image](images/4693172296876032.png)

Consider two encoder functions $f$ and $\tilde{f}$ with decoders $g$ and $\tilde{g}$ respectively aiming to reduce the dimensionality of the data set from 3 to 1:

Pair 1:$f(x_1,x_2,x_3) = x_1 - x_2 + x_3$ and $g(u) = [u,u, u]$

Pair 2:$\tilde{f}(x_1,x_2,x_3) = \dfrac{x_1+x_2+x_3}{3}$ and $\tilde{g}(u) = [u, u, u]$

The reconstruction loss of the encoder decoder pair is the mean of the squared distance between the actual input and reconstructed input.

![screenshot of Q12](screenshots/q12.png)


Question 12 / 13
Flag for review
1 mark
Loss for pair 1:
Your answer

Only numeric input is accepted for this question.

---

## ML W1 #035 Q13 — Question 13 / 13 (1 mark) — Code / long answer

Consider the following data set where each data point consists of three features $x_1$, $x_2$ and $x_3$:

![image](images/4693172296876032.png)

Consider two encoder functions $f$ and $\tilde{f}$ with decoders $g$ and $\tilde{g}$ respectively aiming to reduce the dimensionality of the data set from 3 to 1:

Pair 1:$f(x_1,x_2,x_3) = x_1 - x_2 + x_3$ and $g(u) = [u,u, u]$

Pair 2:$\tilde{f}(x_1,x_2,x_3) = \dfrac{x_1+x_2+x_3}{3}$ and $\tilde{g}(u) = [u, u, u]$

The reconstruction loss of the encoder decoder pair is the mean of the squared distance between the actual input and reconstructed input.

![screenshot of Q13](screenshots/q13.png)


Question 13 / 13
Flag for review
1 mark
Loss for pair 2:
Your answer

Only numeric input is accepted for this question.

---
