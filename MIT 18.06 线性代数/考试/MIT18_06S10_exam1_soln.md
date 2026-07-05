---
title: exam1_soln
tags: [MIT-18.06, 线性代数, 考试]
category: MIT 18.06 线性代数
status: done
created: 2026-06-25
type: exam
---
# 18.06 Quiz 1 March 1, 2010 Professor Strang

Your PRINTED name is: 1. Your recitation number or instructor is 2.

- 3.
- 4.


- 1. Forward elimination changes Ax = b to a row reduced Rx = d: the complete solution is


⎡ 4 ⎤ ⎡ 2 ⎤ ⎡ 5 ⎤ x = ⎢

+ c1 ⎢ ⎣

+ c2 ⎢ ⎣

⎥ ⎦

⎥ ⎦

⎥ ⎦

0 1 0 0 0 1

⎣

- (a) (14 points) What is the 3 by 3 reduced row echelon matrix R and what is d? Solution: First, since R is in reduced row echelon form, we must have

The other two vectors provide special solutions for R, showing that R has rank 1: again, since it is in reduced row echelon form, the bottom two rows must be all 0, and

|⎡ ⎤<br><br>R = ⎢ ⎣<br><br>1 0<br><br>−2 0<br><br>−5<br><br>0 ⎥ 0 0 0 ⎦|
|---|


T

the top row is 1 −2 −5 , i.e. .

- (b) (10 points) If the process of elimination subtracted 3 times row 1 from row 2 and then 5 times row 1 from row 3, what matrix connects R and d to the original A and b? Use this matrix to find A and b.


|T<br><br>d = 4 0 0|
|---|


Solution: The matrix connecting R and d to the original A and b is ⎡ ⎤ ⎡ ⎤

|⎤<br><br>⎥ ⎦<br><br>⎡<br><br>⎢ ⎣<br><br>1 0 0 −3 1 0 −5 0 1|
|---|


1 0 0 1 0 0

· ⎢ ⎣

E = E31E21 = 0 1 0 −3 1 0 −5 0 1 0 0 1

=

⎢ ⎣

⎥ ⎦

⎥ ⎦

That is, R = EA and Eb = d. Thus, A = E−1R and b = E−1d, giving

1

⎡ 1 0 0 ⎤ ⎡ 1 −2 −5 ⎤ A = 3 1 0 · 0 0 0 =

|⎡ ⎤<br><br>⎢ ⎣<br><br>1 −2 3 −6<br><br>−5<br><br>−15 ⎥ 5 −10 −25 ⎦|
|---|


⎢ ⎣

⎥ 5 0 1 0 0 0 ⎦

⎥ ⎦

⎢ ⎣

⎡ 1 0 0 ⎤ ⎡ 4 ⎤

|⎡ ⎤<br><br>⎢ ⎣<br><br>4<br><br>12 ⎥ 20 ⎦|
|---|


· ⎢ ⎣

b = 3 1 0 0 =

⎢ ⎣

⎥ ⎦

⎥ ⎦

5 0 1 0

- 2. Suppose A is the matrix ⎡ 0 1 2 2 ⎤


A = 0 3 8 7 . 0 0 4 2

⎢ ⎣

⎥ ⎦

- (a) (16 points) Find all special solutions to Ax = 0 and describe in words the whole nullspace of A. Solution: First, by row reduction

⎡ 0 1 2 2 ⎤ ⎡ 0 1 2 2 ⎤ ⎡ 0 1 0 1 ⎤ ⎡ 0 1 0 1 ⎤ ⎢ 1 ⎣

⎥ ⎦

→ ⎢ ⎣

⎥ ⎦

→ ⎢ ⎣

⎥ ⎦

→ ⎢ ⎣

⎥ ⎦

0 3 8 7 0 0 2 1 0 0 2 1 0 0 1 2 0 0 4 2 0 0 4 2 0 0 0 0 0 0 0 0

so the special solutions are

|⎤<br><br>⎥ ⎦<br><br>0 −1 −1 2 1<br><br>⎡<br><br>⎥ ⎦<br><br>, s2 =<br><br>⎢ ⎣<br><br>1 ⎤ 0 0 0<br><br>⎡<br><br>s1 =<br><br>⎢ ⎣|
|---|


Thus, N(A) is a plane in R4 given by all linear combinations of the special solutions.

- (b) (10 points) Describe the column space of this particular matrix A. “All combinations of the four columns” is not a sufficient answer. Solution: C(A) is a plane in R3 given by all combinations of the pivot columns, namely


|⎤<br><br>⎥ ⎦<br><br>⎡<br><br>⎢ ⎣<br><br>⎤<br><br>⎥ ⎦<br><br>⎡<br><br>⎢ ⎣<br><br>1 2 c1 3 + c2 8 0 4|
|---|


- (c) (10 points) What is the reduced row echelon form R∗ = rref(B) when B is the 6 by


8 block matrix ⎡ A A ⎤ B = ⎦ using the same A?

⎣

A A Solution: Note that B immediately reduces to

⎡ A A ⎤ B = ⎣ 0 0 ⎦

We reduced A above: the row reduced echelon form of of B is thus

|⎤<br><br>⎥ ⎦<br><br>⎡<br><br>⎢ ⎣<br><br>0 1 0 1 B = 1<br><br>rref(A) rref(A)<br><br>⎦ ,rref(A) = 0 0 1 2<br><br>⎤<br><br>0 0<br><br>0 0 0 0<br><br>⎡ ⎣|
|---|


- 3. (16 points) Circle the words that correctly complete the following sentence:


- (a) Suppose a 3 by 5 matrix A has rank r = 3. Then the equation Ax = b ( always / sometimes but not always ) has ( a unique solution / many solutions / no solution ). Solution: the equation Ax = b

|always|
|---|


has

|many solutions|
|---|


.

- (b) What is the column space of A? Describe the nullspace of A.


|The column space is a 3-dimensional space inside a 3-dimensional space|
|---|


, i.e. it contains all the vectors, and

Solution:

|the nullspace has dimension 5 − 3 = 2 > 0 inside R5 .|
|---|


- 4. Suppose that A is the matrix ⎡ 2 1 ⎤


A = ⎢ 6 5 . ⎣

⎥ 2 4 ⎦

- (a) (10 points) Explain in words how knowing all solutions to Ax = b decides if a given vector b is in the column space of A. Solution: The column space of A contains all linear combinations of the columns of A, which are precisely vectors of the form Ax for an arbitrary vector x. Thus,

|Ax = b has a solution if and only if b is in the column space of A|
|---|


. ⎡ 8 ⎤

⎢ ⎣

⎥ ⎦

- (b) (14 points) Is the vector b = 28 in the column space of A? 14


|Yes|
|---|


Solution:

. Reducing the matrix combining A and b gives ⎡ ⎤ ⎡ ⎤ ⎡ ⎤

2 1 8

2 1 8

2 1 8

→ ⎢ ⎣

→ ⎢ ⎣

⎢ ⎣

⎥ ⎦

⎥ ⎦

⎥ ⎦

6 5 28 0 2 4 0 2 4 2 4 14 0 3 6 0 0 0

⎡ ⎤ ⎣

3 Thus, x = ⎦ is a solution to Ax = b, and b is in the column space of A.

2

MIT OpenCourseWare http://ocw.mit.edu

18.06 Linear Algebra

Spring 2010

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

