---
title: final_answers
tags: [MIT-18.06, 线性代数, 考试]
category: MIT 18.06 线性代数
status: done
created: 2026-06-25
type: exam
---
![image 1](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile1.png>)

(d) If the vector b is the sum of the four columns of A, write down the complete solution to

Ax = b.

Answer:

⎡ ⎡ ⎡ 1 −2 3

x = 1 ⎢ ⎢ + x2 1 ⎢ ⎢ + x4 −2 ⎢ ⎢ 1 1 ⎣ 00 ⎣ 01 ⎣

- 2. (11 points) This problem finds the curve y = C + D 2t which gives the best least squares fit to the points (t,y) = (0, 6), (1, 4), (2, 0).


- (a) Write down the 3 equations that would be satisfied if the curve went through all 3 points. Answer:

- C + 1D = 6
- C + 2D = 4 C + 4D = 0


- (b) Find the coefficients C and D of the best curve y = C + D2t . Answer:

⎡ ⎦ 1 1 ⎦

AT A = 1 1 1 1 2 ⎣ ⎢ = 3 7

1 2 4 7 21 1 4

⎡ ⎦ 6 ⎦

- 1 1 1 10

AT b = 4 ⎣ ⎢ =

- 1 2 4 14 0


Solve AT Axˆ = AT b :

⎤ ⎥⎤ ⎥ ⎤ ⎥ ⎤ ⎥ ⎤ ⎥⎤ ⎥ ⎤ ⎥ 3 7 C 10 C 1 21 10 8

= gives = −7

= . 7 21 D 14 D 14 −7 3 14 −2

- (c) What values should y have at times t = 0, 1, 2 so that the best curve is y = 0?


![image 2](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile2.png>)

# Answer: The projection is p = (0, 0, 0) if AT b = 0. In this case, b = values of y = c(2, −3, 1).

- 3. (11 points) Suppose Avi = bi for the vectors v1,... ,vn and b1,...,bn in Rn . Put the v’s into the columns of V and put the b’s into the columns of B.


- (a) Write those equations Avi = bi in matrix form. What condition on which vectors allows A to be determined uniquely? Assuming this condition, find A from V and B. Answer: A [v1 ··· vn] = [b1 ··· bn] or AV = B. Then A = BV −1 if the v s are independent.
- (b) Describe the column space of that matrix A in terms of the given vectors. Answer: The column space of A consists of all linear combinations of b1, ··· , bn.
- (c) What additional condition on which vectors makes A an invertible matrix? Assuming this, find A−1 from V and B.


# Answer: If the b s are independent, then B is invertible and A−1 = V B−1 .

- 4. (11 points)


- (a) Suppose xk is the fraction of MIT students who prefer calculus to linear algebra at year k. The remaining fraction yk = 1 − xk prefers linear algebra.

At year k + 1, 1/5 of those who prefer calculus change their mind (possibly after taking 18.03). Also at year k + 1, 1/10 of those who prefer linear algebra change their mind (possibly because of this exam).

xk+1 xk 1 Create the matrix A to give = A and find the limit of Ak as k .

yk+1 yk 0

Answer:

A = ⎤

.8 .2

.1

.9 ⎥ .

⎤

- 1/3

The eigenvector with = 1 is ⎥ .

- 2/3 ⎤ ⎥


1 This is the steady state starting from . 0

- 2 of all students prefer linear algebra! I agree.
- 3


- (b) Solve these differential equations, starting from x(0) = 1, y(0) = 0 :


![image 3](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile3.png>)

dx dt

![image 4](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile4.png>)

= 3x − 4y

dy dt

![image 5](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile5.png>)

= 2x − 3y .

Answer:

A = ⎤ ⎥ 3 2

−4 −3

.

has eigenvalues 1 = 1 and 2 = −1 with eigenvectors x1 = (2, 1) and x2 = (1, 1). The initial vector (x(0), y(0)) = (1, 0) is x1 − x2. So the solution is (x(t), y(t)) = et(2, 1) + e−t(1, 1).

- x(0) x(t)

(c) For what initial conditions does the solution to this differential equation

- y(0) y(t)


lie on a single straight line in R2 for all t?

Answer:

If the initial conditions are a multiple of either eigenvector (2, 1) or (1, 1), the solution is at all times a multiple of that eigenvector.

- 5. (11 points)


- (a) Consider a 120 rotation around the axis x = y = z. Show that the vector i = (1, 0, 0) is rotated to the vector j = (0, 1, 0). (Similarly j is rotated to k = (0, 0, 1) and k is rotated to i.) How is j − i related to the vector (1, 1, 1) along the axis?

Answer:

⎡ −1

j − i = 1 0 ⎣

⎡ 1

is orthogonal to the axis vector 1 ⎣ . 1 So are k − j and i − k. By symmetry the rotation takes i to j, j to k, k to i.

- (b) Find the matrix A that produces this rotation (so Av is the rotation of v). Explain why A3 = I. What are the eigenvalues of A? Answer:

A3 = I because this is three 120 rotations (so 360 ). The eigenvalues satisfy 3 = 1 so = 1, e2 i/3, e−2 i/3 = e4 i/3 .

- (c) If a 3 by 3 matrix P projects every vector onto the plane x+2y+z = 0, find three eigenvalues and three independent eigenvectors of P. No need to compute P .


# Answer: The plane is perpendicular to the vector (1, 2, 1). This is an eigenvector of P with = 0. The vectors (−2, 1, 0) and (1, −1, 1) are eigenvectors with = 0.

- 6. (11 points) This problem is about the matrix


⎡ 1 2

A = 2 4 ⎣ . 3 6

(a) Find the eigenvalues of AT A and also of AAT . For both matrices find a complete set of

