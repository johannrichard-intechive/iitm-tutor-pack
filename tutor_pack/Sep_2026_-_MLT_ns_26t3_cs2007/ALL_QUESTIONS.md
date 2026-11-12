# Sep 2026 - MLT (ns_26t3_cs2007) — all saved questions



# AQ1.1: Activity Questions 1 - Not Graded

**Course:** Sep 2026 - MLT · **Section:** Week 1 · **Type:** Activity Questions · **Questions:** 6

## Question 1 / 6  (1 mark) — Multiple choice (select all that apply)

What are some of the most important types of data that machine learning models deal with?

- **A.** Text
- **B.** Speech
- **C.** Vision

**Correct answer:** A, B, C

---

## Question 2 / 6  (1 mark) — Single choice

Map the dataset on the left to the domain on the right:

| Dataset description | Domain || (1) Record of all IPL matches played so far | (a) Finance | | (2) Credit profile of customers | (b) E-Commerce | | (3) 3D structure of proteins | (c) Bioinformatics | | (4) Click-stream data of Amazon consumers | (d) Sports analytics |

We could define a machine learning problem associated with each dataset on the left.

- **A.** (1) - (d), (2) - (b), (3) - (c), (4) - (a)
- **B.** (1) - (d), (2) - (a), (3) - (c), (4) - (b)

**Correct answer:** B

---

## Question 3 / 6  (1 mark) — Multiple choice (select all that apply)

E-commerce recommendations were discussed briefly in the lecture. When a customer visits a website to buy a product, which of the following are important features that a recommendation system should take into account while making its recommendation?

- **A.** Name of the customer
- **B.** Age of the customer
- **C.** Gender of the customer
- **D.** Products that the customer has purchased in the past
- **E.** Profiles of customers who have a similar purchase behaviour
- **F.** The customer's PAN number

**Correct answer:** B, C, D, E

---

## Question 4 / 6  (1 mark) — Typed answer (numeric / short text)

Can you think of domains other than e-commerce where recommendations play an important role?


**Correct answer:** pattern: Films

---

## Question 5 / 6  (1 mark) — Single choice

You are given the data of marks scored by students in a class in a csv file. Your task is to find the class topper. Is this a machine learning problem?

- **A.** Yes
- **B.** No

**Correct answer:** B

---

## Question 6 / 6  (1 mark) — Typed answer (numeric / short text)

In the previous problem, you have access to a dataset. Consider the following claim:

"Data is an important aspect of any machine learning problem. So, every problem that has a dataset associated with it can be classified as a machine learning problem."

What is wrong with this claim?


**Correct answer:** pattern: Machine learning is data-driven. The mere presence of data is not enough, what we do with the data matters. Machine learning is the science of learning from data. In the previous problem, no learning is involved.

---



# AQ1.2: Activity Questions 2 - Not Graded

**Course:** Sep 2026 - MLT · **Section:** Week 1 · **Type:** Activity Questions · **Questions:** 4

## Question 1 / 4  (1 mark) — Multiple choice (select all that apply)

What are some of the broad paradigms of machine learning discussed in the lecture?

- **A.** Supervised learning
- **B.** Regression
- **C.** Unsupervised learning
- **D.** Clustering
- **E.** Sequential learning
- **F.** Online learning

**Correct answer:** A, C, E

---

## Question 2 / 4  (1 mark) — Multiple choice (select all that apply)

Which of the following scenarios can be modeled as a binary classification problem?

- **A.** Given the image of a chest X-Ray, determine the presence or absence of a tumor.
- **B.** Given a customer's financial background, determine if the customer can be given a loan or not.
- **C.** Given the history of rainfall in a given region, predict the amount of rainfall for a given duration
- **D.** Given a sound clip, determine the number of musical instruments that are present in it.

**Correct answer:** A, B

---

## Question 3 / 4  (1 mark) — Single choice

For every mail that comes to your inbox, you have to design an algorithm that can assign exactly one of these four labels to it:

- family
- friends
- work
- spam

What type of machine learning problem does this correspond to?

- **A.** Regression
- **B.** Binary classification (exactly 2 categories)
- **C.** Multi-class classification (more than 2 categories)
- **D.** This is not a supervised learning problem

**Correct answer:** C

---

## Question 4 / 4  (1 mark) — Multiple choice (select all that apply)

Assume that you find yourself in the following scenarios:

Scenario-1: You are given a bucket of red and blue balls. Someone commands you to separate them into two separate buckets of uniform color.

Scenario-2: You are given a bucket of black balls that look identical, but weigh differently. There is no one around you to tell you what to do. However, you try to separate the balls into different buckets, such that balls in a given bucket have more or less the same weight.

if a machine were to be trained to do these actions, what paradigms of machine learning would they correspond to?

- **A.** Scenario-1: supervised learning
- **B.** Scenario-2: unsupervised learning
- **C.** Scenario-1: unsupervised learning
- **D.** Scenario-2: supervised learning

**Correct answer:** A, B

---



# Week 1 - Graded Assignment 1

**Course:** Sep 2026 - MLT · **Section:** Week 1 · **Type:** Graded · **Questions:** 11

## Shared context

The information below is common to Questions 1 to 1
Note to Learners

The projection is treated as a vector in all the questions. If we wish to talk about the length of the projection, then that would be mentioned explicitly. Likewise, the residue after the projection is also treated as a vector. If we wish to talk about the length of the residue, that would be mentioned explicitly.

## Question 1 / 11  (0.5 marks) — Multiple choice (select all that apply)

Consider a point $\mathbf{x} = \begin{bmatrix}1\\-1\end{bmatrix}$ and a line passing through the origin which is represented by the vector $\mathbf{w} = \begin{bmatrix}3\\3\end{bmatrix}$. What can you say about the following quantities? (MSQ)

(1) the projection of $\mathbf{x}$ onto the line

(2) the residue

- **A.** The residue is equal to the zero vector.
- **B.** The residue is equal to the vector $\mathbf{x}$.
- **C.** The projection is the zero vector.
- **D.** The projection is equal to the vector $\mathbf{x}$.

**Correct answer:** B, C

---

## Shared context

The information below is common to Questions 2 to 5

Common data for questions (2) to (5)

Consider a point $P$ and a line $L$ that passes through the origin $O$. The point $R$ lies on the line.

![image](images/img_001.png)

We use the following notation:

$\mathbf{w} = \overrightarrow{OR}\\ \mathbf{x} = \overrightarrow{OP}$

## Question 2 / 11  (1 mark) — Single choice

Consider the following statements:

Statement-1: The projection of $\mathbf{x}$ on the line $L$ is given by $(\mathbf{x}^T \mathbf{w}) \mathbf{w}$

Statement-2: The projection of $\mathbf{x}$ on the line $L$ is given by $(\mathbf{x}^T \mathbf{w}) \mathbf{x}$

Statement-3: The projection of $\mathbf{x}$ on the line $L$ is given by $(\mathbf{x}^T \mathbf{x}) \mathbf{w}$

Statement-4: The projection of $\mathbf{x}$ on the line $L$ is given by $\mathbf{w}^T \mathbf{x}$

Which of the above statements is true?

- **A.** Statement-1
- **B.** Statement-2
- **C.** Statement-3
- **D.** Statement-4
- **E.** None of these statements are true.

**Correct answer:** E

---

## Question 3 / 11  (1 mark) — Typed answer (numeric / short text)

Find the length of the projection of $\mathbf{x}$ on the line $L$. Enter your answer correct to two decimal places.


**Correct answer:** range: 4.9 – 5.0

---

## Question 4 / 11  (1 mark) — Single choice

Find the residue after projecting $\mathbf{x}$ on the line $L$.

- **A.** $\begin{bmatrix} 3.5\\ 3.5 \end{bmatrix}$
- **B.** $\begin{bmatrix} -1.5\\ 1.5 \end{bmatrix}$
- **C.** $\begin{bmatrix} 2\\ 5 \end{bmatrix}$
- **D.** $\begin{bmatrix} 1\\ 4 \end{bmatrix}$

**Correct answer:** B

---

## Question 5 / 11  (1 mark) — Typed answer (numeric / short text)

Find the reconstruction error for this point. Enter your answer correct to two decimal places.


