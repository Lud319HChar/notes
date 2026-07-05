---
title: exam3
tags: [MIT-18.06, 线性代数, 考试]
category: MIT 18.06 线性代数
status: done
created: 2026-06-25
type: exam
---
# 18.06 Quiz 3 May 8, 2010 Professor Strang

Your PRINTED name is: 1. Your recitation number is 2.

3.

- 1. (40 points) Suppose u is a unit vector in Rn , so uT u = 1. This problem is about the n by n symmetric matrix H = I − 2uu T .


- (a) Show directly that H2 = I. Since H = HT , we now know that H is not only

symmetric but also .

- (b) One eigenvector of H is u itself. Find the corresponding eigenvalue.
- (c) If v is any vector perpendicular to u, show that v is an eigenvector of H and find the eigenvalue. With all these eigenvectors v, that eigenvalue must be repeated how many times? Is H diagonalizable? Why or why not?
- (d) Find the diagonal entries H11 and Hii in terms of u1,...,un. Add up H11 + ... + Hnn and separately add up the eigenvalues of H.


1

- 2. (30 points) Suppose A is a positive definite symmetric n by n matrix.


- (a) How do you know that A−1 is also positive definite? (We know A−1 is symmetric. I just had an e-mail from the International Monetary Fund with this question.)
- (b) Suppose Q is any orthogonal n by n matrix. How do you know that QAQT = QAQ−1 is positive definite? Write down which test you are using.
- (c) Show that the block matrix


⎡ ⎢ A A ⎤ ⎣

⎥ B = ⎦

A A is positive semidefinite. How do you know B is not positive definite?

- 3. (30 points) This question is about the matrix ⎡ ⎤


0 −1 A =

⎢ ⎣

⎥ 4 0 ⎦

.

- (a) Find its eigenvalues and eigenvectors. ⎡ ⎤

Write the vector u(0) =

⎢ ⎣

2 ⎥

⎦ as a combination of those eigenvectors. 0

du

- (b) Solve the equation = Au starting with the same vector u(0) at time t = 0. dt

In other words: the solution u(t) is what combination of the eigenvectors of A?

- (c) Find the 3 matrices in the Singular Value Decomposition A = U Σ V T in two steps.


- –First, compute V and Σ using the matrix AT A.
- –Second, find the (orthonormal) columns of U.


MIT OpenCourseWare http://ocw.mit.edu

18.06 Linear Algebra

Spring 2010

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