orthonormal eigenvectors.

Answer:

⎡ ⎣ = ⎤

2 4 6

3 6 ⎥ 1

AT A = ⎤

14 28 28 56 ⎥

2 4

- 1
- 2


- 2
- 3


⎤

⎥

⎤ ⎥ −2 has 1 = 70 and 2 = 0 with eigenvectors x1 =

1

1

1

and x2 =

.

![image 6](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile6.png>)

![image 7](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile7.png>)

5 2

5 1

![image 8](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile8.png>)

![image 9](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile9.png>)

⎡ ⎡ 1 2 ⎤ ⎥ 5 10 15

- 1 2 3

AAT = 2 4 ⎣ = 10 20 30 ⎣ has 1 = 70, 2 = 0, 3 = 0 with

- 2 4 6


3 6 15 30 45

⎡ ⎡ ⎡ 1 −2 3

1 1 1 x1 = 2 ⎣ and x2 = 1 ⎣ and x3 = 6 ⎣ .

![image 10](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile10.png>)

![image 11](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile11.png>)

![image 12](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile12.png>)

![image 13](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile13.png>)

![image 14](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile14.png>)

![image 15](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile15.png>)

14 3 5 0 70 −5

- (b) If you apply the Gram-Schmidt process (orthonormalization) to the columns of this matrix A, what is the resulting output?


Answer: Gram-Schmidt will find the unit vector

⎡ 1

1 q1 =

- 2
- 3 ⎣ .


![image 16](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile16.png>)

![image 17](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile17.png>)

14 But the construction of q2 fails because column 2 = 2 (column 1).

- (c) If A is any m by n matrix with m > n, tell me why AAT cannot be positive definite. Is AT A always positive definite? (If not, what is the test on A?)


Answer AAT is m by m but its rank is not greater than n (all columns of AAT are combinations of columns of A). Since n < m, AAT is singular. AT A is positive definite if A has full colum rank n. (Not always true, A can even be a zero matrix.)

- 7. (11 points) This problem is to find the determinants of


A =

⎡ ⎡ ⎡ 1 1 1 1 0 1 1 1 x 1 1 1

1 1

1 1

1 1

1 0

1 1

1 1

1 1

1 0

1 1

1 1

1 1

1 0

⎢ ⎣ B =

⎢ ⎣ C =

⎢ 1 1 0 0 1 1 0 0 1 1 0 0 ⎣

- (a) Find det A and give a reason.

Answer: det A = 0 because two rows are equal.

- (b) Find the cofactor C11 and then find det B. This is the volume of what region in R4? Answer: The cofactor C11 = −1. Then det B = det A − C11 = 1. This is the volume of a box in R4 with edges = rows of B.
- (c) Find det C for any value of x. You could use linearity in row 1. Answer: det C = xC11 + det B = −x + 1. Check this answer (zero), for x = 1 when C = A.


- 8. (11 points)


- (a) When A is similar to B = M −1AM, prove this statement: If Ak 0 when k , then also Bk 0.

Answer: A and B have the same eigenvalues. If Ak 0 then all | | < 1. Therefore Bk 0.

- (b) Suppose S is a fixed invertible 3 by 3 matrix. This question is about all the matrices A that are diagonalized by S, so that S−1AS is diagonal. Show that these matrices A form a subspace of 3 by 3 matrix space. (Test the requirements for a subspace.) Answer: If A1 and A2 are in the space, they are diagonalized by S. Then S−1(cA1 + dA2)S is diagonal + diagonal = diagonal.
- (c) Give a basis for the space of 3 by 3 diagonal matrices. Find a basis for the space in part (b)


— all the matrices A that are diagonalized by S.

Answer: A basis for the diagonal matrices is

⎡ ⎡ ⎡ 1 0 0

D1 = 0 0 ⎣ D2 = 1 0 ⎣ D3 = 0 1 ⎣

Then SD1S−1, SD2S−1, SD3S−1 are all diagonalized by S: a basis for the subspace.

![image 18](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile18.png>)

- (b) Compute the matrix AT A. What is its rank? What is its nullspace?

Answer:

⎡ 3 −1 −1 −1

AT A = −−11 −13 −1 3 − −11 ⎢ ⎣ −1 −1 −1 3 has rank 3 like A. The nullspace is the line through (1, 1, 1, 1).

- (c) Suppose v1 = 1 and v4 = 0. If each edge contains a unit resistor, the currents (w1,w2,w3,w4,w5,w6) on the 6 edges will be w = −Av by Ohm’s Law. Then Kirchhoff’s Current Law (flow in = flow out at every node) gives AT w = 0 which means AT Av = 0. Solve AT Av = 0 for the unknown voltages v2 and v3. Find all 6 currents w1 to w6. How much current enters node 4?


Answer: Note: As stated there is no solution (my apologies!). All solutions to AT Av = 0 are multiples of (1, 1, 1, 1) which rules out v1 = 1 and v4 = 0. Intended problem: I meant to solve the reduced equations using KCL only at nodes 2 and 3. In fact symmetry gives v2 = v3 = 12 . Then the currents are w1 = w2 = w5 = w6 = 21 around the sides and w3 = 1 and w4 = 0 (symmetry). So w3 + w5 + w6 = 21 is the total current into node 4.

![image 19](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile19.png>)

![image 20](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile20.png>)

![image 21](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile21.png>)

![image 22](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile22.png>)

![image 23](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile23.png>)

![image 24](<45790724487e46dcc02f55d0fc092ab7_MIT18_06S10_Final_Answers_images/imageFile24.png>)

MIT OpenCourseWare http://ocw.mit.edu

18.06 Linear Algebra

Spring 2010

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