**Correct answer:** range: 4.4 – 4.6

---

## Question 6 / 11  (1 mark) — Single choice

Consider the following images of points in 2D space. The red line segments in one of the images represent the lengths of the residues after projecting the points on the line $L$. Which image is it?

Image-1

![image](images/img_002.png)

Image-2

![image](images/img_003.png)

- **A.** Image-1
- **B.** Image-2

**Correct answer:** B

---

## Question 7 / 11  (1 mark) — Typed answer (numeric / short text)

Consider a dataset that has $1000$ samples, where each sample belongs to $\mathbb{R}^{30}$. PCA is run on this dataset and the top $4$ principal components are retained, the rest being discarded. If it takes one unit of memory to store a real number, find the percentage decrease in storage space of the dataset by moving to its compressed representation. Enter your answer correct to two decimal places; it should lie in the range $[0, 100]$.


**Correct answer:** range: 86.2 – 86.35

---

## Shared context

The information below is common to Questions 8 to 9

Common Data for questions (8) to (9)

Consider a dataset that has $8$ points all of which belong to $\mathbb{R}^2$:

![image](images/img_010.png)

## Question 8 / 11  (1 mark) — Single choice

Find the covariance matrix of this dataset.

- **A.** $\begin{bmatrix} 4.5 & -0.5\\ -0.5 & 0.25 \end{bmatrix}$
- **B.** $\begin{bmatrix} 36 & -4\\ -4 & 2 \end{bmatrix}$
- **C.** $\begin{bmatrix} 1 & 0\\ 0 & 1 \end{bmatrix}$
- **D.** $\begin{bmatrix} 1 & 1\\ 1 & 1 \end{bmatrix}$

**Correct answer:** A

---

## Question 9 / 11  (1 mark) — Typed answer (numeric / short text)

If PCA is run on this dataset, find the variance of the dataset along the first principal component. The eigenvectors of the covariance matrix are given below:

$\begin{bmatrix} -0.993\\ 0.115 \end{bmatrix},\quad \begin{bmatrix} -0.115\\ -0.993 \end{bmatrix}$

Recall that the first principal component is the most important. Enter your answer correct to two decimal places.

Note: Do not try to round off or drop decimal places in the intermediate computations. If a number has 4 places after the decimal, use all of them.


**Correct answer:** range: 4.5 – 4.6

---

## Question 10 / 11  (1 mark) — Typed answer (numeric / short text)

Consider a dataset of $100$ points all of which lie in $\mathbb{R}^{5}$. The eigenvalues of the covariance matrix are given below:

$3.2,\quad 1.5,\quad 0.2,\quad 0.01,\quad 0.001$

If we run the PCA algorithm on this dataset and retain the top-$k$ principal components, what is a good choice of $k$? Use the heuristic that was discussed in the lectures.


**Correct answer:** 2

---

## Question 11 / 11  (1 mark) — Multiple choice (select all that apply)

PCA is run on a dataset that has $2$ features. The resulting principal components are $\mathbf{w}_1$ and $\mathbf{w}_2$. We represent the points in 2D space in terms of this new coordinate system made up of the principal components. The first coordinate corresponds to $\mathbf{w}_1$ and the second to $\mathbf{w}_2$. In such a scenario, what would be the sign of the coordinates for the points $P$ and $Q$?

![image](images/img_009.png)

- **A.** $P: (-ve, -ve)$
- **B.** $P: (-ve, +ve)$
- **C.** $Q: (+ve, +ve)$
- **D.** $Q: (+ve, -ve)$

**Correct answer:** B, D

---



# Week 1 - Programming Assignment 1

**Course:** Sep 2026 - MLT · **Section:** Week 1 · **Type:** Programming · **Questions:** 9

## Shared context

The information below is common to Questions 1 to 9
This assignment will be considered for the Bonus marks. Please check the grading document for more details.

Instructions:

(0) This assignment will not be considered for grading.

(1) Google colab for this assignment: link

(2) Click on "Copy to Drive", the button that appears just below the taskbar, to make a copy of this notebook in your drive. If you continue working with this notebook, changes will not be saved.

(3) For questions that involve plotting, just enter 0 as the answer in the portal.

(4) For numerical questions, there are two parts. The first part expects you to compute some quantity, say a parameter of a machine learning model. The second part will require you to convert this quantity (if it is not a scalar) into a scalar so that it can be entered as the answer on the portal to the corresponding NAT question.

## Question 1 / 9  (1 mark) — Typed answer (numeric / short text)

How many samples does the dataset have?


**Correct answer:** 100

---

## Question 2 / 9  (1 mark) — Typed answer (numeric / short text)

How many features does the dataset have?


**Correct answer:** 784

---

## Question 3 / 9  (1 mark) — Typed answer (numeric / short text)

Each sample corresponds to an image of dimension $28 \times 28$. Visualize one of these images using the matplotlib library.

You need to know how to reshape a feature vector. Refer to week-0 content for the same.
You can refer to the following document for plotting NumPy arrays as images using matplotlib.


**Correct answer:** 0

---

## Question 4 / 9  (1 mark) — Typed answer (numeric / short text)

Center the the dataset $\mathbf{X}$ around its mean. Call this centered dataset $\mathbf{X}^{\prime}$.

Conversion

Enter the following quantity as your answer correct to two decimal places:

$\cfrac{1}{n \cdot d} \sqrt{\sum \limits_{i = 1}^{n} \sum \limits_{j = 1}^{d} (X_{ij}^{\prime})^2}$


**Correct answer:** range: 0.22 – 0.24

---

## Question 5 / 9  (1 mark) — Typed answer (numeric / short text)

Compute the covariance matrix $\mathbf{C}$ of the centered dataset.

Conversion

Enter the following quantity as your answer correct to two decimal places:

$\cfrac{1}{d^2} \sqrt{\sum \limits_{i = 1}^{d} \sum \limits_{j = 1}^{d} C_{ij}^2}$


**Correct answer:** range: 1.35 – 1.37

---

## Question 6 / 9  (1 mark) — Typed answer (numeric / short text)

Compute the first and second principal components of the dataset, $\mathbf{w}_1$ and $\mathbf{w}_2$.

Conversion

Compute:

$\mathbf{w} = \mathbf{w}_1 + \mathbf{w}_2$

Enter the following quantity as your answer correct to two decimal places:

$\left| \sum \limits_{i = 1}^{d} w_i \right|$


**Correct answer:** range: 1.04 – 1.06

---

## Question 7 / 9  (1 mark) — Typed answer (numeric / short text)

Visualize the first principal component as an image.


**Correct answer:** 0

---

## Question 8 / 9  (1 mark) — Typed answer (numeric / short text)

Find the smallest value of $k$ for which the first $k$ principal components capture at least $95\%$ of the variance in the data.


**Correct answer:** 53

---

## Question 9 / 9  (1 mark) — Typed answer (numeric / short text)

Given a test_image, visualize the proxies by reconstructing it using the top $k$ principal components. Consider four values of $k$; values of $k$ for which the top-$k$ principal components explain:

(1) 20% of the variance
(2) 50% of the variance
(3) 80% of the variance
(4) 95% of the variance


**Correct answer:** 0

---



# Week 2 - Graded Assignment 2

**Course:** Sep 2026 - MLT · **Section:** Week 2 · **Type:** Graded · **Questions:** 10

## Question 1 / 10  (1 mark) — Single choice

Common Data for Questions 1 & 2

A function $k$ is defined as follows.

$ k: \mathbb{R}^d \times \mathbb{R}^d \rightarrow \mathbb{R}\\ k(x_1, x_2) = x_1^Tx_2$

Is $k$ a valid kernel?

- **A.** Yes
- **B.** No

**Correct answer:** A

---

## Question 2 / 10  (1 mark) — Single choice

If $k$ is the valid kernel, we apply it to the three-dimensional dataset to run the kernel PCA. Select the correct options.

- **A.** We cannot run the PCA as $k$ is not a valid kernel.
- **B.** It will be the same as PCA with no kernel.
- **C.** It will be the same as the polynomial transformation of degree 2 and then run the PCA.
- **D.** It will be the same as the polynomial transformation of degree 3 and then run the PCA.

**Correct answer:** B

---

## Question 3 / 10  (1 mark) — Multiple choice (select all that apply)

Consider ten data points lying on a curve of degree two in a two-dimensional space. We run a kernel PCA with a polynomial kernel of degree two on the same data points. Choose the correct options.

- **A.** The transformed data points will lie on a 5-dimensional subspace of $\mathbb{R}^6$.
- **B.** The transformed data points will lie on a 6-dimensional subspace of $\mathbb{R}^{10}$
- **C.** There will be some $w\in \mathbb{R}^6$ that all of the data points are orthogonal to.
- **D.** There will be some $w\in \mathbb{R}^{10}$ that all of the data points are orthogonal to.

**Correct answer:** A, C

---

## Question 4 / 10  (1 mark) — Multiple choice (select all that apply)

Which of the following matrices can not be appropriate matrix $K =X^TX$ for some data matrix $X$?

- **A.** $\begin{bmatrix} 1 & 8\\ 8 & -1 \end{bmatrix}$
- **B.** $\begin{bmatrix} 1 & 8\\ 8 & 1 \end{bmatrix}$
- **C.** $\begin{bmatrix} 1 & 8\\ -8 & 1 \end{bmatrix}$
- **D.** $\begin{bmatrix} 1 & 0\\ 0 & 1 \end{bmatrix}$

**Correct answer:** A, B, C

---

## Question 5 / 10  (1 mark) — Single choice

A function $k$ is defined as

$k: \mathbb{R}^2 \times \mathbb{R}^2 \rightarrow \mathbb{R}\\ k(x_1, x_2) = (x_1^Tx_2)^2$

Is $k$ a valid kernel?

- **A.** Yes
- **B.** No

**Correct answer:** A

---

## Question 6 / 10  (1 mark) — Single choice

Kernel PCA was run on the four data points $[1, 2]^T, [2, 3]^T, [2, -3]^T,$ and $[4, 4]^T$ with the polynomial kernel of degree 2. What will be the shape of the matrix $K$? Notations are used as per lectures.

- **A.** $2 \times 2$
- **B.** $4 \times 4$
- **C.** $6 \times 6$
- **D.** None of the above

**Correct answer:** B

---

## Question 7 / 10  (1 mark) — Single choice

Find the element at the index $(2, 3)$ of the matrix $K$ defined in Question 6. Take the points in the same order.

- **A.** $-4$
- **B.** $16$
- **C.** $13$
- **D.** $196$

**Correct answer:** B

---

## Question 8 / 10  (1 mark) — Typed answer (numeric / short text)

A dataset containing 200 examples in four-dimensional space has been transformed into higher dimensional space using the polynomial kernel of degree two. What will be the dimension of transformed feature space?


**Correct answer:** 15

---

## Question 9 / 10  (1 mark) — Single choice

Let $x_1, x_2, ..., x_n$ be $d$-dimensional data points $(d >n)$ and $X$ be the matrix of shape $d\times n$ containing the data points. The $k^{th}$ largest eigenvalue and corresponding unit eigenvector of $X^TX$ is $\lambda$ and $\alpha_k$, respectively. What will be the projection of $x_i$ on the $k^{th}$ principal component?

- **A.** $x_i^T\alpha_k$
- **B.** $\dfrac{x_i^T\alpha_k}{\lambda}$
- **C.** $\dfrac{x_i^TX\alpha_k}{\sqrt{\lambda}}$
- **D.** $\dfrac{x_i^TX\alpha_k}{\sqrt{n\lambda}}$

**Correct answer:** C

---

## Question 10 / 10  (1 mark) — Single choice

Let $k_1$ and $k_2$ be two valid kernels. Is $3k_1+5k_2$ a valid kernel?

- **A.** Yes
- **B.** No

**Correct answer:** A

---



# Week 2 - Programming Assignment 2

**Course:** Sep 2026 - MLT · **Section:** Week 2 · **Type:** Programming · **Questions:** 7

## Shared context

The information below is common to Questions 1 to 7
This assignment will be considered for the Bonus marks. Please check the grading document for more details.

Instructions:

(0) This assignment will not be considered for grading.

(1) Google colab for this assignment: link

(2) Click on "Copy to Drive", the button that appears just below the taskbar, to make a copy of this notebook in your drive. If you continue working with this notebook, changes will not be saved.

(3) For questions that involve plotting, just enter 0 as the answer in the portal.

(4) For numerical questions, there are two parts. The first part expects you to compute some quantity, say a parameter of a machine learning model. The second part will require you to convert this quantity (if it is not a scalar) into a scalar so that it can be entered as the answer on the portal to the corresponding NAT question.

## Question 1 / 7  (1 mark) — Typed answer (numeric / short text)

Plot the dataset using matplotlib.


**Correct answer:** 0

---

## Question 2 / 7  (1 mark) — Typed answer (numeric / short text)

How many samples are there in the dataset?


**Correct answer:** 1000

---

## Question 3 / 7  (1 mark) — Typed answer (numeric / short text)

How many features are there in the dataset?


**Correct answer:** 2

---

## Question 4 / 7  (1 mark) — Typed answer (numeric / short text)

Find the kernalmatrix $K$ using the polynomial kernel with degree 2 .

Conversion

Enter the following quantity as your answer correct to two decimal places:

$\cfrac{1}{n} \sqrt{\sum \limits_{i = 1}^{n} \sum \limits_{j = 1}^{n} (K_{ij}^{\prime})^2}$


**Correct answer:** range: 2.0 – 2.15

---

## Question 5 / 7  (1 mark) — Typed answer (numeric / short text)

Find the kernalmatrix $K$Gaussian kernel with parameter $\sigma = 2$

Conversion

Enter the following quantity as your answer correct to two decimal places:

$\cfrac{1}{n} \sqrt{\sum \limits_{i = 1}^{n} \sum \limits_{j = 1}^{n} (K_{ij})^2}$


**Correct answer:** range: 0.7 – 0.9

---

## Question 6 / 7  (1 mark) — Typed answer (numeric / short text)

Find the kernalmatrix $K$ obtained in problem 4. Call this centered matrix $KC$ .

Conversion

Enter the following quantity as your answer correct to two decimal places:

$\cfrac{1}{n} \sqrt{\sum \limits_{i = 1}^{n} \sum \limits_{j = 1}^{n} KC_{ij}^2}$


**Correct answer:** range: 1.4 – 1.5

---

## Question 7 / 7  (1 mark) — Typed answer (numeric / short text)

Find the kernalmatrix $K$ obtained in problem 4. Call this centered matrix $KC$ .

Conversion

Enter the following quantity as your answer correct to two decimal places:

$\dfrac{1}{n}\sum_{i = 1}^{n} |\alpha_i| + \dfrac{1}{n}\sum_{i = 1}^{n} |\beta_i|$


**Correct answer:** range: 1.6 – 1.9

---



# AQ3.1: Activity Questions 1 - Not Graded

**Course:** Sep 2026 - MLT · **Section:** Week 3 · **Type:** Activity Questions · **Questions:** 4

## Question 1 / 4  (1 mark) — Single choice

How many configurations are possible for partitioning 100 data points into 10 clusters if these clusters are allowed to be empty?

- **A.** $10^{100}$
- **B.** $100^{10}$
- **C.** $100*10$
- **D.** $100 \choose 10$

**Correct answer:** A

---

## Question 2 / 4  (1 mark) — Multiple choice (select all that apply)

A cluster will be good if:

- **A.** The points in the cluster are far apart.
- **B.** The points in the cluster are close to the mean of the cluster.
- **C.** The points in the cluster are homogeneous.
- **D.** The points in the cluster are heterogeneous.

**Correct answer:** B, C

---

## Question 3 / 4  (1 mark) — Single choice

If $z_1, z_2, ..., z_n$ represent the clusters assigned to data points $x_1, x_2, ..., x_n$ respectively, then which of the following would represent the mean ($\mu_k$) of cluster $k$?

- **A.** $\mu_k = \sum_{i=1}^k{z_i}$
- **B.** $\mu_k = \sum_{i=1}^k{x_i}$
- **C.** $\mu_k = \sum{x_i \mathbb{1}(z_i = k)} $
- **D.** $\mu_k = \dfrac{\sum{\mathbb{1}(z_i = k)}}{\sum{x_i \mathbb{1}(z_i = k)}} $
- **E.** $\mu_k = \dfrac{\sum{x_i \mathbb{1}(z_i = k)}}{\sum{\mathbb{1}(z_i = k)}} $

**Correct answer:** E

---

## Question 4 / 4  (1 mark) — Single choice

If $z_1, z_2, ..., z_n$ represent the clusters assigned to data points $x_1, x_2, ..., x_n$ respectively, and $\mu_k$ represents the mean of cluster $k$, then which of the following would be a good measure for ‘goodness’ of partitions?

- **A.** $ \min\limits_{{z_1, z_2, ..., z_n}} \sum_i^n{||x_i - \mu_{i}||^2}$
- **B.** $ \min\limits_{{z_1, z_2, ..., z_n}} \sum_i^n{||x_i - z_i||^2}$
- **C.** $ \min\limits_{z_1, z_2, ..., z_n} \sum_i^n{||x_i - \mu_{z_i}||^2}$

**Correct answer:** C

---



# AQ3.2: Activity Questions 2 - Not Graded

**Course:** Sep 2026 - MLT · **Section:** Week 3 · **Type:** Activity Questions · **Questions:** 4

## Question 1 / 4  (1 mark) — Single choice

Does k-means always converge?

- **A.** Yes
- **B.** No

**Correct answer:** A

---

## Question 2 / 4  (1 mark) — Single choice

The solution produced by k-means algorithm is always optimal.

- **A.** True
- **B.** False

**Correct answer:** B

---

## Question 3 / 4  (1 mark) — Multiple choice (select all that apply)

Which of the following is/are True?

- **A.** K-means algorithm automatically determines the optimal value of K.
- **B.** K-means algorithm can not automatically determine the value of K. It has to be provided as an input parameter.
- **C.** Finding optimal clusters is an NP-hard problem.
- **D.** K-means helps us find a solution to an NP-hard problem.

**Correct answer:** B, C

---

## Question 4 / 4  (1 mark) — Single choice

If in an iteration $t$, the distance of a data point ($x_i$) from the mean of its currently assigned cluster ($z^{t}_i$) is the least as compared to its distance from the means of the other clusters, we do not change the cluster assigned to this data point ($x_i$) in this iteration.

In this context, which of the following is true?

- **A.** This implies that $z^t_i$ will be the final cluster assigned to $x_i$ and it's cluster will never change in any subsequent iteration.
- **B.** The cluster assigned to $x_i$ may change in some of the subsequent iteration(s).

**Correct answer:** B

---



# Week 3 - Graded Assignment 3

**Course:** Sep 2026 - MLT · **Section:** Week 3 · **Type:** Graded · **Questions:** 10

## Question 1 / 10  (1 mark) — Single choice

What would be the correct relationship among the following three quantities?:

(1) $\sum_{i=1}^{n}||x_i - \mu^t_{z_i^{t}} ||^2$,

(2) $\sum_{i=1}^{n}||x_i - \mu^{t}_{z_i^{t+1}} ||^2$ and

(3) $\sum_{i=1}^{n}||x_i - \mu^{t+1}_{z_i^{t+1}}||^2$

where $\mu^t_{z_i^{t}}$ and $\mu^{t+1}_{z_i^{t+1}}$ refer to means of cluster $z_i$ in iterations $t$ and $t+1$ respectively. And $\mu^t_{z_i^{t+1}}$ is the mean of the cluster $z_i$ where $x_i$ is going to move in the next (i. e., $(t+1)^{th}$) iteration.

- **A.** (1) > (2) < (3)
- **B.** (1) < (2) < (3)
- **C.** (1) > (2) > (3)
- **D.** (1) < (2) > (3)

**Correct answer:** C

---

## Question 2 / 10  (1 mark) — Single choice

Consider that in an iteration $t$ of Lloyd's algorithm, the partition configuration ($P^t$) is $z^t_1, z^t_2, ..., z^t_n$ where each $z^t_i \in {1, 2, ..., k}$. Assume that the algorithm does not converge in iteration $t$, and hence some re-assignment happens, thus updating the partition configuration in the next iteration ($P^{t+1}$) to $z^{t+1}_1, z^{t+1}_2, ..., z^{t+1}_n$. How can we say that partition configuration $P^{t+1}$ is better than $P^t$?

- **A.** The value of the objective function for $P^{t+1}$ should be more than that for $P^{t}$
- **B.** The value of the objective function for $P^{t+1}$ should be lesser than that for $P^{t}$
- **C.** The value of the objective function for $P^{t+1}$ and $P^{t}$ should be same.

**Correct answer:** B

---

## Question 3 / 10  (1 mark) — Multiple choice (select all that apply)

With respect to Lloyd’s algorithm, choose the correct statements:

- **A.** At the end of k-means, the objective function settles in a local minima and reaching global minima may not be guaranteed.
- **B.** At the end of k-means, the objective function always settles in the global minima.
- **C.** The clusters produced by K-means are optimal.
- **D.** If the resources are limited and the data set is huge, it will be good to prefer K-means over K-means ++.
- **E.** In practice, k should be as large as possible.

**Correct answer:** A, D

---

## Question 4 / 10  (1 mark) — Single choice

Consider two cluster centres $\mu_1$ and $\mu_2$ corresponding to two clusters $C_1$ and $C_2$ as shown in the below image. Consider four half spaces represented by lines $l_1, l_2, l_3$ and $l_4$. Where would the data points falling in cluster $C_1$ lie?

![image](images/img_1.png)

- **A.** To the left of $l_1$
- **B.** Between $l_1$ and $l_2$
- **C.** Between $l_3$ and $l_4$
- **D.** To the left of $l_3$
- **E.** To the left of $l_2$

**Correct answer:** D

---

## Question 5 / 10  (1 mark) — Single choice

Which of the following best represents a valid voronoi diagram for K-means algorithm with K = 3? (The dots represent the cluster centres of respective clusters.)

- **A.** ![image](images/v4.png)
- **B.** ![image](images/v3.png)
- **C.** ![image](images/v2.png)
- **D.** ![image](images/v1.png)

**Correct answer:** D

---

## Question 6 / 10  (1 mark) — Single choice

Consider the following data points:

![image](images/c1.png)

Assume that K-means is applied on this data with $k$ = 2. Which of the following are expected to be the clusters produced?

Note: Different colors represent different clusters.

- **A.** ![image](images/c2.png)
- **B.** ![image](images/c3.png)

**Correct answer:** B

---

## Question 7 / 10  (1 mark) — Single choice

Assume that in the initialization step of k-means++, the squared distances from the closest mean for 10 points $x_1, x_2, ..., x_{10}$ are: 25, 67, 89, 24, 56, 78, 90, 85, 35, 95. Which point has the highest probability of getting chosen as the next mean and how much will that probability be?

- **A.** $x_4$, 0.24
- **B.** $x_4$, 0.037
- **C.** $x_{10}$, 0.95
- **D.** $x_{10}$, 0.1475

**Correct answer:** D

---

## Question 8 / 10  (1 mark) — Single choice

Consider 7 data points $x_1, x_2, ..., x_7$: {(0, 4), (4, 0), (2, 2), (4, 4), (6, 6), (5, 5), (9, 9)}. Assume that we want to form 3 clusters from these points using K-Means algorithm. Assume that after first iteration, clusters $C1, C2, C3$ have the following data points:

$C1$: {(2,2), (4,4), (6,6)}

$C2$: {(0,4), (4,0)}

$C3$: {(5,5), (9,9)}

After second iteration, which of the clusters is the data point (2, 2) expected to move to?

- **A.** $C_1$
- **B.** $C2$
- **C.** $C_3$
- **D.** Can’t say, it is not deterministic.

**Correct answer:** B

---

## Question 9 / 10  (1 mark) — Single choice

Which of the following statements are True?

K-means is sensitive to cluster center initializations.
Bad initialization can lead to poor convergence speed.
Bad initialization can lead to bad overall clustering.

- **A.** 1 and 3
- **B.** 1 and 2
- **C.** 2 and 3
- **D.** 1, 2, and 3

**Correct answer:** D

---

## Question 10 / 10  (1 mark) — Single choice

If the data set has two features $x_1$ and $x_2$, which of the following are true for K means clustering with k = 3?

If $x_1$ and $x_2$ have a correlation of 1, the cluster centres will be in a straight line.
If $x_1$ and $x_2$ have a correlation of 0, the cluster centres will be in straight line.

- **A.** 1
- **B.** 2
- **C.** None of these. Correlation does not affect cluster centres’ position.

**Correct answer:** A

---



# Week 3 - Programming Assignment 3

**Course:** Sep 2026 - MLT · **Section:** Week 3 · **Type:** Programming · **Questions:** 6

## Shared context

The information below is common to Questions 1 to 6
This assignment will be considered for the Bonus marks. Please check the grading document for more details.

Instructions:

(0) This assignment will not be considered for grading.

(1) Google colab for this assignment: link

(2) Click on "Copy to Drive", the button that appears just below the taskbar, to make a copy of this notebook in your drive. If you continue working with this notebook, changes will not be saved.

(3) For questions that involve plotting, just enter 0 as the answer in the portal.

(4) For numerical questions, there are two parts. The first part expects you to compute some quantity, say a parameter of a machine learning model. The second part will require you to convert this quantity (if it is not a scalar) into a scalar so that it can be entered as the answer on the portal to the corresponding NAT question.

## Question 1 / 6  (1 mark) — Typed answer (numeric / short text)

How many samples are there in the dataset?


**Correct answer:** 1998

---

## Question 2 / 6  (1 mark) — Typed answer (numeric / short text)

How many features are there in the dataset?


**Correct answer:** 2

---

## Question 3 / 6  (1 mark) — Typed answer (numeric / short text)

Plot the dataset using matplotlib.


**Correct answer:** 0

---

## Question 4 / 6  (1 mark) — Typed answer (numeric / short text)

Instructions

 Assume k = 3. Take the data points with indices 200, 800 and 1200 in X to be the initial cluster centers

Write a function `assign_clusters(X, k, cluster_centers)` that assigns a cluster to each data point as per their distance from each cluster centre and returns a vector `z`, where $z[i] \in \{0, 1, 2\}$.

What is the mean of the values in vector `z`? Provide the answer correct up to three decimal places.


**Correct answer:** range: 0.65 – 0.75

---

## Question 5 / 6  (1 mark) — Typed answer (numeric / short text)

Plot the data points, with different color for different clusters.


**Correct answer:** 0

---

## Question 6 / 6  (1 mark) — Typed answer (numeric / short text)

Write a function `compute_cluster_centers(X, z, k)` that computes the clusters' centers as per `z` and returns `k` new cluster centers.

What is the mean of the three cluster centers? Provide the $x_1$ and $y_1$ component. Provide both components correct up to three decimal places


**Correct answer:** range: -3 – -2 1 mark Expected range: -0.25 – -0.15 1 mark

---



# Week 4 - Graded Assignment 4

**Course:** Sep 2026 - MLT · **Section:** Week 4 · **Type:** Graded · **Questions:** 11

## Shared context

The information below is common to Questions 1 to 6

For all questions involving the Bernoulli distribution, the parameter $p$ is $P(x = 1)$.

## Question 1 / 11  (1 mark) — Single choice

Consider a dataset that has $10$ zeros and $5$ ones. What is the likelihood function if we assume a Bernoulli distribution with parameter $p$ as the probabilistic model?

- **A.** $p^{15}$
- **B.** $(1 - p)^{15}$
- **C.** $p^{10} \cdot (1 - p)^5$
- **D.** $p^{5} \cdot (1 - p)^{10}$

**Correct answer:** D

---

## Question 2 / 11  (1 mark) — Typed answer (numeric / short text)

In the previous question, what is the estimate of $\hat{p}_{\tiny ML}$? Enter your answer correct to two decimal places.


**Correct answer:** range: 0.32 – 0.34

---

## Question 3 / 11  (1 mark) — Single choice

Consider a dataset that has a single feature ($x$). The first column in the table below represents the value of the feature, the second column represents the number of times it occurs in the dataset.

| $x$ | Frequency || -1 | 1 | | 0 | 1 | | 2 | 4 | | 4 | 2 | | 5 | 2 |

If we use a Gaussian distribution to model this data, find the maximum likelihood estimate of the mean.

- **A.** $2$
- **B.** $0$
- **C.** $2.5$
- **D.** The mean cannot be computed as the variance of the Gaussian is not explicitly specified.

**Correct answer:** C

---

## Question 4 / 11  (1 mark) — Single choice

Consider a beta prior for the parameter $p$ of a Bernoulli distribution:

$p \sim \text{Beta}(3, 2)$

The dataset has $15$ ones and $10$ zeros. What is the posterior?

- **A.** $\text{Beta}(3, 2)$
- **B.** $\text{Beta}(13, 17)$
- **C.** $\text{Beta}(18, 12)$
- **D.** $\text{Beta}(17, 11)$

**Correct answer:** C

---

## Question 5 / 11  (1 mark) — Typed answer (numeric / short text)

In the previous question, we use the expected value of the posterior as a point-estimate for the parameter of the Bernoulli distribution. What is $\hat{p}$? Enter your answer correct to two decimal places.


**Correct answer:** range: 0.59 – 0.61

---

## Question 6 / 11  (1 mark) — Single choice

Consider the following prior distribution (Beta) of the parameter $p$ of a Bernoulli distribution:

![image](images/img_012.png)

After observing $10$ data-points, the following is the posterior distribution:

![image](images/img_013.png)

Ignore the values on the Y-axis and just focus on the shapes of the distributions. Which of the following could correspond to the observed data?

- **A.** $\{1,\quad 1,\quad 1,\quad 0,\quad 1,\quad 1,\quad 0,\quad 1,\quad 1,\quad 1\}$
- **B.** $\{0,\quad 1,\quad 0,\quad 0,\quad 0,\quad 1,\quad 0,\quad 0,\quad 0,\quad 0\}$
- **C.** $\{1,\quad 1,\quad 0,\quad 1,\quad 0,\quad 0,\quad 0,\quad 1,\quad 1,\quad 0\}$

**Correct answer:** C

---

## Shared context

The information below is common to Questions 7 to 11

Common Data for questions (7) to (9)

We wish to fit a GMM with $K = 2$ for a dataset having $4$ points. At the beginning of the $t^{th}$ time step of the EM algorithm, we have $\theta^{(t)}$ as follows:

$\pi_1 = 0.3,\quad \pi_2 = 0.7\\ \mu_1 = 2,\quad \sigma_1^2 = 1\\ \mu_2 = 3,\quad \sigma_2^2 = 1$

The density of the points given a particular mixture is given to you for all four points. $f$ is the density of a Gaussian.

| $x_i$ | $f(x_i\ |\ z_i = 1)$ | $f(x_i\ |\ z_i = 2)$ || 1 | 0.242 | 0.054 | | 2 | 0.399 | 0.242 | | 3 | 0.242 | 0.399 | | 4 | 0.054 | 0.242 |

Use three decimal places for all quantities throughout the questions.

## Question 7 / 11  (1 mark) — Typed answer (numeric / short text)

What is the value of $\lambda^{i}_k$ for $i = 1$ and $k = 2$ after the E-step? Enter your answer correct to three decimal places.


**Correct answer:** range: 0.32 – 0.36

---

## Question 8 / 11  (1 mark) — Single choice

If we pause the algorithm at this stage (after the E-step) and use the $\lambda_k^{i}$ values to do a hard-clustering, what would be the cluster assignment? We use the following rule to come up with cluster assignments:

$z_i = \operatorname*{argmax} \limits_{k} \lambda_k^{i}$

The answer is in the form of a vector: $\mathbf{z} = \begin{bmatrix}z_1 & z_2 & z_3 & z_4\end{bmatrix}^T$.

- **A.** $\begin{bmatrix} 1 & 1 & 1 & 1 \end{bmatrix}^T$
- **B.** $\begin{bmatrix} 2 & 2 & 2 & 2 \end{bmatrix}^T$
- **C.** $\begin{bmatrix} 1 & 1 & 2 & 2 \end{bmatrix}^T$
- **D.** $\begin{bmatrix} 1 & 2 & 2 & 2 \end{bmatrix}^T$

**Correct answer:** D

---

## Question 9 / 11  (1 mark) — Typed answer (numeric / short text)

What is the value of $\mu_1$ after the M-step? Enter your answer correct to three decimal places.


**Correct answer:** range: 1.7 – 1.9

---

## Question 10 / 11  (1 mark) — Typed answer (numeric / short text)

A GMM is fit for a dataset with $5$ points. At some time-step in the EM algorithm, the following are the values of $\lambda_k^{i}$ for all points in the dataset for the $k^{th}$ mixture after the E-step:

$\lambda_k^{1} = 0.3\\ \lambda_k^{2} = 0.1\\ \lambda_k^{3} = 0.4\\ \lambda_k^{4} = 0.8\\ \lambda_k^{5} = 0.2$

What is the estimate of $\pi_k$ after the M-step? Enter your answer correct to two decimal places.


**Correct answer:** range: 0.35 – 0.37

---

## Question 11 / 11  (1 mark) — Single choice

What is the value of the following expression after the E-step at time-step $t$ in the EM algorithm? There are $100$ data-points and $3$ mixtures.

$\sum \limits_{i = 1}^{100} \sum \limits_{k = 1}^{3} \lambda_k^{i}$

- **A.** $3$
- **B.** $100$
- **C.** $103$
- **D.** $300$
- **E.** $1$
- **F.** The answer depends on the time-step $t$ we are at

**Correct answer:** B

---



# Week 4 - Programming assignment 4.1

**Course:** Sep 2026 - MLT · **Section:** Week 4 · **Type:** Programming · **Questions:** 10

## Shared context

The information below is common to Questions 1 to 10
Link to colab: https://colab.research.google.com/drive/1s8khUEQX74nLxHbyTJcAt1FPJDnWa4lp?usp=sharing

## Question 1 / 10  (1 mark) — Typed answer (numeric / short text)

For the dataset X given below, what is the maximum likelihood estimate of the mean if we use a Bernoulli distribution with parameter $p$ to model this data? Perform all your operations in the cell given below. Do not change the seed value. Enter your answer correct to three decimal places.


**Correct answer:** range: 0.5 – 0.6

---

## Question 2 / 10  (1 mark) — Typed answer (numeric / short text)

Sample $1000$ points from a Bernoulli distribution whose parameter is $p = 0.7$. Compute the maximum likelihood estimate of the parameter given this sample. Perform all your operations in the cell given below. Enter your answer correct to three decimal places.

Note

(1) The parameter $p$ of a Bernoulli distribution always points to $P(x = 1)$.

(2) It may seem pointless to compute the MLE when the parameter is already known to us. But this is a good exercise to verify our understanding of concepts with such toy-datasets.


**Correct answer:** range: 0.7 – 0.8

---

## Question 3 / 10  (1 mark) — Typed answer (numeric / short text)

Plot a bar graph of the above sample. You can use the plt.bar method. To know more about a method in Google Colab type plt.bar? in a cell and run it.


**Correct answer:** 0

---

## Question 4 / 10  (1 mark) — Typed answer (numeric / short text)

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


**Correct answer:** 0

---

## Question 5 / 10  (1 mark) — Typed answer (numeric / short text)

Sample $1000$ points from a six sided, biased die with faces: $1, 2, 3, 4, 5, 6$. The parameters corresponding to the six faces are:

$[0.1, 0.2, 0.3, 0.3, 0.05, 0.05]$

Note that this is a categorical distribution. Refer to the practice assignment for a similar problem. Find the maximum likelihood estimate of the parameter $p_3$ (corresponds to the third face). Perform all your operations in the cell given below. Enter your answer correct to three decimal places.


**Correct answer:** range: 0.3 – 0.4

---

## Question 6 / 10  (1 mark) — Typed answer (numeric / short text)

Plot the bar graph for the above sample.


**Correct answer:** 0

---

## Question 7 / 10  (1 mark) — Typed answer (numeric / short text)

Consider the following Gaussian distribution:

$\mathcal{N}(3, 1.5)$

Compute the density of the point $5$ with respect to this distribution. Enter your answer correct to three decimal places.


**Correct answer:** range: 0.1 – 0.2

---

## Question 8 / 10  (1 mark) — Typed answer (numeric / short text)

Generate a dataset of $1000$ points from a Gaussian distribution with mean $3$ and standard deviation $1.5$. Find the maximum likelihood estimate of the mean for this dataset. Enter your answer correct to three decimal places. Use the cell given below for all your computations. You can search for the method to use from the NumPy docs. It is quite similar to what we did for the case of the Bernoulli and categorical distributions.


**Correct answer:** range: 2.9 – 3

---

## Question 9 / 10  (1 mark) — Typed answer (numeric / short text)

Plot the histogram of the dataset given above. Use the plt.hist method.


**Correct answer:** 0

---

## Question 10 / 10  (1 mark) — Typed answer (numeric / short text)

Plot the beta distribution for the following values:

(1) $\alpha = 5, \beta = 5$

(2) $\alpha = 5, \beta = 1.5$

(3) $\alpha = 1.5, \beta = 5$

(4) $\alpha = 0.5, \beta = 0.5$

Do not worry about the normalization constant. Use plt.subplot(2, 2, i) to plot all four distributions in a single figure. i should take the values 1, 2, 3 and 4 for these four subplots. If you are not sure how it works, google it. Stackoverflow will be of great help here.


**Correct answer:** 0

---



# Week 4 - Programming assignment 4.2

**Course:** Sep 2026 - MLT · **Section:** Week 4 · **Type:** Programming · **Questions:** 11

## Shared context

The information below is common to Questions 1 to 11
Link to colab: https://colab.research.google.com/drive/13sd6sR2rE4CwpP2p71v0ZIO4rozlyGbx?usp=sharing

## Question 1 / 11  (1 mark) — Typed answer (numeric / short text)

Consider a GMM with $K = 3$. The mixture probabilities are given below. It is easier to work with zero-indexing, hence we will index our mixtures starting from $0$:

$\pi_0 = 0.3\\ \pi_1 = 0.5\\ \pi_2 = 0.2$

Perform step-1 of the sampling process by choosing one of the three mixtures based on the above distribution. Call this value $k$. Use the cell given below for all your computation. Do not change the seed value. Enter $k$ as your answer.


**Correct answer:** 1

---

## Question 2 / 11  (1 mark) — Typed answer (numeric / short text)

Now we move to step-2 of the sampling process. Sample a point from mixture $k$ (obtained from the previous question). The means and variances of the mixtures are as follows:

$\mu_1 = -4, \sigma_1^2 = 2\\ \mu_2 = 0, \sigma_2^2 = 1\\ \mu_3 = 5, \sigma_3^2 = 3$

Use the cell given below for all your computation. Enter the sampled point correct to three decimal places.


**Correct answer:** range: 0.9 – 1

---

## Question 3 / 11  (1 mark) — Typed answer (numeric / short text)

Now that we have sampled one point, we are ready to do more. Sample $100,000$ points from the GMM. Generate each point step by step. Store the samples in a NumPy array X of shape $(100,000, )$. X[i] should hold the value of the $i^{th}$ point generated from the GMM. Use the cell below for all your computation. Enter the mean of X as your answer correct to three decimal places.


**Correct answer:** range: -0.22 – -0.18

---

## Question 4 / 11  (1 mark) — Typed answer (numeric / short text)

Plot a histogram of the dataset. Play around with the bins parameter of the plt.hist method.


**Correct answer:** 0

---

## Question 5 / 11  (1 mark) — Typed answer (numeric / short text)

Write a function init that initializes the parameters of the GMM and returns theta_0, a NumPy array of shape $(3K, )$. The first $K$ elements of theta_0 ($\boldsymbol{\theta}^{(0)}$) represents the means of the three mixtures, the next $K$ represent the variances and the last $K$ represent the mixture probabilities.

The exact values to be used are as follows:

(1) $\mu_0 = 1, \mu_1 = 2, \mu_2 = 3$

(2) $\sigma_0^2 = \sigma_1^2 = \sigma_2^2 = 1$

(3) $\pi_0 = \pi_1 = \pi_2 = 1/3$

Enter $||\boldsymbol{\theta}^{(0)}||$ as your answer correct to two decimal places. Keep this variable theta_0 as it will be used in subsequent problems.


**Correct answer:** range: 4.1 – 4.2

---

## Question 6 / 11  (1 mark) — Typed answer (numeric / short text)

Write a function estep that accepts theta and X as arguments. It should perform the E-step and return an array lamb of shape (n, K). The element lamb[i][k] is equal to $\lambda_k^{i}$. For the purposes of evaluation, run the function on theta_0 and X. Call the returned value lamb_1. Compute the sum of the zeroth column of the matrix lamb_1 and enter that as your answer correct to two decimal places. Keep this variable lamb_1 as it will be used in subsequent problems.


**Correct answer:** range: 68200 – 68400

---

## Question 7 / 11  (1 mark) — Typed answer (numeric / short text)

Write a function mstep that accepts lamb and X as arguments. It should perform the M-step and return a NumPy array theta, the updated parameters, namely. We follow the same convention for storing the parameters as was done during the init step. For the purposes of evaluation, compute the value of the function for lamb_1 and X. Call the returned value theta_1 ($\boldsymbol{\theta}^{(1)}$). Enter $||\boldsymbol{\theta}^{(1)}||$ as your answer correct to two decimal places.


**Correct answer:** range: 8.6 – 8.8

---

## Question 8 / 11  (1 mark) — Typed answer (numeric / short text)

Given two vectors $\boldsymbol{\theta}^{(t)}$ and $\boldsymbol{\theta}^{(t + 1)}$, write a function distance that accepts these two vectors as arguments and returns the distance between them:

$||\boldsymbol{\theta}^{(t + 1)} - \boldsymbol{\theta}^{(t)}||$

For the purposes of evaluation, compute the distance between $\boldsymbol{\theta}^{(0)}$ and $\boldsymbol{\theta}^{(1)}$ and report your answer correct to two decimal places.


**Correct answer:** range: 6.2 – 6.3

---

## Question 9 / 11  (1 mark) — Typed answer (numeric / short text)

Perform the EM algorithm until convergence. The stopping-criterion is that the distance between the two parameter-vectors should be less than $0.01$.

$||\boldsymbol{\theta}^{(t + 1)} - \boldsymbol{\theta}^{(t)}|| < 0.01$

Initialize the parameters to $\boldsymbol{\theta}^{(0)}$. Find the number of iterations it takes for the algorithm to converge. Enter this as your answer.

This is going to take some time. Hold tight!


**Correct answer:** range: 70 – 75

---

## Question 10 / 11  (1 mark) — Typed answer (numeric / short text)

Let us now verify the correctness of our algorithm. We know the true parameters here:

$\boldsymbol{\theta} = \begin{bmatrix} -4\\ 0\\ 5\\ 2\\ 1\\ 3\\ 0.3\\ 0.5\\ 0.2 \end{bmatrix}$

Let $\boldsymbol{\theta}^{*}$ be the parameter at convergence. Compute the distance between this vector and the true parameter vector. Enter your answer correct to two decimal places. The smaller the distance, better our estimate.


**Correct answer:** range: 0.09 – 0.11

---

## Question 11 / 11  (1 mark) — Typed answer (numeric / short text)

We shall do a hard clustering of the data-points. Use the final lamb value obtained and cluster the points using:

$z_i = \operatorname*{argmax} \limits_{k} \lambda_k^{i}$

Let $0$, $1$ and $2$ correspond to the colors red, blue and green respectively. Plot three colored histograms on the same figure, one for each cluster.


**Correct answer:** 0

---



# Week 5 - Graded Assignment 5

**Course:** Sep 2026 - MLT · **Section:** Week 5 · **Type:** Graded · **Questions:** 12

## Shared context

The information below is common to Questions 1 to 2

(1) In the following assignment, $X$ denotes the data matrix of shape $(d, n)$ where $d$ and $n$ are the number of features and samples, respectively.

(2) $x_i$ denotes the $i^{th}$ sample and $y_i$ denotes the corresponding label.

(3) $w$ denotes the weight vector (parameter) in the linear regression model.

## Question 1 / 12  (1 mark) — Single choice

An ML engineer comes up with two different models for the same dataset. The performances of these two models on the training dataset and test dataset are as follows:

Model 1: Training error = $0.9$; Test error = $0.1$
Model 2: Training error = $0.1$; Test error = $10$

Which model you would select?

- **A.** Model 1
- **B.** Model 2

**Correct answer:** A

---

## Question 2 / 12  (1 mark) — Single choice

Consider a model $h$ for a given $d$-dimensional training data points ${x_1, x_2, ..., x_n}$ and corresponding labels ${y_1, y_2, ..., y_n}$ as follows:

$h: \mathbb{R}^d \rightarrow \mathbb{R}\\ h(x_i) = \overline y$

where $\overline y$ is the average of all the labels. Which of the following error function will always give the zero training error for the above model?

- **A.** $\sum\limits_{i=1}^{n}(h(x_i) - y_i)^2$
- **B.** $\sum\limits_{i=1}^{n}| (h(x_i)-y_i)|$
- **C.** $\sum\limits_{i=1}^{n} (h(x_i)-y_i)$
- **D.** $\sum\limits_{i=1}^{n} (h(x_i)-y_i)^3$

**Correct answer:** C

---

## Shared context

The information below is common to Questions 3 to 5

Common Data for Questions 3 & 4

Consider the following dataset with one feature

$ \begin{array}{ll} x_1 & label(y) \\ -1 & 5 \\ 0 & 7 \\ 1 & 6 \end{array} $

## Question 3 / 12  (1 mark) — Typed answer (numeric / short text)

We want to fit a linear regression model of the form $y_i = w^Tx_i$. Assume that the initial weight vector is $w = [2]$. What will be the weight after one iteration using the gradient descent algorithm assuming squared loss function? Assume the learning rate is $\eta = 1$.


**Correct answer:** -4

---

## Question 4 / 12  (1 mark) — Typed answer (numeric / short text)

If we stop the algorithm at the weight calculated in question 1, what will be the prediction for the data point $x_1 = -2$?


**Correct answer:** 8

---

## Question 5 / 12  (1 mark) — Single choice

Assume that $w^t$ denotes the updated weight after the $t^{th}$ iteration in the stochastic gradient descent. At each step, a random sample of the data points is considered for weight update. What will be the final weight $w$ after $T$ iterations?

- **A.** $w^T$
- **B.** $w^1+w^2+...+w^T$
- **C.** $\dfrac{1}{T}\sum\limits_{i=1}^{T}w^i$
- **D.** any of the $w^t$

**Correct answer:** C

---

## Shared context

The information below is common to Questions 6 to 10

Common data for questions 6 and 7

Kernel regression with a polynomial kernel of degree two is applied on a data set ${X, y}$. Let the weight vector be

$w = X[0.3, 1.6, 4.2, -0.5, 0.9]$

## Question 6 / 12  (1 mark) — Typed answer (numeric / short text)

Which data point plays the most important role in predicting the outcome for an unseen data point? Write the data point index as per matrix $X$ assuming indices start from 1.


**Correct answer:** 3

---

## Question 7 / 12  (1 mark) — Typed answer (numeric / short text)

What will be the prediction for the data point $[0, 0, 0, 0, 0]^T$?


**Correct answer:** 6.5

---

## Question 8 / 12  (1 mark) — Single choice

If $w^{\ast}$ be the solution to the optimization problem of the linear regression model, which of the following expression is always correct?

- **A.** $y^TX^Tw^{\ast} = 0$
- **B.** $(y-X^Tw^{\ast})^T(X^Tw^{\ast}) = 0$
- **C.** $(X^Tw^{\ast})(X^Tw^{\ast}) = 0$
- **D.** $y-X^Tw^{\ast} = 0$

**Correct answer:** B

---

## Question 9 / 12  (1 mark) — Single choice

The gradient descent with a constant learning rate of $\eta = 1$ for a convex function starts oscillating around the local minima. What should be the ideal response in this case?

- **A.** Increase the value of $\eta$
- **B.** Decrease the value of $\eta$

**Correct answer:** B

---

## Question 10 / 12  (1 mark) — Single choice

Is the following statement true or false?

Error in the linear regression model is assumed to have constant variance.

- **A.** True
- **B.** False

**Correct answer:** A

---

## Question 11 / 12  (1 mark) — Single choice

A student $P$ minimizes the SSE loss:

$$L(w) = \frac{1}{2}\sum_{i=1}^n \left(w^{\mathsf{T}}x_i - y_i\right)^2,$$

A student $Q$ minimizes the MSE loss:

$$L'(w) = \frac{1}{2n}\sum_{i=1}^n \left(w^{\mathsf{T}}x_i - y_i\right)^2,$$

Both use gradient descent with the same learning rate $\eta$ from the same $w_0$. Choose the correct option.

- **A.** They converge to different minimizers, because the losses differ.
- **B.** They converge to the same minimizer, but $Q$'s steps are $n$ times smaller.
- **C.** They converge to the same minimizer, and their iterates coincide at every step.
- **D.** They converge to the same minimizer, but $Q$'s steps are $n$ times larger.

**Correct answer:** B

---

## Question 12 / 12  (1 mark) — Multiple choice (select all that apply)

A dataset has $n = 3$ data points and $d = 2$ features. The two feature vectors are:

$$f_1 = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}, \qquad f_2 = \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix}.$$

For which label vectors $y$ is the linear model $f(x) = w^{\mathsf{T}}x$ guaranteed to achieve exactly zero training error?

- **A.** $y = [\,1,\ 2,\ 3\,]^{\mathsf{T}}$
- **B.** $y = [\,1,\ 2,\ 4\,]^{\mathsf{T}}$
- **C.** $y = [\,2,\ 1,\ 4\,]^{\mathsf{T}}$
- **D.** $y = [\,0,\ 0,\ 1\,]^{\mathsf{T}}$

**Correct answer:** A

---



# Week 5 - Programming Assignment

**Course:** Sep 2026 - MLT · **Section:** Week 5 · **Type:** Programming · **Questions:** 19

## Shared context

The information below is common to Questions 1 to 19
Link for Colab: https://drive.google.com/file/d/14WSkQAFKLqagcuhxmeMMHihRxNj7rObj/view?usp=sharing

## Question 1 / 19  (1 mark) — Typed answer (numeric / short text)

How many examples are there in the training dataset?


**Correct answer:** 404

---

## Question 2 / 19  (1 mark) — Typed answer (numeric / short text)

How many examples are there in the test dataset?


**Correct answer:** 102

---

## Question 3 / 19  (1 mark) — Typed answer (numeric / short text)

How many features are there in the dataset?


**Correct answer:** 13

---

## Question 4 / 19  (1 mark) — Typed answer (numeric / short text)

If the solution of optimization problem is obtained by setting the first derivative of loss function (squared loss) to zero, find the value of $w_0+w_1+...w_d$.


**Correct answer:** range: 20.4 – 20.6

---

## Question 5 / 19  (1 mark) — Typed answer (numeric / short text)

Find the average of the predictions made by the above model.


**Correct answer:** range: 22.2 – 22.4

---

## Question 6 / 19  (1 mark) — Typed answer (numeric / short text)

Find the loss for the training data points using the above model. Consider the loss to be defined as

$ \sqrt{\dfrac{1}{n}\sum\limits_{i=1}^{n} (y_i- \hat{y}_i)^2} $

Where $\hat{y}_i$ is the prediction for $i^{th}$ data point.


**Correct answer:** range: 4.3 – 4.7

---

## Question 7 / 19  (1 mark) — Typed answer (numeric / short text)

Find the loss for the test data points using the above model. Consider the loss to be defined as

$ \sqrt{\dfrac{1}{n}\sum\limits_{i=1}^{n} (y_i- \hat{y}_i)^2} $

Where $\hat{y}_i$ is the prediction for $i^{th}$ data point.


**Correct answer:** range: 5.2 – 5.5

---

## Question 8 / 19  (1 mark) — Typed answer (numeric / short text)

Find the weights using the gradient descent. Use a constant learning rate of $\eta = 10^{-10}$. Initialize the weight vector as zero vector and update the weights for 100 iterations. Enter the sum of all the weights.


**Correct answer:** range: 0.02 – 0.08

---

## Question 9 / 19  (1 mark) — Typed answer (numeric / short text)

Find the loss for the training data points if the model is learnt using the gradient descent as in question 8. Consider the loss to be defined as

$ \sqrt{\dfrac{1}{n}\sum\limits_{i=1}^{n} (y_i- \hat{y}_i)^2} $

Where $\hat{y}_i$ is the prediction for $i^{th}$ data point.


**Correct answer:** range: 11.0 – 11.3

---

## Question 10 / 19  (1 mark) — Typed answer (numeric / short text)

Find the loss for the test data points if the model is learnt using the gradient descent as in question 8. Consider the loss to be defined as

$ \sqrt{\dfrac{1}{n}\sum\limits_{i=1}^{n} (y_i- \hat{y}_i)^2} $

Where $\hat{y}_i$ is the prediction for $i^{th}$ data point.


**Correct answer:** range: 10.0 – 12.0

---

## Question 11 / 19  (1 mark) — Typed answer (numeric / short text)

Find the weights using the stochastic gradient descent. Use a constant learning rate of $\eta = 10^{-8}$. Initialize the weight vector as zero vector and update the weights for 1000 iterations. The final weight is the last updated weight. Do not take the avearge of weights updated in all the iterations. Enter the sum of all the weights.


**Correct answer:** range: 0.02 – 0.2

---

## Question 12 / 19  (1 mark) — Typed answer (numeric / short text)

Find the loss for the training data points if the model is learnt using the stochastic gradient descent as in question 11. Consider the loss to be defined as $ \sqrt{\dfrac{1}{n}\sum\limits_{i=1}^{n} (y_i- \hat{y}_i)^2} $ Where $\hat{y}_i$ is the prediction for $i^{th}$ data point.


**Correct answer:** range: 8.5 – 8.8

---

## Question 13 / 19  (1 mark) — Typed answer (numeric / short text)

Find the loss for the test data points if the model is learnt using the stochastic gradient descent as in question 11. Consider the loss to be defined as

$ \sqrt{\dfrac{1}{n}\sum\limits_{i=1}^{n} (y_i- \hat{y}_i)^2} $

Where $\hat{y}_i$ is the prediction for $i^{th}$ data point.


**Correct answer:** range: 8.2 – 8.5

---

## Question 14 / 19  (1 mark) — Typed answer (numeric / short text)

Plot the scatter plot between feature and the labels. Enter your answer as 0.


**Correct answer:** 0

---

## Question 15 / 19  (1 mark) — Typed answer (numeric / short text)

How many examples are there in the training dataset?


**Correct answer:** 400

---

## Question 16 / 19  (1 mark) — Typed answer (numeric / short text)

Our task is to apply the kernel regression with polynomial kernel of degree 3. We know that weight vector can be written as $w = \phi(\mathbb{x})\alpha let us call the vector \alpha as coefficient vector. Find the sum of elements in the coefficient vector.$


**Correct answer:** range: -0.1 – 0

---

## Question 17 / 19  (1 mark) — Typed answer (numeric / short text)

Find the sum of the predictions made by the kernel regression model of degree 3.


**Correct answer:** range: -26.0 – -24.0

---

## Question 18 / 19  (1 mark) — Typed answer (numeric / short text)

Find the loss for the training data points. Consider the loss to be defined as

$ \sqrt{\dfrac{1}{n}\sum\limits_{i=1}^{n} (y_i- \hat{y}_i)^2} $

Where $\hat{y}_i$ is the prediction for $i^{th}$ data point.


**Correct answer:** range: 0 – 2

---

## Question 19 / 19  (1 mark) — Typed answer (numeric / short text)

Find the loss for the test data points. Consider the loss to be defined as

$ \sqrt{\dfrac{1}{n}\sum\limits_{i=1}^{n} (y_i- \hat{y}_i)^2} $

Where $\hat{y}_i$ is the prediction for $i^{th}$ data point.


**Correct answer:** range: 0 – 2

---
