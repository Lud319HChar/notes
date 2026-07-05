---
title: ZoomNotes
tags: [MIT-18.06, 线性代数, 辅助材料]
category: MIT 18.06 线性代数
status: done
created: 2026-06-25
type: auxiliary
---
## ZOOMNOTES FOR LINEAR ALGEBRA

###### GILBERT STRANG

Massachusetts Institute of Technology

WELLESLEY -CAMBRIDGE PRESS Box 812060 Wellesley MA 02482

###### ZoomNotes for Linear Algebra Copyright ©2021 by Gilbert Strang ISBN 978-1-7331466-4-7

LATEX typesetting by Ashley C. Fernandes Printed in the United States of America 9 8 7 6 5 4 3 2 1

###### Texts from Wellesley-Cambridge Press

Linear Algebra for Everyone, 2020, Gilbert Strang ISBN 978-1-7331466-3-0 Linear Algebra and Learning from Data, 2019, Gilbert Strang ISBN 978-0-6921963-8-0 Introduction to Linear Algebra, 5th Ed., 2016, Gilbert Strang ISBN 978-0-9802327-7-6 Computational Science and Engineering, Gilbert Strang ISBN 978-0-9614088-1-7 Differential Equations and Linear Algebra, Gilbert Strang ISBN 978-0-9802327-9-0 Wavelets and Filter Banks, Gilbert Strang and Truong Nguyen ISBN 978-0-9614088-7-9 Introduction to Applied Mathematics, Gilbert Strang ISBN 978-0-9614088-0-0 Calculus Third Edition, Gilbert Strang ISBN 978-0-9802327-5-2 Algorithms for Global Positioning, Kai Borre & Gilbert Strang ISBN 978-0-9802327-3-8 Essays in Linear Algebra, Gilbert Strang ISBN 978-0-9802327-6-9 An Analysis of the Finite Element Method, 2008 edition, Gilbert Strang and George Fix

ISBN 978-0-9802327-0-7

###### Wellesley - Cambridge Press

Box 812060, Wellesley MA 02482 USA

www.wellesleycambridge.com

![image 1](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile1.png>)

![image 2](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile2.png>)

![image 3](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile3.png>)

![image 4](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile4.png>)

Gilbert Strang’s page : math.mit.edu/∼gs For orders : math.mit.edu/weborder.php Outside US/Canada : www.cambridge.org Select books, India : www.wellesleypublishers.com

The textbook websites are math.mit.edu/linearalgebra and math.mit.edu/everyone. Those sites link to 18.06 course materials and video lectures on YouTube and OCW. Solution Manuals can be printed from those sites and math.mit.edu/learningfromdata. Linear Algebra is included in MIT’s OpenCourseWare site ocw.mit.edu/courses. This provides video lectures of the full linear algebra courses 18.06 and 18.06 SC and 18.065.

##### ZoomNotes for Linear Algebra: Gilbert Strang

Preface 1 Textbooks, ZoomNotes, and Video Lectures 2 Three Great Factorizations: LU and QR and SVD 3

- Part 1: Basic Ideas of Linear Algebra 5
- Part 2: Solving Linear Equations Ax = b : A is n by n 14
- Part 3: Vector Spaces and Subspaces, Basis and Dimension 21
- Part 4: Orthogonal Matrices and Least Squares 30
- Part 5: Determinant of a Square Matrix 35
- Part 6: Eigenvalues and Eigenvectors: Ax = λx and Anx = λnx 40
- Part 7: Singular Values and Vectors: Av =σu and A=UΣV T 46
- Part 8: Linear Transformations and Their Matrices 54
- Part 9: Complex Numbers and the Fourier Matrix 59
- Part 10: Learning from Data: Minimize Loss by Gradient Descent 65
- Part 11: Basic Statistics : Mean, Variance, Covariance 72


iii

### Preface

The title “ZoomNotes” indicates that these pages were created in 2020 and 2021. But they are not limited to online lectures. I hope these notes will help instructors and students to see linear algebra in an organized way, from vectors to matrices to subspaces to bases. “Linear independence” is a crucial idea for this subject, so it comes early—for vectors of integers.

I hope that faculty who are planning a linear algebra course and students who are reading for themselves will see these notes.

A happy part of linear algebra is the wonderful variety of matrices—diagonal, triangular, symmetric, orthogonal, and many more. The organizing principles have become matrix factorizations like A = LU (lower triangular times upper triangular). The idea of elimination—to simplify the equations Ax = b by introducing zeros in the matrix—appears early as it must. Please don’t spend forever on those computations. Linear algebra has so many more good ideas. The reader may know my video lectures on OpenCourseWare : Math 18.06 is on ocw.mit.edu and

on Youtube/mitocw. I am so grateful that those have been helpful. Now I have realized that

lecture notes can help in a different way. You will quickly gain a picture of the whole coursethe structure of the subject, the key topics in a natural order, the connecting ideas that make linear algebra so beautiful. This structure is the basis of two textbooks from Wellesley-Cambridge Press :

###### Introduction to Linear Algebra Linear Algebra for Everyone

I don’t try to teach every topic in those books. I do try to reach eigenvalues and singular values! A basis of eigenvectors for square matrices—and of singular vectors for all matrices—takes you to the heart of a matrix in a way that elimination cannot do.

The last chapters of these notes extend to a third book and a second math course 18.065 with videos on OpenCourseWare:

###### Linear Algebra and Learning from Data (Wellesley-Cambridge Press 2019)

This is “Deep Learning” and it is not entirely linear. It creates a learning function F(x,v) from training data v (like images of handwritten numbers) and matrix weights x. The piecewise linear “ReLU function” plays a mysterious but crucial part in F. Then F(x,vnew) can come close to new data that the system has never seen.

The learning function F(x,v) grows out of linear algebra and optimization and statistics and high performance computing. Our aim is to understand (in part) why it succeeds.

Above all, I hope these ZoomNotes help you to teach linear algebra and learn linear algebra. This subject is used in so many valuable ways. And it rests on ideas that everyone can understand.

###### Thank you. Gilbert Strang

### Textbooks, ZoomNotes, and Video Lectures

Introduction to Linear Algebra, 5th Ed. (2016) Linear Algebra and Learning from Data (2019) Linear Algebra for Everyone (2020) Differential Equations and Linear Algebra (2014) ZoomNotes for Linear Algebra (2021)

math.mit.edu/linearalgebra math.mit.edu/learningfromdata math.mit.edu/everyone math.mit.edu/dela

Video Lectures OpenCourseWare ocw.mit.edu/courses youtube/mitocw Math 18.06 and 18.06SC Linear Algebra at MIT (added to 18.06) A 2020 Vision of Linear Algebra Math 18.065 Linear Algebra and Learning from Data Math 18.085 and 18.086 Computational Science and Engineering Strang and Moler Differential Equations and Linear Algebra Interview with Lex Fridman https://www.youtube.com/watch?v=lEZPfmGCEk0

![image 5](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile5.png>)

Wellesley - Cambridge Press

Gilbert Strang’s page : math.mit.edu/∼gs

![image 6](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile6.png>)

![image 7](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile7.png>)

Box 812060, Wellesley MA 02482 USA

www.wellesleycambridge.com

![image 8](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile8.png>)

###### Outside US/Canada : www.cambridge.org Orders : math.mit.edu/weborder.php Select books, India : www.wellesleypublishers.com

![image 9](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile9.png>)

### Three Great Factorizations : LU,QR, SVD

Orthogonal matrix QTQ = I Square QQT = I

Triangular matrix Rij = 0 for i > j Rjj = 0 on diagonal

⎡ ⎢ ⎣ q1 q2 · · · qn

Q =

Orthogonal basis

⎤ ⎥ ⎦

⎡ ⎢ ⎣

R =

r11 r12 · r1n r22 · r2n

· · rnn

Triangular basis

⎤ ⎥ ⎦

- 1. A = LU = (lower triangular) (upper triangular): Elimination
- 2. A = QR = (orthogonal) (upper triangular): Gram-Schmidt
- 3. A = UΣV T = (orthogonal)(diagonal)(orthogonal): Singular values Chapters 2, 4, 7


###### row space

of A

U and R and V input basis

###### column space

###### of A

L and Q and U output basis

# Part 1 Basic Ideas of Linear Algebra

- 1.1 Linear Combinations of Vectors
- 1.2 Dot Products v · w and Lengths ||v|| and Angles θ
- 1.3 Matrices Multiplying Vectors
- 1.4 Column Space and Row Space of A
- 1.5 Dependent and Independent Columns
- 1.6 Matrix-Matrix Multiplication AB
- 1.7 Factoring A into CR : Column rank = r = Row rank
- 1.8 Rank one matrices A = (1 column) times (1 row)


### Part 1: Basic Ideas of Linear Algebra

###### 1.1 Linear Combinations of Vectors

⎡ ⎣

⎤ ⎦ has 3 components v1,v2,v3 as in v =

⎡ ⎣

⎤ ⎦

v1 v2 v3

2 4 1

A 3-dimensional vector v =

v gives a point in 3-dimensional space R3. Think of an arrow from (0,0,0) to (2,4,1). We add vectors v + w. We multiply them by numbers like c = 4 and d = 0 (called scalars)

⎡ ⎣

⎤ ⎦+

⎡ ⎣

⎤ ⎦=

⎡ ⎣

⎤ ⎦ 4

⎡ ⎣

⎤ ⎦=

⎡ ⎣

⎤ ⎦ 0

⎡ ⎣

⎤ ⎦=

⎡ ⎣

⎤ ⎦= zero vector

- 3
- 4
- 5


2 0

5 4 3

- 3
- 4
- 5


12 16 20

2 0

0 0 0

−2

−2

Linear combinations 2v − 3w and cv + dw and w − 2z + u

⎡ ⎣

⎤ ⎦ − 3

⎡ ⎣

⎤ ⎦ =

⎡ ⎣

⎤ ⎦ 1

⎡ ⎣

⎤ ⎦ − 2

⎡ ⎣

⎤ ⎦ + 1

⎡ ⎣

⎤ ⎦ =

⎡ ⎣

⎤ ⎦

- 3
- 4
- 5


- 1
- 2
- 3


3 2 1

- 1
- 2
- 3


- 4
- 5
- 6


- 7
- 8
- 9


0 0 0

###### 2

![image 10](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile10.png>)

![image 11](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile11.png>)

![image 12](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile12.png>)

Allow every c, d or all c, d, e All combinations of v and w usually (!) fill a plane in R3

![image 13](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile13.png>)

![image 14](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile14.png>)

![image 15](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile15.png>)

⎤ ⎦+ d

⎡ ⎣

⎤ ⎦ fill a plane All c

⎡ ⎣

⎤ ⎦ + d

⎡ ⎣

⎤ ⎦ + e

⎡ ⎣

⎤ ⎦ fill 3D space R3

⎡ ⎣

- 1
- 2
- 3


- 1
- 2
- 3


- 3
- 4
- 5


1 0 0

- 3
- 4
- 5


All c

Sometimes a combination gives the zero vector. Then the vectors are dependent.

⎡ ⎣

⎤ ⎦+ d

⎡ ⎣

⎤ ⎦ only fill a line.They are all multiples of

⎡ ⎣

⎤ ⎦.This includes

⎡ ⎣

⎤ ⎦

- 3
- 4
- 5


6 8

- 3
- 4
- 5


- −3
- −4
- −5


All c

10

⎤ ⎦.

⎡ ⎣

⎤ ⎦ −

⎡ ⎣

⎤ ⎦ only fill a plane and not 3D space.

⎡ ⎣

⎤ ⎦ is 2

⎡ ⎣

⎤ ⎦+ e

⎡ ⎣

⎤ ⎦+ d

⎡ ⎣

- 1
- 2
- 3


- 4
- 5
- 6


- 7
- 8
- 9


- 7
- 8
- 9


- 4
- 5
- 6


- 1
- 2
- 3


All c

That third vector is nothing new.

###### 5

###### 1.2 Dot Products v · w and Lengths ||v|| and Angles θ

⎡ ⎣

Dotproductv ·w =

⎤

⎡ ⎣

- 3
- 4
- 5


⎦ ·

⎤ ⎦ =

- 3 × 2
- 4 × 0
- 5 × 1 add


2

- 0
- 1


= 11

![image 16](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile16.png>)

![image 17](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile17.png>)

v ·w = w ·v

![image 18](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile18.png>)

![image 19](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile19.png>)

![image 20](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile20.png>)

![image 21](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile21.png>)

![image 22](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile22.png>)

- a
- b · d c = ac + bd


- 3
- 4


Length squared of v=

is ||v||2 = 32 + 42 = 9 + 16. This is Pythagoras c2 = a2 + b2

⎡ ⎣

⎤ ⎦·

⎡ ⎣

⎤ ⎦= 9 + 16 + 25 (Pythagoras in 3D)

- 3
- 4
- 5


- 3
- 4
- 5


Length squared of v is ||v||2 = v · v =

Length squared of v + w is (v + w) · (v + w) = v · v + v · w + w · v + w · w ||v + w||2 = ||v||2 + ||w||2 + 2v · w ||v + w|| ≤ ||v|| + ||w||

![image 23](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile23.png>)

![image 24](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile24.png>)

![image 25](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile25.png>)

![image 26](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile26.png>)

![image 27](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile27.png>)

![image 28](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile28.png>)

![image 29](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile29.png>)

![image 30](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile30.png>)

![image 31](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile31.png>)

![image 32](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile32.png>)

![image 33](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile33.png>)

![image 34](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile34.png>)

⎡ ⎣

⎤ ⎦ w =

⎡ ⎣

⎤ ⎦ v + w =

⎡ ⎣

⎤ ⎦

Length squared of v + w is 42 + 42 + 42

- 3
- 4
- 5


1 0

4 4 4

48 is 50 + 2 + 2 v · w

v =

−1

Triangle has edges v,w,v − w w ||v − w||2 = ||v||2 + ||w||2 − 2v · w v − w

v

![image 35](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile35.png>)

![image 36](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile36.png>)

![image 37](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile37.png>)

The dot product v · w reveals the angle θ between v and w | cos θ| ≤ 1 is one way to see the Schwarz inequality

![image 38](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile38.png>)

![image 39](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile39.png>)

v · w = ||v||||w||cosθ |v · w| ≤ ||v||||w||

![image 40](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile40.png>)

![image 41](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile41.png>)

![image 42](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile42.png>)

⎡ ⎣

⎤ ⎦ and w=

⎤ ⎦ is θ = 90◦

⎡ ⎣

2 2

−1 2 2

![image 43](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile43.png>)

![image 44](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile44.png>)

![image 45](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile45.png>)

###### v · w = 0 : Perpendicular

The angle between v=

![image 46](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile46.png>)

![image 47](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile47.png>)

because

![image 48](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile48.png>)

−1

is θ =45◦ because v · w=1 and ||v||||w||=√2.

1 0

1 1

The angle between v=

and w=

![image 49](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile49.png>)

###### 1.3 Matrices Multiplying Vectors

There is a row way to multiply Ax and also a column way to compute the vector Ax

![image 50](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile50.png>)

![image 51](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile51.png>)

![image 52](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile52.png>)

Row way = Dot product of vector x with each row of A

![image 53](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile53.png>)

![image 54](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile54.png>)

![image 55](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile55.png>)

Ax =

- 2 5
- 3 7


v1 v2

=

- 2v1 + 5v2
- 3v1 + 7v2


- 2 5
- 3 7


1 1

=

7 10

![image 56](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile56.png>)

![image 57](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile57.png>)

![image 58](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile58.png>)

###### Column way = Ax is a combination of the columns of A

![image 59](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile59.png>)

![image 60](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile60.png>)

![image 61](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile61.png>)

Ax=

2 5 3 7

v1 v2

= v1

column 1

+ v2

column 2

- 2 5
- 3 7


1 1

=

- 2
- 3


+

5 7

=

7 10

Which way to choose? Dot products with rows or combination of columns? For computing with numbers, I use the row way: dot products For understanding with vectors, I use the column way: combine columns Same result Ax from the same multiply-adds. Just in a different order

![image 62](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile62.png>)

![image 63](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile63.png>)

![image 64](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile64.png>)

###### C(A) = Column space of A = all combinations of the columns = all outputs Ax

![image 65](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile65.png>)

![image 66](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile66.png>)

![image 67](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile67.png>)

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦ =

⎡ ⎣

⎤ ⎦

1 0 0 0 1 0 0 0 1

x1 x2 x3

x1 x2 x3

The identity matrix has Ix = x for every x

The column space of the 3 by 3 identity matrix I is the whole space R3. If all columns are multiples of column 1 (not zero), the column space C(A) is a line.

Line containing all cu

v

u

u

cu = −u/2

Plane from all cu + dv

- 1.4 Column Space and Row Space of A The column space of A contains all linear combinations of the columns of A All the vectors Ax (for all x) fill the column space C(A) : line or plane or . . . If v is in C(A) so is every c v. [Reason : v = Ax gives cv = A(c x)]


If v1 and v2 are in C(A) so is v1 + v2 [v1 = Ax1 and v2 = Ax2 give v1 + v2 = A(x1 + x2)]

The column spaces of

1 0 0 1

and

1 3 2 4

and

- 1 3 5
- 2 4 6


are the whole R2

The column spaces of

1 1 1 1

and

1 2 1 2

are lines inside 2-dimensional space

The column space of Z =

0 0 0 0

has C(Z) = only one point

0 0

.

![image 68](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile68.png>)

The row space of A contains all combinations of the rows of A To stay with column vectors, transpose A to make its rows into columns of AT Then the row space of A is the column space of AT (A transpose)

![image 69](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile69.png>)

1 2 3 3 6 9

1 3

The column space of A =

is an infinite line in the direction of

⎤ ⎦are infinite planes. Not all of R3

⎡ ⎣

- 1 2 3
- 1 3 4
- 1 4 5


The row and column spaces of A=

⎡ ⎣

⎤ ⎦ are the whole R3.

1 2 3 0 4 5 0 0 6

The row and column spaces of A =

has column space = R2 has row space = 2D plane in R4

1 2 5 1 3 4 6 7

A=

###### 1.5 Dependent and Independent Columns

The columns of A are “dependent” if one column is a combination of the other columns Another way to describe dependence: Ax = 0 for some vector x (other than x = 0)

⎡ ⎣

⎤ ⎦ and A2 =

⎡ ⎣

⎤ ⎦ and A3 =

- 1 2
- 2 4 1 2


- 1 4 0
- 2 5 0
- 3 6 0


a b c d e f

###### have dependent columns

A1 =

⎡ ⎣

⎤ ⎦ gives

⎡ ⎣

⎤ ⎦

0

0 0 0

Reasons: Column 2 of A1 = 2(Column 1) A2 times x =

- 0
- 1


- A3 has 3 columns in 2-dimensional space. Three vectors in a plane: Dependent !

![image 70](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile70.png>)

The columns of A are “independent” if no column is a combination of the other columns Another way to say it: Ax = 0 only when x = 0

- A4 =


⎡ ⎣

⎤ ⎦ and A5 =

⎡ ⎣

⎤ ⎦ and A6 = I have independent columns

- 1 4
- 2 5
- 3 9


1 1 1 0 1 1 0 0 1

![image 71](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile71.png>)

What about the rows of A1 to A6 ? A1,A2,A4 have dependent rows. Possibly also A3. For any square matrix: Columns are independent if and only if rows are independent.

![image 72](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile72.png>)

![image 73](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile73.png>)

![image 74](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile74.png>)

A key idea Number of independent rows = is coming Number of independent columns

![image 75](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile75.png>)

![image 76](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile76.png>)

![image 77](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile77.png>)

![image 78](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile78.png>)

![image 79](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile79.png>)

###### 1.6 Matrix-Matrix Multiplication AB

There are 4 ways to multiply matrices. The first way is usually best for hand computation. The other three ways produce whole vectors instead of just one number at a time.

- 1. (Row i of A) ·(Column j of B) produces one number: row i, column j of AB

1 2 3 4

5 7 6 8

=

17 · · ·

because 1 2

5 6

= 17 Dot product

- 2. (Matrix A)(Column j of B) produces column j of AB : Combine columns of A

1 2 3 4

- 5 7
- 6 8


=

17 · 39 ·

because 5

1 3

+ 6

2 4

=

17 39

This is the best way for understanding: Linear combinations. “Good level”

- 3. (Row i of A) (Matrix B) produces row i of AB : Combine rows of B

1 2 3 4

- 5 7
- 6 8


=

17 23 · ·

because 1 5 7 + 2 6 8 = 17 23

- 4. (Column k of A)(Row k of B) produces a simple matrix: Add these simple matrices!


1 3

5 7

=

5 7 15 21

and

2 4

6 8

=

12 16 24 32

###### NOW ADD

17 23 39 53

=AB

Dot products in 1 are “inner products”. Column-row products in 4 are “outer products”. All four ways use the same mnp multiplications if A is m by n and B is n by p. If A and B are square n by n matrices then AB uses n3 multiply-adds in 1,2,3,4.

![image 80](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile80.png>)

![image 81](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile81.png>)

![image 82](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile82.png>)

Associative Law A times BC = AB times C Most important rule!

![image 83](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile83.png>)

![image 84](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile84.png>)

![image 85](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile85.png>)

![image 86](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile86.png>)

![image 87](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile87.png>)

![image 88](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile88.png>)

Block multiplication Block sizes must fit

![image 89](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile89.png>)

![image 90](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile90.png>)

![image 91](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile91.png>)

![image 92](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile92.png>)

![image 93](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile93.png>)

A B C D

- E
- F


=

AE + BF CE + DF

###### 1.7 Factoring A into CR : Column rank = r = Row rank

###### Step 1 C contains the first r independent columns of A (delete dependent columns of A)

- 1. If column 1 of A is not zero, put it into C
- 2. If column 2 of A is not a multiple of column 1 of A, put it into C
- 3. If column 3 of A is not a combination of columns 1 and 2 of A, put it into C n. If column n of A is not a combination of the first n − 1 columns, put it into C


###### Step 2 Column j of CR expresses column j of A as a combination of the columns of C

![image 94](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile94.png>)

Example A =

- 1 2 4
- 1 3 5


Columns 1 and 2 of A go directly into C Column 3 = 2 (Column 1) + 1 (Column 2) Not in C

↓ A =

1 2 4 1 3 5

1 2 1 3

1 0 2 0 1 1

=

= CR

2 columns in C 2 rows in R

These matrices A, C, R all have column rank 2 (2 independent columns) By the theorem A, C, R also have row rank 2 (2 independent rows)

![image 95](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile95.png>)

![image 96](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile96.png>)

![image 97](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile97.png>)

###### First great theorem Every matrix has column rank = row rank

![image 98](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile98.png>)

![image 99](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile99.png>)

![image 100](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile100.png>)

Dimension r of the column space = Dimension r of the row space = Rank of matrix A A = (m by n) = CR = (m by r) (r by n)

###### 1.8 Rank one matrices A = (1 column) times (1 row)

Rank one Example A =

- 2 4 6
- 3 6 9


=

2 3

1 2 3

= CR

![image 101](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile101.png>)

![image 102](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile102.png>)

![image 103](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile103.png>)

Suppose all columns of A are multiples of one column. Then all rows of A are multiples of one row. Rank = 1.

![image 104](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile104.png>)

![image 105](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile105.png>)

![image 106](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile106.png>)

![image 107](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile107.png>)

![image 108](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile108.png>)

Row space is a line Column space is a line If all columns of A are multiples of column 1, it goes into C. If all rows of A are multiples of row 1, that row (divided by a11) goes into R. Every rank 1 matrix factors into one column times one row. Every rank r matrix is the sum of r rank one matrices. This comes from column times row multiplication of C times R. ∗ If A starts with a row or column of zeros, look at row 2 or column 2 ∗∗ Rank 1 matrices are the building blocks of all matrices

⎡ ⎣

⎤ ⎦ =

⎡ ⎣

⎤ ⎦

1 3 4

- 0 0 0
- 1 3 4
- 2 6 8


0 1 2

A =

All the key factorizations of linear algebra add columns times rows

![image 109](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile109.png>)

![image 110](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile110.png>)

![image 111](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile111.png>)

A = CR A = LU A = QR S = QΛQT A = UΣV T Those 5 factorizations are described in Parts 1+3, 2, 4, 6, 7 of these ZoomNotes

![image 112](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile112.png>)

![image 113](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile113.png>)

![image 114](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile114.png>)

# Part 2 Solving Linear Equations Ax = b : A is n by n

- 2.1 Inverse Matrices A−1 and Solutions x = A−1b
- 2.2 Triangular Matrix and Back Substitution for Ux=c
- 2.3 Elimination: Square Matrix A to Triangular U
- 2.4 Row Exchanges for Nonzero Pivots: Permutation P
- 2.5 Elimination with No Row Exchanges : Why is A = LU ?
- 2.6 Transposes / Symmetric Matrices / Dot Products


### Part 2:

### Solving Linear Equations Ax = b : A is n by n

###### 2.1 Inverse Matrices A−1 and Solutions x = A−1b The inverse of a square matrix A has A−1A = I and AA−1 = I

![image 115](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile115.png>)

![image 116](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile116.png>)

![image 117](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile117.png>)

![image 118](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile118.png>)

![image 119](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile119.png>)

![image 120](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile120.png>)

2 by 2 A−1=

2 1 5 4

−1

1 3

=

![image 121](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile121.png>)

4 −1 −3 2

A has no inverse if ad − bc = 0 A =

a b c d

1 2 4 8

−1

1 ad − bc

d −b −c a

=

![image 122](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile122.png>)

has no inverse matrix has dependent rows has dependent columns

- 1. Invertible ⇔ Rows are independent ⇔ Columns are independent
- 2. No zeros on the main diagonal ⇔ Triangular matrix is invertible
- 3. If BA = I and AC = I then B = B(AC) = (BA)C = C
- 4. Invertible ⇔ The only solution to Ax = b is x = A−1b
- 5. Invertible ⇔ determinant is not zero ⇔ A−1 = [cofactor matrix]T/ detA
- 6. Inverse of AB = B−1 times A−1 (need both inverses) ABB−1A−1=I

![image 123](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile123.png>)

![image 124](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile124.png>)

![image 125](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile125.png>)

![image 126](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile126.png>)

![image 127](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile127.png>)

- 7. Computing A−1 is not efficient for Ax = b. Use 2.3: elimination.


14

###### 2.2 Triangular Matrix and Back Substitution for Ux=c

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦ =

⎡ ⎣

⎤ ⎦ = c without finding U−1

19 17 14

2 3 4 0 5 6 0 0 7

x1 x2 x3

Solve Ux =

Upper triangular U / Pivots 2, 5, 7 are not zero / Go from bottom to top

Back substitution The last equation 7x3 = 14 gives x3 = 2 Work upwards The next equation 5x2 + 6(2) = 17 gives x2 = 1 Upwards again The first equation 2x1 + 3(1) + 4(2) = 19 gives x1 = 4 Conclusion The only solution to this example is x = (4, 1, 2)

Special note To solve for x3, x2, x1 we divided by the pivots 7, 5, 2 A zero pivot in U produces dependent rows, dependent columns, no U−1

⎡ ⎢ ⎣

⎤ ⎥ ⎦

1 −1 0 0 0 1 −1 0 0 0 1 −1 0 0 0 1

Inverse of this difference matrix

= sum matrix

x

Calculus : Inverse of derivative is integral

0

⎡ ⎢ ⎣

⎤ ⎥ ⎦

−1

1 1 1 1 0 1 1 1 0 0 1 1 0 0 0 1

=

df dx

dx = f(x) − f(0)

![image 128](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile128.png>)

###### 2.3 Elimination: Square Matrix A to Triangular U

⎤ ⎦ →

⎡ ⎣

⎤ ⎦ →

⎡ ⎣

⎤ ⎦ →

⎡ ⎣

⎤ ⎦ = U

⎡ ⎣

2 3 4 0 5 6 2 8 17

2 3 4 0 5 6 0 5 13

2 3 4 0 5 6 0 0 7

2 3 4 4 11 14 2 8 17

A =

One elimination step subtracts ℓij times row j from row i (i > j) Each step produces a zero below the diagonal of U : ℓ21 = 2, ℓ31 = ℓ32 = 1

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

−1

1 −ℓ 1 0 0 1

1 ℓ 1 0 0 1

To invert elimination, add ℓij times row j back to row i

=

![image 129](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile129.png>)

![image 130](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile130.png>)

![image 131](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile131.png>)

A = LU = (Lower triangular L) times (Upper triangular U) This A needs 3 elimination steps to a beautiful result

![image 132](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile132.png>)

![image 133](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile133.png>)

![image 134](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile134.png>)

⎡ ⎣

⎤ ⎦ =

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦ = L times U

2 3 4 4 11 14 2 8 17

- 1 0 0
- 2 1 0 1 1 1


2 3 4 0 5 6 0 0 7

A =

Elimination produced no zeros on the diagonal and created 3 zeros in U For Ax = b Add extra column b Elimination and back substitution

⎡ ⎣

⎤ ⎦→ U c =

⎡ ⎣

⎤ ⎦−−−−−→backsub in 2.2

⎡ ⎣

⎤ ⎦

2 3 4 19 4 11 14 55 2 8 17 50

2 3 4 19 0 5 6 17 0 0 7 14

4

A b =

- 1
- 2


x =

###### 2.4 Row Exchanges for Nonzero Pivots: Permutation P

If a diagonal pivot is zero or small: Look below it for a better pivot Exchange rows

A =

0 2 3 4

goes to PA =

- 0 1
- 1 0


0 2 3 4

=

3 4 0 2

Nonzero pivots 3 and 2

![image 135](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile135.png>)

![image 136](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile136.png>)

![image 137](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile137.png>)

###### Permutation matrix P = Rows of I in any order

![image 138](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile138.png>)

![image 139](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile139.png>)

![image 140](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile140.png>)

There are n! row orders and n! permutations of size n (this includes P = I)

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦ = I

0 1 0 0 0 1 1 0 0

- 0 0 1
- 1 0 0 0 1 0


The inverse of P is the transpose of P Exchange rows with columns

Can you find all six 3 by 3 permutations? Is every P1P2 = P2P1 ? If A is invertible then some PA has no zero pivots and PA = LU

![image 141](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile141.png>)

![image 142](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile142.png>)

![image 143](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile143.png>)

![image 144](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile144.png>)

![image 145](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile145.png>)

⎡ ⎢ ⎣

⎤ ⎥ ⎦

⎡ ⎢ ⎣

⎤ ⎥ ⎦

Reverse the order by P

Circular shift by P

- 0 0 0 1
- 0 0 1 0


- 0 0 0 1
- 1 0 0 0 0 1 0 0 0 0 1 0


- 0 1 0 0
- 1 0 0 0


###### 2.5 Elimination with No Row Exchanges : Why is A = LU ? Reason : Each step removes a column of L times a row of U

⎡ ⎢ ⎣

⎤ ⎥ ⎦from A to leave A2 =

⎡ ⎢ ⎣

⎤ ⎥ ⎦

1 (row 1) ℓ21 (row 1) ℓ31 (row 1) ℓ41 (row 1)

0 0 0 0 0 × × × 0 × × × 0 × × ×

Remove

We removed a rank-one matrix : column times row. It was the column ℓ1 = (1, ℓ21, ℓ31, ℓ41) times row 1 of A—the first pivot row u1.

We face a similar problem for A2. We take a similar step to A3 :

⎡ ⎢ ⎣

⎤ ⎥ ⎦from A2 to leave A3 =

⎡ ⎢ ⎣

⎤ ⎥ ⎦

- 0 (row 2 of A2)
- 1 (row 2 of A2)


0 0 0 0 0 0 0 0 0 0 × × 0 0 × ×

Remove

ℓ32 (row 2 of A2) ℓ42 (row 2 of A2)

Row 2 of A2 was the second pivot row = second row u2 of U. We removed a column ℓ2 = (0, 1, ℓ32, ℓ42) times u2. Continuing this way, every step removes a column ℓj times a pivot row uj of U. Now put those pieces back :

![image 146](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile146.png>)

![image 147](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile147.png>)

![image 148](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile148.png>)

⎡ ⎢ ⎣ℓ1 · · · ℓn

⎤ ⎥ ⎦

⎡ ⎢ ⎣

⎤ ⎥ ⎦ = LU

u1 . un

![image 149](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile149.png>)

![image 150](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile150.png>)

A = ℓ1u1 + ℓ2u2 + · · · + ℓnun =

![image 151](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile151.png>)

That last step was column-row multiplication (see 1.6) of L times U.

Column k of L and row k of U begin with k − 1 zeros. Then L is lower triangular and U is upper triangular. Here are the separate elimination matrices—inverted and in reverse order to bring back the original A:

![image 152](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile152.png>)

![image 153](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile153.png>)

![image 154](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile154.png>)

L32L31L21 A = U and A = L−211L−311L−321 U = LU

![image 155](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile155.png>)

![image 156](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile156.png>)

![image 157](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile157.png>)

###### 2.6 Transposes / Symmetric Matrices / Dot Products

⎡ ⎣

⎤ ⎦ (AT)ij = Aji

- 1 0
- 2 0
- 3 4


![image 158](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile158.png>)

1 2 3 0 0 4

![image 159](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile159.png>)

![image 160](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile160.png>)

Transpose of A =

is AT =

![image 161](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile161.png>)

![image 162](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile162.png>)

![image 163](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile163.png>)

![image 164](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile164.png>)

![image 165](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile165.png>)

![image 166](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile166.png>)

Rules for the sum and product

Transpose of A + B is AT + BT Transpose of AB is BTAT

![image 167](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile167.png>)

![image 168](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile168.png>)

![image 169](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile169.png>)

![image 170](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile170.png>)

![image 171](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile171.png>)

A symmetric matrix has ST = S This means that every sij = sji The matrices ATA and AAT are symmetric / usually different

2 3

- 2
- 3


= 13

2 3

2 3 =

4 6 6 9

4 + 9 = 13 6 = 6

S = LU is improved to symmetric S = LDLT (pivots in U go into D)

S =

2 4 4 11

=

- 1 0
- 2 1


2 4 0 3

=

1 0 2 1

2 0 0 3

1 2 0 1

Dot product Work = Movements · Forces = xTf Inner product Heat = Voltage drops · Currents = eTy x·y = xTy Income = Quantities · Prices = qTp

= LDUT

# Part 3 Vector Spaces and Subspaces Basis and Dimension

- 3.1 Vector Spaces and Four Fundamental Subspaces
- 3.2 Basis and Dimension of a Vector Space S
- 3.3 Column Space and Row Space: Bases by Elimination
- 3.4 Ax = 0 and Ax = b : xnullspace and xparticular
- 3.5 Four Fundamental Subspaces C(A), C(AT), N(A), N(AT)
- 3.6 Graphs, Incidence Matrices, and Kirchhoff’s Laws
- 3.7 Every Matrix A Has a Pseudoinverse A+


### Part 3:

### Vector Spaces and Subspaces Basis and Dimension

###### 3.1 Vector Spaces and Four Fundamental Subspaces

![image 172](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile172.png>)

![image 173](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile173.png>)

![image 174](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile174.png>)

Vector space: Linear combinations of vectors in S must stay in S

![image 175](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile175.png>)

![image 176](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile176.png>)

![image 177](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile177.png>)

###### S=Rn or Subspace of Rn, S = matrices Rm×n or functions ax+b

Not vector spaces Half-line x ≥ 0, invertible matrices, singular matrices Subspaces All of R3, planes or lines through (0, 0, 0), one point (0, 0, 0) Four Subspaces Column space C(A) = all vectors Ax

![image 178](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile178.png>)

![image 179](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile179.png>)

![image 180](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile180.png>)

![image 181](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile181.png>)

![image 182](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile182.png>)

Row space C(AT) = all vectors ATy

![image 183](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile183.png>)

![image 184](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile184.png>)

Column space = “range” Nullspace N(A) = all x with Ax = 0 Nullspace = “kernel” Left nullspace N(AT)= all y with ATy = 0

![image 185](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile185.png>)

![image 186](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile186.png>)

![image 187](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile187.png>)

![image 188](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile188.png>)

![image 189](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile189.png>)

Any set of vectors spans a vector space. It contains all their combinations

21

- 3.2 Basis and Dimension of a Vector Space S Basis = A set of independent vectors that span the space S Every vector in S is a unique combination of those basis vectors Dimension of S = The number of vectors in any basis for S All bases contain the same number of vectors


⎡ ⎣

⎤ ⎦ is the x-y plane in R3

1 0 0 0 1 0 0 0 0

The column space of A =

The first two columns are a basis for C(A)

⎡ ⎣

⎤ ⎦ and

⎡ ⎣

⎤ ⎦

1 1 0

1 3 0

Another basis for C(A) consists of the vectors

Infinitely many bases Always 2 vectors Dimension of C(A) = 2

⎡ ⎣

⎤ ⎦

0 0 z

The nullspace of this A is the z-axis in R3 : N(A) = all

⎤ ⎦

⎡ ⎣

0 0 1

Every basis for that nullspace N(A) contains one vector like

The dimension of N(A) is 1. Notice 2 + 1 = dimension of R3 Matrix spaces The vector space of 3 by 3 matrices has dimension 9

The subspace of upper triangular matrices has dimension 6

⎡ ⎣w1 · · · wn

⎤ ⎦=

⎡ ⎣v1 · · · vm

⎤ ⎦

⎡ ⎣

⎤ ⎦

![image 190](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile190.png>)

![image 191](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile191.png>)

![image 192](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile192.png>)

a11 · a1n · · · am1 · amn

Proof W =V A

If v1,...,vm and w1,...,wn are bases then m must equal n

If m < n then Ax = 0 would have a nonzero solution x Then Wx = V Ax = 0. W would have dependent columns!

![image 193](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile193.png>)

###### 3.3 Column Space and Row Space : Bases by Elimination

⎡ ⎣

⎤ ⎦→

⎡ ⎣

⎤ ⎦→

⎡ ⎣

⎤ ⎦→

⎡ ⎣

⎤ ⎦→R0 = I

Every pivot = 1 Eliminate below Eliminate above

1 4 9 0 2 4 0 3 7

1 4 9 0 1 2 0 3 7

1 4 9 0 1 2 0 0 1

1 0 1 0 1 2 0 0 1

r rows start with 1 m − r rows of zeros

R0 = “reduced row echelon form” = rref(A) =

r = rank A has r independent columns and r independent rows

⎡ ⎣

⎤ ⎦→

⎡ ⎣

⎤ ⎦→

⎡ ⎣

⎤ ⎦→

⎡ ⎣

⎤ ⎦→

⎡ ⎣

⎤ ⎦= I

- 2 4
- 3 7
- 4 9


1 2 3 7 4 9

1 2 0 1 0 1

1 2 0 1 0 0

1 0 0 1 0 0

A =

0 = R0

I locates r independent columns P permutes the columns if needed R0=

r rows with I m−r zero rows

I F 0 0

P =

Basis for the column space C = First r independent columns of A Basis for the row space R = I F P = r rows and A = CR

A =

1 1 2 1 2 3 →

1 1 2 0 1 1 →

A = CR is

- 1 1 2
- 1 2 3


=

1 0 1 0 1 1

= I F = R0 = R

- 1 1
- 1 2


1 0 1 0 1 1

Row rank = 2 Column rank = 2

###### 3.4 Ax = 0 and Ax = b: xnullspace and xparticular

2 columns of I 4 − 2 columns of F

- 1 2 1 4
- 2 4 3 9 →


1 2 1 4 0 0 1 1 →

1 2 0 3 0 0 1 1

A =

= R

⎡ ⎢ ⎣

⎤ ⎥ ⎦ s2=

⎡ ⎢ ⎣

⎤ ⎥ ⎦

2, 3, 1 in R ← 1 and 0 −2, −3, −1 in S ← 0 and 1

−2 1 0 0

−3

Basis for nullspace Special solutions As1 = 0 and As2 = 0

- 0

−1

- 1


s1=

![image 194](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile194.png>)

![image 195](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile195.png>)

![image 196](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile196.png>)

“Special” Dependent columns 2 and 4 = combination of independent columns 1 and 3

![image 197](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile197.png>)

![image 198](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile198.png>)

![image 199](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile199.png>)

![image 200](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile200.png>)

![image 201](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile201.png>)

![image 202](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile202.png>)

Elimination from A to R reveals the n − r special solutions A x = 0 and R x = 0 R x= I F P x = 0 S= s1 · · · sn−r =PT −F

![image 203](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile203.png>)

![image 204](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile204.png>)

In−r PPT = I leads to RS = 0 r equations n − r solutions

![image 205](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile205.png>)

Complete solution to Ax = b x = xnullspace + xparticular = above ↑ + below ↓

⎡ ⎢ ⎣

⎤ ⎥ ⎦

d1 0 d2 0

- 1 2 1 4 b1
- 2 4 3 9 b2 →


1 2 0 3 d1 0 0 1 1 d2

A b =

= R d xparticular=

⎡ ⎣

⎤ ⎦→

⎡ ⎣

⎤ ⎦

No solution if d3 = 0 No solution if b1 + b2 = b3 Elimination must give 0=0

- 1 2 1 4 b1
- 2 4 3 9 b2
- 3 6 4 13 b3


1 2 0 3 d1 0 0 1 1 d2 0 0 0 0 d3

Anew bnew =

###### 3.5 Four Fundamental Subspaces C(A), C(AT), N(A), N(AT)

C(AT) C(A)

row space all ATy dimension r

column space all Ax dimension r

###### The big picture

Rn 0 0 Rm

left nullspace ATy = 0

nullspace Ax = 0

N(A) dimension n − r

N(AT) dimension m − r

![image 206](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile206.png>)

![image 207](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile207.png>)

![image 208](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile208.png>)

Fundamental Theorem of Linear Algebra, Part 1

![image 209](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile209.png>)

![image 210](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile210.png>)

![image 211](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile211.png>)

![image 212](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile212.png>)

![image 213](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile213.png>)

![image 214](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile214.png>)

![image 215](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile215.png>)

The column space and row space both have dimension r. The nullspaces have dimensions n − r and m − r.

![image 216](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile216.png>)

![image 217](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile217.png>)

![image 218](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile218.png>)

![image 219](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile219.png>)

![image 220](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile220.png>)

![image 221](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile221.png>)

This tells us the Counting Theorem : How many solutions to Ax = 0 ? m equations, n unknowns, rank r ⇒ Ax = 0 has n − r independent solutions At least n − m solutions. More for dependent equations (then r < m) There is always a nonzero solution x to Ax = 0 if n > m

###### 3.6 Graphs, Incidence Matrices, and Kirchhoff’s Laws “Graph”

###### nodes x1 x2 x3 x4 edges

x1

⎡

⎤

b1 b2 b3

−1 1 0 0 −1 0 1 0

- 1
- 2
- 3
- 4
- 5


x2

x3

0 −1 1 0 0 −1 0 1 0 0 −1 1

A =

⎢ ⎣

⎥ ⎦

b4 b5

x4

###### This graph has 5 edges and 4 nodes. A is its 5 by 4 incidence matrix. b = b1 to b5 = currents. x = x1 to x4 = voltages

![image 222](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile222.png>)

![image 223](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile223.png>)

![image 224](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile224.png>)

- Edges 1, 2, 3 form a loop in the graph Dependent rows 1, 2, 3

![image 225](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile225.png>)

![image 226](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile226.png>)

- Edges 1, 2, 4 form a tree. Trees have no loops! Independent rows 1, 2, 4


![image 227](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile227.png>)

![image 228](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile228.png>)

![image 229](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile229.png>)

![image 230](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile230.png>)

![image 231](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile231.png>)

![image 232](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile232.png>)

The incidence matrix A comes from a connected graph with n nodes and m edges. The row space and column space have dimensions r = n − 1. The nullspaces of A and AT have dimensions 1 and m − n + 1:

![image 233](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile233.png>)

![image 234](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile234.png>)

N(A) The constant vectors (c, c, . . ., c) make up the nullspace of A : dim = 1. C(AT) The edges of any spanning tree give r independent rows of A : r = n − 1. C(A) Voltage Law: The components of Ax add to zero around all loops: dim=n−1. N(AT) Current Law: ATy = (flow in)−(flow out) = 0 is solved by loop currents.

![image 235](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile235.png>)

![image 236](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile236.png>)

###### There are m − r = m − n + 1 independent small loops in the graph.

![image 237](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile237.png>)

Currrent law ATy = 0 at each node is fundamental to applied mathematics

###### 3.7 Every A Has a Pseudoinverse A+

2 0 0 0

+

=

- 1

![image 238](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile238.png>)

- 2 0 0 0


A is invertible if and only if m = n = r (rank). Then A+ = A−1 A has a left inverse A+ = (ATA)−1AT when r = n : A+A = In A has a right inverse A+ = AT(AAT)−1 when r = m : AA+ = Im A=CR has a pseudoinverse A+=R+C+. Reverse the 4 subspaces

A Row space to column space A+ Column space to row space

AA+b: project b onto column space row A+Ax : project x onto row space

column space of A

space of A column space of A+

rowA space of AA+ A+p = x+

x+ p = Ax+

= AA+b b

A+b = x+

0 0

A+e = 0

e

nullspaceAAAof AT = nullspaceAAA of A+

nullspace of A

![image 239](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile239.png>)

![image 240](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile240.png>)

![image 241](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile241.png>)

Pseudoinverse A+

![image 242](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile242.png>)

![image 243](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile243.png>)

![image 244](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile244.png>)

A+A=

I 0 0 0

row space nullspace

AA+=

I 0 0 0

C(A) N(AT)

A+ = V Σ+UT is computed from A = UΣV T : Σ+ has 1/σ’s and 0’s

Example A =

1 1 1 1 1 1

= uvT =

1 1

1 1 1

= CR

The pseudoinverse A+ has the same rank r = 1 Row space of A = line in R3 Column space of A = line in R2 Reverse the column space and row space: v and u

⎡ ⎣

⎡ ⎣

⎤ ⎦

⎤ ⎦

1 1 1

1 1 1 1 1 1

1 1

vuT ||v||2 ||u||2

1 6

1 6

A+ =

=

=

![image 245](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile245.png>)

![image 246](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile246.png>)

![image 247](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile247.png>)

⎡ ⎣

⎤ ⎦=

1 1 1 1 1 1 1 1 1

projection onto row space of A

projection onto column space of A

- 1

![image 248](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile248.png>)

- 2


1 3

1 1 1 1

Check A+A=

AA+=

=

![image 249](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile249.png>)

# Part 4 Orthogonal Matrices and Least Squares

- 4.1 Orthogonality of the Four Subspaces
- 4.2 Projections onto Subspaces
- 4.3 Least Squares Approximations (Regression):ATA x=ATb
- 4.4 Orthogonal Matrices and Gram-Schmidt


### Part 4:

### Orthogonal Matrices and Least Squares

- 4.1 Orthogonality of the Four Subspaces Vectors x and y are orthogonal if xTy = 0 (Complex vectors: xTy = 0) Then ||x + y||2 = ||x||2 + ||y||2 = ||x − y||2 (Right triangles: Pythagoras) Orthogonal subspaces : Every v in V is orthogonal to every w in W Two walls of a room are not orthogonal. Meeting line is in both subspaces!


![image 250](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile250.png>)

![image 251](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile251.png>)

![image 252](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile252.png>)

![image 253](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile253.png>)

The row space and the nullspace of any matrix are orthogonal The column space C(A) and nullspace N(AT) : Also orthogonal

![image 254](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile254.png>)

![image 255](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile255.png>)

![image 256](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile256.png>)

![image 257](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile257.png>)

![image 258](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile258.png>)

⎡ ⎢ ⎣ x

⎤ ⎥ ⎦ =

row 1 —– row m

0 0·

Clear from Ax = 0 Ax =

All rows are orthogonal to x ⇒ whole row space is orthogonal to x Big Picture of Linear Algebra: Two pairs of orthogonal subspaces More: r + (n − r) = full dimension n so every x equals xrow + xnull

30

###### 4.2 Projections onto Subspaces

![image 259](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile259.png>)

![image 260](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile260.png>)

![image 261](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile261.png>)

![image 262](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile262.png>)

aTb aTa

a

p = x a =

![image 263](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile263.png>)

b

p = A x

= A(ATA)−1ATb

e

= Pb

p

S

b is projected onto line through a and onto column space of A Error vector e = b − p is orthogonal to the line and subspace

![image 264](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile264.png>)

![image 265](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile265.png>)

![image 266](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile266.png>)

aaT aTa

![image 267](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile267.png>)

![image 268](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile268.png>)

Projection matrix P Pline =

Psubspace = A(ATA)−1AT

![image 269](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile269.png>)

![image 270](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile270.png>)

Notice P2 = P and PT = P Second projection: p doesn’t move!

⎡ ⎣

⎤ ⎦ Line:

⎡ ⎣

⎤ ⎦ and A =

⎡ ⎣

⎤ ⎦

6 0 0

1 1 1

- 1 0
- 1 1
- 1 2


Project b =

Column spaces of a =

Plane:

⎡ ⎣

⎡ ⎣

⎤ ⎦ 6

⎤ ⎦ Error e = b − p =

⎡ ⎣

⎤ ⎦

1 1 1

2 2 2

4 −2 −2

aTb aTa

=

=

pline = a

![image 271](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile271.png>)

![image 272](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile272.png>)

3

3 3 3 5

6 0

5 −3

pplane Solve AT x = ATb

gives x =

x =

⎤ ⎦

⎤ ⎦=

⎡ ⎣

⎤ ⎦−

⎡ ⎣

⎤ ⎦ Error e = b − p =

⎡ ⎣

⎡ ⎣

1 −2

5 2

6 0 0

5 2

Projection p = A x =

1

−1

−1

What is the 3 by 3 projection matrix P =A(ATA)−1AT ? Then p=Pb

32 ZoomNotes for Linear Algebra

###### 4.3 Least Squares Approximations (Regression):ATA x=ATb

2

= xTATAx − 2xTATb + bTb

If Ax = b has no solution then minimize E = ||b − Ax||

Calculus Partial derivatives ∂E/∂x of that error E are zero Linear algebra Ax is in the column space of A Best A x=projection of b on C(A)

“Normal equations” ATA x = ATb and then the projection is p = A x Key example Closest straight line y = C + Dt to m points (ti, bi)

⎡ ⎢ ⎣

⎤ ⎥ ⎦ x =

⎡ ⎢ ⎣

⎤ ⎥ ⎦

1 t1 · · · · 1 tm

b1 · · bm

m equations 2 unknowns No solution

C + Dt1 = b1 · · · · · · · · · · · · C + Dtm = bm

C D

- m > 2


A =

b =

#### b=C+Dt= 5 - 3t

e b - p (1,-2,1) best

![image 273](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile273.png>)

![image 274](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile274.png>)

![image 275](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile275.png>)

![image 276](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile276.png>)

![image 277](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile277.png>)

m ti ti t2i

bi tibi

C D

3 3 3 5

5 −3

6 0

ATA x = ATb

=

=

=

![image 278](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile278.png>)

###### 4.4 Orthogonal Matrices and Gram-Schmidt

Orthogonal columns

Q = q1 · · · qn

- qTi qi = 1 unit vectors
- qTi qj = 0 orthogonal


![image 279](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile279.png>)

![image 280](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile280.png>)

![image 281](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile281.png>)

![image 282](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile282.png>)

![image 283](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile283.png>)

QTQ = I

![image 284](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile284.png>)

###### Important case = Square matrix Then QQT=I QT =Q−1 “Orthogonal matrix”

⎡ ⎣

⎡ ⎣

⎤ ⎦ has

⎤ ⎦ Now QT = Q−1

2 −1 2 2

2 −1 2 2 2 −1

QTQ = I QQT = I

1 3

1 3

Q =

Q =

Orthogonal matrix

![image 285](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile285.png>)

![image 286](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile286.png>)

−1 2

−1 2 2

Q1 times Q2 is orthogonal because (Q1Q2)−1 = Q−2 1Q−1 1 = QT2 QT1 = (Q1Q2)T v = c1q1 + · · · + cnqn leads to ck = qTk v v = Qc leads to c = QTv

![image 287](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile287.png>)

![image 288](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile288.png>)

![image 289](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile289.png>)

Gram-Schmidt Start with independent a,b,c Create orthogonal vectors q1,q2,q3

![image 290](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile290.png>)

![image 291](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile291.png>)

![image 292](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile292.png>)

a ||a||

Q2=b − (qT1 b)q1 q2=

q1=

![image 293](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile293.png>)

Gram-Schmidt A = QR A = (orthogonal)(triangular)

A=

Q2 ||Q2||

![image 294](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile294.png>)

Q3 ||Q3||

Q3=c − (qT1 c)q1 − (qT2 c)q2 q3=

![image 295](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile295.png>)

cosθ a12 sinθ a22

=

cos θ − sin θ sin θ cos θ

1 r12 0 r22

= QR

# Part 5 Determinant of a Square Matrix

- 5.1 3 by 3 and n by n Determinants
- 5.2 Cofactors and the Formula for A−1
- 5.3 Det AB = (Det A) (Det B) and Cramer’s Rule
- 5.4 Volume of Box = | Determinant of Edge Matrix E |


### Part 5: Determinant of a Square Matrix

###### 5.1 3 by 3 and n by n Determinants

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

1

1 1

1

1 1

1 1

1

1

1 1

1 1

1

1

1

1

det = +1 −1 +1 −1 +1 −1

Even permutations have det P =+1 Odd permutations have det P =−1 Three defining properties 1 Row exchange reverses sign of det

2 det is linear in each row separately 3 det I = 1

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

a

b p

b

c q

c p

a

q

r x

r y

z

z

x

y

det = +aqz −bpz +brx −cqx +cpy −ary

###### Linearity separates det A into n! = 3! = 6 simple determinants

⎡ ⎣

⎤ ⎦

a b c a b p q r p q x y z x y

Combine 6 simple determinants into det A + aqz + brx + cpy − ary − bpz − cqx

det =

− − − + + +

Each term takes 1 number from each row and each column BIG FORMULA = Sum over all n! orders P = (j, k, . . ., z) of the columns

![image 296](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile296.png>)

![image 297](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile297.png>)

![image 298](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile298.png>)

det A = (det P) a1j a2k . . . anz as in +a11a22−a12a21

![image 299](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile299.png>)

![image 300](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile300.png>)

![image 301](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile301.png>)

35

- 5.2 Cofactors and the Formula for A−1
- 3 by 3 determinant: 2 terms start with a and with b and with c Cofactor formula det A=a(qz − ry) + b(rx − pz) + c (py − qx)


n factors a, b, c n cofactors = determinants of size n − 1 Remove row i and column j from A Cofactor Cij =det times (−1)i+j Cofactors along row 1 det A = a11C11 + · · · + a1nC1n Inverse formula A−1 = (transpose of C)/(determinant of A) Every entry of A−1 =

![image 302](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile302.png>)

![image 303](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile303.png>)

![image 304](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile304.png>)

![image 305](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile305.png>)

![image 306](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile306.png>)

![image 307](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile307.png>)

![image 308](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile308.png>)

![image 309](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile309.png>)

![image 310](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile310.png>)

![image 311](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile311.png>)

![image 312](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile312.png>)

![image 313](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile313.png>)

![image 314](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile314.png>)

![image 315](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile315.png>)

![image 316](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile316.png>)

cofactor det A

det of size n − 1 det of size n

=

![image 317](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile317.png>)

![image 318](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile318.png>)

CT ad − bc

a b c d

d −c −b a

Cofactors C =

A−1=

- n = 2 A=


![image 319](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile319.png>)

⎡ ⎣

⎤ ⎦ C =

⎡ ⎣

⎤ ⎦

a b c p q r x y z

qz − ry rx − pz py − qx bz − cy az − cx qx − py br − cq cp − ar aq − bp

n = 3 A =

⎡ ⎣

⎤ ⎦=(det A)I This explains A−1 =

det A 0 0 0 det A 0 0 0 det A

CT det A

ACT=

![image 320](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile320.png>)

###### Part 5: Determinant of a Square Matrix 37 5.3 Det AB = (Det A) (Det B) and Cramer’s Rule

![image 321](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile321.png>)

![image 322](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile322.png>)

![image 323](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile323.png>)

1 det A Orthogonal matrix det Q = ±1 because QTQ = I gives (det Q)2 = 1 Triangular matrix det U = u11u22 · · · unn det A = det LU = (det L) (det U) = product of the pivots uii Cramer’s Rule to Solve Ax = b Start from

![image 324](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile324.png>)

![image 325](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile325.png>)

![image 326](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile326.png>)

![image 327](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile327.png>)

![image 328](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile328.png>)

![image 329](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile329.png>)

![image 330](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile330.png>)

![image 331](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile331.png>)

det A = det AT det AB = (det A) (det B) det A−1 =

![image 332](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile332.png>)

![image 333](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile333.png>)

![image 334](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile334.png>)

![image 335](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile335.png>)

![image 336](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile336.png>)

![image 337](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile337.png>)

![image 338](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile338.png>)

![image 339](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile339.png>)

⎡ ⎣ A

⎤ ⎦

⎡ ⎣

⎤ ⎦ =

⎡ ⎣

⎤ ⎦ = B1

x1 0 0 x2 1 0 x3 0 1

- b1 a12 a13
- b2 a22 a23
- b3 a32 a33


![image 340](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile340.png>)

![image 341](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile341.png>)

![image 342](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile342.png>)

det B1 det A

![image 343](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile343.png>)

![image 344](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile344.png>)

Use (det A) (x1) = (det B1) to find x1 x1 =

![image 345](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile345.png>)

⎡ ⎣ A

⎤ ⎦

⎡ ⎣

⎤ ⎦=

⎡ ⎣a1 b a3

⎤ ⎦=B2 x2 =

![image 346](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile346.png>)

![image 347](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile347.png>)

1 x1 0 0 x2 0 0 x3 1

Same idea

det B2 det A

![image 348](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile348.png>)

![image 349](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile349.png>)

Cramer’s Rule is usually not efficient! Too many determinants

3 2 5 4

x1 x2

=

12 22

B1=

12 2 22 4

B2=

3 12 5 22

4 2

detB1 detA

=

x1=

![image 350](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile350.png>)

![image 351](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile351.png>)

2 2

x2=

![image 352](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile352.png>)

###### 5.4 Volume of Box = | Determinant of Edge Matrix E |

(c,d)

(a+c,b+d)

(a,b)

(0,0)

| |(v,w) w<br><br>|
|---|---|
| |u|


Rotate to align Area = uw

Edge matrix E =

a b c d

= QR = (orthogonal Q) (triangular R) R =

u v 0 w

![image 353](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile353.png>)

![image 354](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile354.png>)

![image 355](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile355.png>)

To Prove: Area of a parallelogram is |det E |=|ad − bc|=|det R |=uw

![image 356](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile356.png>)

![image 357](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile357.png>)

![image 358](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile358.png>)

- 2 D area Gram-Schmidt in 4.4 gives E = QR = (orthogonal)(triangular) Orthogonal Q: Rotates the shape = No change in area! Triangular R: u = base, w = height, uw = area=|det R |=|det E |
- 3D volume Edges of box = Rows of E Volume of box =|det E |=|det R | Orthogonal Q: No volume change Rotate box to see volume = r11r22r33 If the box is a unit cube: E = identity matrix and volume = 1 Any shape Multiply all points by A Volume multiplies by det A


# Part 6 Eigenvalues and Eigenvectors: Ax = λx and Anx = λnx

- 6.1 Eigenvalues λ and Eigenvectors x: Ax = λx
- 6.2 Diagonalizing a Matrix: X−1AX = Λ = eigenvalues
- 6.3 Symmetric Positive Definite Matrices : Five Tests
- 6.4 Linear Differential Equations

du dt

![image 359](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile359.png>)

= Au

- 6.5 Matrices in Engineering : Second differences


### Part 6:

### Eigenvalues and Eigenvectors : Ax = λx and Anx = λnx

###### 6.1 Eigenvalues λ and Eigenvectors x: Ax = λx

Ax is on the same line as x / Ax = λx means (A − λI)x = 0

![image 360](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile360.png>)

![image 361](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile361.png>)

![image 362](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile362.png>)

1 λ

![image 363](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile363.png>)

![image 364](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile364.png>)

![image 365](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile365.png>)

![image 366](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile366.png>)

![image 367](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile367.png>)

Then A2x = A(λx) = λ(Ax) = λ2x Anx = λnx A−1x =

x

![image 368](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile368.png>)

![image 369](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile369.png>)

![image 370](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile370.png>)

![image 371](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile371.png>)

![image 372](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile372.png>)

Determinant of A − λI = 0 Solutions λ1 to λn : A has n eigenvalues

.8 .3 .2 .7

.8 − λ .3

A =

A − λI =

.2 .7 − λ

det(A − λI) = λ2 − 1.5λ + .56 − .06 = (λ − 1) λ − 12

![image 373](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile373.png>)

Eigenvector x2 for λ2 = 12

.3 .3 .2 .2

0 0

1 −1

gives x2 =

A − 12I x2 =

x2 =

![image 374](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile374.png>)

![image 375](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile375.png>)

Eigenvector x1 for λ1 = 1

What is A10

1 0

(A − I)x1 = −.2 .3

.2 −.3

x1 =

0 0

gives x1 =

0.6 0.4

? Separate into eigenvectors / Follow each eigenvector

1

- 0


=

0.6 0.4

+

0.4 −0.4

A10

1 0

= 110

0.6 0.4

+

- 1

![image 376](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile376.png>)

- 2


10 0.4 −0.4

![image 377](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile377.png>)

![image 378](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile378.png>)

![image 379](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile379.png>)

Useful Sum of λ’s = λ1 + ··· + λn = trace of A = a11 + a22 + ··· + ann facts Product of λ’s = (λ1)···(λn) = determinant of A

![image 380](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile380.png>)

![image 381](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile381.png>)

![image 382](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile382.png>)

![image 383](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile383.png>)

![image 384](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile384.png>)

Eigenvalues of A + B and AB are usually not λ(A) + λ(B) and λ(A)λ(B)

###### 40

###### 6.2 Diagonalizing a Matrix: X−1AX = Λ = eigenvalues

###### Key idea / Follow each eigenvector separately / n simple problems

⎡ ⎣ x1 · · · xn

⎤ ⎦=

⎡ ⎣ λ1x1 · · · λnxn

⎤ ⎦

Eigenvector matrix X Assume independent x’s Then X is invertible

AX =A

⎡ ⎣ λ1x1 · · · λnxn

⎤ ⎦=

⎡ ⎣ x1 · · · xn

⎤ ⎦

⎡ ⎣

⎤ ⎦

![image 385](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile385.png>)

![image 386](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile386.png>)

![image 387](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile387.png>)

λ1

![image 388](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile388.png>)

![image 389](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile389.png>)

AX = XΛ X−1AX = Λ A = XΛX−1

...

![image 390](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile390.png>)

![image 391](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile391.png>)

![image 392](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile392.png>)

![image 393](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile393.png>)

λn

![image 394](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile394.png>)

Ak becomes easy Ak = (XΛX−1) (XΛX−1) · · ·(XΛX−1) Same eigenvectors in X Ak = XΛkX−1 Λk = (eigenvalues)k

- 1


![image 395](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile395.png>)

![image 396](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile396.png>)

![image 397](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile397.png>)

![image 398](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile398.png>)

![image 399](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile399.png>)

![image 400](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile400.png>)

- 1 2 0 3

4

=XΛ4X−1=

1 1 0 1

14 0 0 34

1 −1 0 1

=

1 81 0 81

1 −1 0 1

=

1 80 0 81

- 2 Question: When does Ak → zero matrix ? Answer: All |λi| < 1

![image 401](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile401.png>)

![image 402](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile402.png>)

![image 403](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile403.png>)

![image 404](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile404.png>)

![image 405](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile405.png>)

- 3 Some matrices are not diagonalizable

They don’t have n independent vectors

A=

3 6 0 3

has λ=3 and 3

That A has double eigenvalue, single eigenvector Only one x=

1 0

- 4 All the “similar matrices” BAB−1 have the same eigenvalues as A


![image 406](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile406.png>)

![image 407](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile407.png>)

![image 408](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile408.png>)

![image 409](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile409.png>)

![image 410](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile410.png>)

![image 411](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile411.png>)

If Ax = λx then (BAB−1) (Bx) = BAx = Bλx = λ(Bx)

###### 6.3 Symmetric Positive Definite Matrices : Five Tests

![image 412](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile412.png>)

![image 413](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile413.png>)

![image 414](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile414.png>)

![image 415](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile415.png>)

![image 416](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile416.png>)

![image 417](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile417.png>)

###### If S = ST Eigenvalues λ are real Eigenvectors x are orthogonal

![image 418](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile418.png>)

![image 419](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile419.png>)

![image 420](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile420.png>)

![image 421](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile421.png>)

![image 422](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile422.png>)

![image 423](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile423.png>)

S=

5 4 4 5

=ST has S

1 1

=9

1 1

and S −1 1

= −1 1

x ||x||

q=

![image 424](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile424.png>)

eigenvectors length = 1

=

Eigenvector matrix Q is an orthogonal matrix: QT = Q−1

Notice x1·x2=0

1 1 ·

−1 1

=0

![image 425](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile425.png>)

![image 426](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile426.png>)

![image 427](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile427.png>)

![image 428](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile428.png>)

![image 429](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile429.png>)

S=QΛQ−1=QΛQT Spectral theorem

![image 430](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile430.png>)

![image 431](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile431.png>)

![image 432](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile432.png>)

S =

5 4 4 5

1 √2

=

![image 433](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile433.png>)

![image 434](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile434.png>)

1 −1 1 1

9 0 0 1

1 1 −1 1

1 √2

= QΛQT

![image 435](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile435.png>)

![image 436](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile436.png>)

Positive definite matrices are the best. How to test S for λi > 0?

- Test 1 Compute the eigenvalues of S : All eigenvalues positive
- Test 2 The energy xTSx is positive for every vector x = 0
- Test 3 The pivots in elimination on S are all positive
- Test 4 The upper left determinants of S are all positive
- Test 5 S = ATA for some matrix A with independent columns Positive semidefinite matrices can be singular: Test 5 is S = any ATA Eigenvalues and energy and pivots and determinants of S can be zero


- 2 b


b 4

Positive definite if b2 < 8 Semidefinite if b2 ≤ 8

Second difference matrix Positive definite in 6.5

Positive semidefinite Sx = 0 for x = (1, 1, 1)

⎡ ⎣

S =

⎡ ⎣

S =

⎤ ⎦

2 −1 0 −1 2 −1

0 −1 2

⎤ ⎦

1 −1 0 −1 2 −1

0 −1 1

du dt

###### 6.4 Linear Differential Equations

![image 437](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile437.png>)

= Au

n = 1

du dt

![image 438](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile438.png>)

= au is solved by u(t) = Ceat = u(0)eat

n ≥ 1

du dt

= Au is solved by eigenvectors as in u(t) = c1eλ

1tx1

![image 439](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile439.png>)

The key is constant matrix A ⇔ exponential solution eλtx when Ax = λx

du dt

Check : If u = eλtx then

= λeλtx = Aeλtx = Au as required

![image 440](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile440.png>)

A=

5 4 4 5

![image 441](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile441.png>)

![image 442](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile442.png>)

![image 443](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile443.png>)

![image 444](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile444.png>)

1 1

has λ1=9 u1=e9t

![image 445](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile445.png>)

du1 dt

=9e9t

![image 446](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile446.png>)

1 1

=e9tA

1 1

=Au1

Initial condition u(0) at t = 0

Split u(0) into eigenvectors x

u(0) = c1x1 + · · · + cnxn

![image 447](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile447.png>)

![image 448](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile448.png>)

![image 449](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile449.png>)

Each eigenvector goes its own way

Combine solutions

u(t) = c1eλ

1tx1 + · · · + cneλ

ntxn

![image 450](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile450.png>)

Special case λ1 = λ2 with one eigenvector x

u(t) = c1eλ

1tx1 + c2teλ

1tx1

Stability u(t) → 0 if all eigenvalues λ = a + ib have real part a < 0 Weak stability u(t) → steady state if one λ moves up to λ = 0 Matrix Exponential

eAt is the solution matrix eAt u(0) = u(t) eAtx = eλtx

![image 451](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile451.png>)

![image 452](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile452.png>)

![image 453](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile453.png>)

![image 454](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile454.png>)

![image 455](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile455.png>)

![image 456](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile456.png>)

###### Exponential Series eAt e

x2 2

x = 1 + x +

+ ··· +

![image 457](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile457.png>)

A2 2

xn n!

+ ··· eA = I + A +

![image 458](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile458.png>)

An n!

+ ··· +

![image 459](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile459.png>)

+ ···

![image 460](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile460.png>)

###### 6.5 Matrices in Engineering : Second differences

d2u dx2 ≈

u (x+h)−2u (x)+u (x−h) h2

du dx ≈

Second difference

Centered difference

u (x+h)−u (x−h) 2h

![image 461](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile461.png>)

![image 462](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile462.png>)

![image 463](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile463.png>)

![image 464](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile464.png>)

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦ =

Second differences with u0 = u4 = 0

2 −1 0 −1 2 −1

- u1
- u2
- u3


−d2u dx2 ≈

1 h2

1 h2

Ku

![image 465](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile465.png>)

![image 466](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile466.png>)

![image 467](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile467.png>)

0 −1 2

√2, 2, 2 + √2 Pivots

2 1

3

Determinants 2, 3, 4

Eigenvalues 2 −

![image 468](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile468.png>)

![image 469](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile469.png>)

,

![image 470](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile470.png>)

![image 471](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile471.png>)

- 2

,

4

![image 472](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile472.png>)

- 3


 ⎡ ⎣ K

⎤ ⎦

⎡ ⎣

⎤ ⎦=

x1 x2 x3

x1 x2 x3

2(x21 − x1x2 + x22 − x2x3 + x23) > 0 K is positive definite

Energy xTKx

###### Steady state

Spring forces

Balance gravity

Ku = g

Displacements u

u0 = 0

mass

mass

mass

u4 = 0

###### Oscillation

Springs pull

Masses move

Newton’s Law F = ma

Use eigenvalues of K

u0 = 0

pulling up

d2u dt2

−Ku = m

![image 473](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile473.png>)

pulling down

u4 = 0

# Part 7

# Singular Values and Vectors: Av=σu and A=UΣV T

- 7.1 Singular Vectors in U, V and Singular Values in Σ
- 7.2 Reduced SVD / Full SVD / Construct UΣV T from ATA
- 7.3 The Geometry of the SVD : Rotate – Stretch – Rotate
- 7.4 Ak is Closest to A : Principal Component Analysis PCA
- 7.5 Computing Eigenvalues of S and Singular Values of A
- 7.6 Compressing Images by the SVD
- 7.7 The Victory of Orthogonality


### Part 7:

### Singular Values and Vectors : Av=σu and A=UΣV T

- 7.1 Singular Vectors in U, V and Singular Values in Σ An example shows orthogonal vectors v going into orthogonal vectors u


Av1 =

- 3 0
- 4 5


1 1

=

3 9

and Av2 =

3 0 4 5

−1 1

= −3 1

1 1

is orthogonal to v2 = −1

3 9

is orthogonal to −3 1

v1 =

1

Divide both inputs v by √2 Divide both outputs u by √10

![image 474](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile474.png>)

![image 475](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile475.png>)

v1 v2 = u1 u2 3√5 0

Matrix form AV = UΣ

![image 476](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile476.png>)

3 0 4 5

0 √5 V and U = orthogonal matrices V TV =I UTU =I A = UΣV T v1, v2 = orthogonal basis for the row space = inputs u1, u2 = orthogonal basis for the column space = outputs σ1 = 3√5 and σ2 = √5 are the singular values of this A

![image 477](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile477.png>)

![image 478](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile478.png>)

![image 479](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile479.png>)

![image 480](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile480.png>)

![image 481](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile481.png>)

![image 482](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile482.png>)

![image 483](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile483.png>)

![image 484](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile484.png>)

46

###### 7.2 Reduced SVD / Full SVD / Construct UΣV T from ATA Reduced SVD : Stop at ur and vr Full SVD : Go on to um and vn

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

⎡ ⎣

⎤ ⎦

σ1

u1 to ur column space m × r

vT1 row

... r by r σr

A = UrΣrV Tr =

to space vTr r × n

⎡ ⎢ ⎣

⎤ ⎥ ⎦

⎡ ⎢ ⎣

⎤ ⎥ ⎦

⎡ ⎢ ⎣

⎤ ⎥ ⎦

u1 to um columns m × m

vT1 row space vTr n × n vTn nullspace

σ1

·

A = UΣV T =

σr m by n 0 0

Key ideas ATA = V ΣTUTUΣV T = V ΣTΣV T AAT = UΣΣTUT

![image 485](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile485.png>)

![image 486](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile486.png>)

![image 487](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile487.png>)

Eigenvectors ! ATAv = σ2v and AATu = σ2u n v’s and m u’s The u’s are chosen so that Avk = σkuk σ1 ≥ · · · ≥ σr > 0

![image 488](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile488.png>)

![image 489](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile489.png>)

![image 490](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile490.png>)

![image 491](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile491.png>)

![image 492](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile492.png>)

TAvk σk

![image 493](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile493.png>)

![image 494](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile494.png>)

![image 495](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile495.png>)

Avj σj

σk σj

Avk σk

![image 496](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile496.png>)

![image 497](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile497.png>)

k≤r vk and σk2 from ATA uk =

uTj uk =

vTj vk =0

=

![image 498](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile498.png>)

![image 499](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile499.png>)

![image 500](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile500.png>)

![image 501](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile501.png>)

![image 502](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile502.png>)

![image 503](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile503.png>)

![image 504](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile504.png>)

![image 505](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile505.png>)

###### SquareA

![image 506](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile506.png>)

![image 507](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile507.png>)

has |λ| ≤ σ1 |λ| ||x||=||Ax||=||UΣV Tx||=||ΣV Tx||≤σ1 ||V Tx||=σ1 ||x||

![image 508](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile508.png>)

![image 509](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile509.png>)

![image 510](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile510.png>)

⎤ ⎦ λ = 0, 0, 0

⎡ ⎣

0 1 0 0 0 8 0 0 0

A has rank r = 2 2 singular values

A = u1σ1vT1 + u2σ2vT2

A=

σ = 8, 1, (0)

- u1σ1vT1

+

- u2σ2vT2


3 2

- 1

![image 511](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile511.png>)

- 2


λ = 5, 3 σ = 3√5, √5

1 1 3 3

3 −3 −1 1

- 3 0
- 4 5


=

=A

A=

+

![image 512](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile512.png>)

![image 513](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile513.png>)

![image 514](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile514.png>)

###### 7.3 The Geometry of the SVD : Rotate – Stretch – Rotate

A

x Ax Σ

V T

U

| |σ<br><br>σ2|
|---|---|
|Stretch by Σ| |


v2

| | |
|---|---|
|T| |


σ2u2

1

v1

Rotate by V

St Rotate by U

σ1u1

###### A = (Orthogonal) (Diagonal) (Orthogonal)

a b c d

cosθ −sinθ sinθ cosθ

σ1

cosφ sinφ −sinφ cosφ

A =

=

σ2

Four numbers a, b, c, d in A produce four numbers θ, σ1, σ2, φ in the SVD

- 3 × 3: Nine numbers in A produce which 9 numbers for UΣV T ?


n × n: An orthogonal matrix comes from 12n(n − 1) simple rotations Inputs x = unit circle Outputs Ax = stretched ellipse Radius vectors v1 and v2 Axis vectors σ1u1 and σ2u2

![image 515](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile515.png>)

###### 7.4 Ak is Closest to A: Principal Component Analysis PCA

SVD A = UΣV T = u1σ1v1T + · · · + urσrvrT A has rank r

Ak = UkΣkVkT = u1σ1v1T + · · · + ukσkvkT any k ≤ r Great fact This Ak from the SVD is the closest rank k matrix to A “Eckart-Young” ||A − Ak|| ≤ ||A − B|| if B has rank k Matrix norms ||A||ℓ2 norm = σ1 ||A||Frobenius = σ12 + · · · + σr2 A0 = matrix of data A = subtract row average from each row of A0

![image 516](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile516.png>)

![image 517](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile517.png>)

![image 518](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile518.png>)

![image 519](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile519.png>)

![image 520](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile520.png>)

![image 521](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile521.png>)

![image 522](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile522.png>)

AAT n − 1

= sample covariance matrix is symmetric positive definite

- S =


![image 523](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile523.png>)

Line closest to data is u1 : The key to PCA Straight line fit using perpendicular distances

× ×

×

× ×

× × ×

×

×

×

× ××

× ×

×

× ×

u1 = eigenvector of S = first principal component = singular vector of A= captures most variance

×

×

×

×

× ×

×

×

×

×

Total variance of the data = Add the eigenvalues of S = σ12 + · · · + σr2

###### 7.5 Computing Eigenvalues of S and Singular Values of A

- Step 1 Produce zeros in the matrix S → Q−1SQ = S0 Same λ’s Q, Q1, Q2 = orthogonal matrix A → Q−1 1AQ2 = A0 Same σ’s

New S0 has only 3 nonzero diagonals A0 has only 2 nonzero diagonals

- Step 2 “QR method” uses Gram-Schmidt to orthogonalize columns S = (Orthogonal Q)(Upper triangular R) at every step


![image 524](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile524.png>)

![image 525](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile525.png>)

![image 526](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile526.png>)

Factor S0 =Q0R0 Reverse S1 =R0Q0 Repeat S1 =Q1R1 and S2 =R1Q1

![image 527](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile527.png>)

![image 528](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile528.png>)

![image 529](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile529.png>)

Amazing: The off-diagonal entries get small: Watch sin θ → − sin3 θ

1 sinθ cosθ 0 −sin2 θ

cosθ sinθ sin θ 0

cosθ −sinθ sinθ cosθ

Sk = QkRk

=

= ∗ ∗

1 sin θ cosθ 0 −sin2 θ

cosθ −sin θ sin θ cos θ

Sk+1 = RkQk

− sin3 θ ∗ Sk approaches Λ: The eigenvalues λ begin to appear on the diagonal Similar idea for SVD=Golub-Kahan algorithm:σ’s appear on the diagonal

###### 7.6 Compressing Images by the SVD

1 1 1 1 1 1

⎡

⎤

⎡

⎤

B B B B B B B B B B B B W W W W W W W W W W W W R R R R R R R R R R R R

B B W W R R

Flag with 3 stripes

Rank one matrix Great compression

=

⎢ ⎣

⎥ ⎦

⎢ ⎣

⎥ ⎦

⎡ ⎢ ⎣

⎤ ⎥ ⎦

1 0 0 0 1 1 0 0

- 1

![image 530](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile530.png>)

- 2


This has all σ > Poor compression

Triangular flag

- 1 1 1 0
- 1 1 1 1


Compress photographs https://timbaumann.info/svd-image-compression-demo/ Uncompressed image = 600 × 600 = 360, 000 pixels Compressed image UΣV T = 600 × 100 + 100 + 100 × 600 = 120, 000 Serious compression UΣV T = 600 × 20 + 20 + 20 × 600 = 24, 020 Compression is highly developed See Wikipedia for Eigenfaces

###### 7.7 The Victory of Orthogonality

- 1 Length of Qx = Length of x ||Qx||2 = ||x||2 (Qx)T(Qy) = xTy
- 2 All powers Qn and all products Q1Q2 remain orthogonal
- 3 Reflection H = I − 2uuT = orthogonal + symmetric when uTu = 1
- 4 Symmetric matrices have orthogonal eigenvectors SQ = QΛ
- 5 All matrices have orthogonal singular vectors v’s and u’s: AV = UΣ
- 6 The pseudoinverse of UΣV T is V Σ+UT Nonzeros in Σ+ are

1 σ

![image 531](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile531.png>)

- 7 Polar decomposition A = QS = (orthogonal)(symm positive definite)
- 8 Gram-Schmidt = Highly valuable A=QR = (orthogonal)(triangular)
- 9 Orthogonal functions for Fourier series f(x) = akcos kx + bksin kx


A

|columns|
|---|


u1 Av1 = σ1u1 Av2 = σ2u2

v1 rows v2

u2

null

Big picture of the SVD Orthogonal rows → Orthogonal columns

v3

# Part 8 Linear Transformations and Their Matrices

- 8.1 Examples of Linear Transformations
- 8.2 Derivative Matrix D and Integral Matrix D+
- 8.3 Basis for V and Basis for Y⇒ Matrix for T :V→Y


### Part 8:

### Linear Transformations and Their Matrices

- 8.1 Examples of Linear Transformations V and Y are vector spaces (the vectors can be matrices or functions!)


- T is a linear transformation from V to Y (inputs to outputs) Test for linearity T(cv + dw) = c T(v) + d T(w) for all v, w in V


![image 532](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile532.png>)

![image 533](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile533.png>)

![image 534](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile534.png>)

![image 535](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile535.png>)

![image 536](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile536.png>)

- Example 1 V = x-y plane Rotate the plane R2 by a fixed angle θ Straight lines rotate into straight lines (required by linearity) Center point 0=(0, 0) stays put T(0+0)=T(0)+T(0) requires T(0)=0 This T has an inverse T−1 : Rotate by −θ is another linear transformation
- Example 2 Input space V = all 3 by 3 matrices = output space Y T sets all off-diagonal entries to zero T (matrix) = (diagonal matrix) T2 will be the same as T : T is like a projection on matrix space Multiply transformations T2T1 Output space for T1 = Input space for T2 T2T1 obeys the same rule as matrix multiplication T2(T1x) = (T2T1)x
- Example 3 V = all functions a + bx + cx2 Y = all functions d + ex T(a + bx + cx2) = derivative of the input function = output b + 2cx “Derivative” is a linear transformation! Otherwise calculus would fail “Integral” is also a linear transformation on a space of functions


54

Part 8: Linear Transformations and Their Matrices 55

- 8.2 Derivative Matrix D and Integral Matrix D+ Choose basis 1, x, x2 for input space V : Quadratic functions Choose basis 1, x for output space Y: Linear functions Apply derivative transformation to the input basis v1=1, v2=x, v3=x2 Express outputs T(v1) = 0, T(v2) = 1, T(v3) = 2x in the output basis


dx dx

d dx

(x2) = 2x = 2u2 The columns of D show those derivatives with respect to the bases

= 1 = u1 T(v3) =

T(v1) = 0 T(v2) =

![image 537](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile537.png>)

![image 538](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile538.png>)

D =

0 1 0 0 0 2

d dx

= matrix form of the derivative T =

![image 539](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile539.png>)

- D times

⎡ ⎣

- a
- b
- c


⎤ ⎦ =

b 2c

tells us the outputs from the inputs a, bx, cx2

Integral transformation S from Y back to V Inputs 1, x Outputs 1, x, x2

S(1) = x = v2 S(x) = 12x2 = 12v3 Integral matrix E =

![image 540](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile540.png>)

![image 541](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile541.png>)

⎡ ⎣

- 0 0
- 1 0 0 12


![image 542](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile542.png>)

⎤ ⎦

Fundamental Theorem of Calculus : Derivative of integral of f is f

DE =

0 1 0 0 0 2

⎡ ⎣

- 0 0
- 1 0 0 12


![image 543](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile543.png>)

⎤ ⎦ =

1 0 0 1

= identity transformation on Y

ED =

⎡ ⎣

- 0 0
- 1 0 0 12


![image 544](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile544.png>)

⎤ ⎦ 0 1 0

0 0 2

=

⎡ ⎣

- 0 0 0
- 0 1 0 0 0 1


⎤ ⎦ = only a projection on V

- E =pseudoinverse D+of D Not the inverse because derivative of 1 is 0


- 8.3 Basis for V and Basis for Y⇒ Matrix for T : V→Y Every linear transformation T : V → Y can be expressed by a matrix A That matrix A depends on the basis for V and the basis for Y To construct A: Apply T to the input basis vectors v1 to vn Then T(vj) = a1jy1 + a2jy2 + · · · + amjym gives column j of A Input v = c1v1 + · · · + cnvn Output y = c1T(v1) + · · · + cnT(vn)


![image 545](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile545.png>)

![image 546](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile546.png>)

![image 547](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile547.png>)

That output y has coefficients Ac in the output basis for Y Main point! Multiplication by A copies the linear transformation T Both linear and both correct for basis ⇒ both correct for every input Change input basis to V 1, . . ., V n Change output basis to Y 1, . . ., Y m The matrix for the same T in these new bases is M = Y −1AV V = identity on input space: but basis change from v’s to V ’s Y = identity on output space: but basis change from y’s to Y ’s

![image 548](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile548.png>)

![image 549](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile549.png>)

![image 550](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile550.png>)

![image 551](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile551.png>)

![image 552](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile552.png>)

![image 553](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile553.png>)

![image 554](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile554.png>)

![image 555](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile555.png>)

# Part 9 Complex Numbers and the Fourier Matrix

- 9.1 Complex Numbers x + iy = reiθ : Unit circle r = 1
- 9.2 Complex Matrices : Hermitian S = ST and Unitary Q−1 = QT

![image 556](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile556.png>)

![image 557](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile557.png>)

- 9.3 Fourier Matrix F and the Discrete Fourier Transform
- 9.4 Cyclic Convolution and the Convolution Rule
- 9.5 FFT: The Fast Fourier Transform


✩

✬

![image 558](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile558.png>)

R = line of all real numbers −∞ < x < ∞ ↔ C = plane of all complex numbers z = x + iy

![image 559](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile559.png>)

![image 560](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile560.png>)

![image 561](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile561.png>)

|x| = absolute value of x ↔ |z| = x2 + y2 = r = absolute value (or modulus) of z

1 and −1 solve x2 = 1 ↔ z = 1,w,...,wn−1 solve zn = 1 where w = e2πi/n The complex conjugate of z = x + iy is z = x − iy. |z|2 = x2 + y2 = zz and

1 z

z |z|2

![image 562](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile562.png>)

. The polar form of z = x+iy is |z|eiθ = reiθ = r cos θ + ir sin θ. The angle has tanθ =

=

![image 563](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile563.png>)

![image 564](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile564.png>)

![image 565](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile565.png>)

![image 566](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile566.png>)

y x

. Rn: vectors with n real components ↔ Cn: vectors with n complex components length: x 2 = x21 + ··· + x2n ↔ length: z 2 = |z1|2 + ··· + |zn|2

![image 567](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile567.png>)

transpose: (AT)ij = Aji ↔ conjugate transpose: (AH)ij = Aji dot product: xTy = x1y1 + ··· + xnyn ↔ inner product: uHv = u1v1 + ··· + unvn

![image 568](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile568.png>)

![image 569](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile569.png>)

![image 570](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile570.png>)

reason for AT: (Ax)Ty = xT(ATy) ↔ reason for AH: (Au)Hv = uH(AHv) orthogonality: xTy = 0 ↔ orthogonality: uHv = 0

symmetric matrices: S = ST ↔ Hermitian matrices: S = SH S = QΛQ−1 = QΛQT(real Λ) ↔ S = UΛU−1 = UΛUH (real Λ) orthogonal matrices: QT = Q−1 ↔ unitary matrices: UH = U−1 (Qx)T(Qy) = xTy and Qx = x ↔ (Ux)H(Uy) = xHy and Uz = z

✫

✪

![image 571](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile571.png>)

### Part 9:

### Complex Numbers and the Fourier Matrix

###### 9.1 Complex Numbers x + iy = reiθ : Unit circle r = 1

Complex numbers z = x + iy x = real part y = imaginary part Magnitude |z| = r = x2 + y2 Angle tan θ =

y x

![image 572](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile572.png>)

![image 573](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile573.png>)

![image 574](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile574.png>)

![image 575](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile575.png>)

![image 576](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile576.png>)

y r

x r

![image 577](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile577.png>)

![image 578](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile578.png>)

Euler’s Formula z = reiθ = r cos θ + ir sin θ = r

+ ir

![image 579](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile579.png>)

![image 580](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile580.png>)

![image 581](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile581.png>)

Complex conjugate z = x − iy = re−iθ Then zz = x2 + y2 = r2

![image 582](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile582.png>)

![image 583](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile583.png>)

1 z

a − ib a2 + b2

z |z|2

![image 584](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile584.png>)

Add z1 + z2=z1 + z2 Multiply (z1) (z2)=z1z2 Divide

=

=

![image 585](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile585.png>)

![image 586](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile586.png>)

![image 587](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile587.png>)

![image 588](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile588.png>)

![image 589](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile589.png>)

![image 590](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile590.png>)

![image 591](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile591.png>)

![image 592](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile592.png>)

![image 593](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile593.png>)

z=1 + i=√2eiπ/4

![image 594](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile594.png>)

+i

###### Complex plane

On the circle |z| = |eiθ| = 1

π/4

Real axis

−1 +1

−π/4

Complex conjugate

Unit circle |z|=1

z=1 − i=√2e−iπ/4

![image 595](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile595.png>)

−i

![image 596](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile596.png>)

Add angles (reiθ) (Reiφ) = rR ei(θ+φ) (i)4=(eiπ/2)4 = ei2π = 1

59

###### 9.2 Complex Matrices: Hermitian S = ST and Unitary Q−1 = QT

![image 597](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile597.png>)

![image 598](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile598.png>)

Rule When you transpose, take complex conjugates: xT AT Automatic for computer systems like MATLAB and Julia

![image 599](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile599.png>)

![image 600](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile600.png>)

Inner product = Dot product = xTy = x1y1 + · · · + xnyn Length squared = ||x||2 = xTx = |x1|2 + · · · + |xn|2 = ||Rex||2 + ||Imx||2

![image 601](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile601.png>)

![image 602](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile602.png>)

![image 603](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile603.png>)

![image 604](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile604.png>)

![image 605](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile605.png>)

![image 606](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile606.png>)

![image 607](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile607.png>)

Real diagonal Sji = Sij S has real eigenvalues 8, −1 and perpendicular eigenvectors det(S − λI) = λ2 − 7λ + 10 − 3 + 3i 2 = (λ − 8) (λ + 1) (S − 8I)

![image 608](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile608.png>)

![image 609](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile609.png>)

2 3 − 3i 3 + 3i 5

= ST

Hermitian matrix S =

![image 610](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile610.png>)

![image 611](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile611.png>)

![image 612](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile612.png>)

![image 613](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile613.png>)

![image 614](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile614.png>)

1 1 + i

0 0

1 − i −1

0 0

=

(S + I)

=

Unitary matrix Orthonormal columns Q =

1 √3

1 1 − i 1 + i −1 QT = Q−1 ||Qz|| = ||z|| |λ| = 1

![image 615](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile615.png>)

![image 616](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile616.png>)

![image 617](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile617.png>)

![image 618](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile618.png>)

![image 619](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile619.png>)

![image 620](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile620.png>)

![image 621](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile621.png>)

![image 622](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile622.png>)

![image 623](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile623.png>)

F √N

is the most important unitary matrix

The Fourier matrix

![image 624](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile624.png>)

![image 625](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile625.png>)

###### 9.3 Fourier Matrix F and the Discrete Fourier Transform

⎡ ⎢ ⎣

⎤ ⎥ ⎦ DFT Matrix F4 = powers of −i

1 1 1 1 1 i i2 i3 1 i2 i4 i6 1 i3 i6 i9

Fourier Matrix F4 =

![image 626](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile626.png>)

![image 627](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile627.png>)

![image 628](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile628.png>)

![image 629](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile629.png>)

Replace i = e2πi/4 by w = e2πi/N

FN and FN N by N matrices

![image 630](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile630.png>)

![image 631](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile631.png>)

![image 632](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile632.png>)

Fjk = wjk = e2πijk/N Columns k = 0 to N − 1

![image 633](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile633.png>)

![image 634](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile634.png>)

![image 635](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile635.png>)

![image 636](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile636.png>)

![image 637](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile637.png>)

![image 638](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile638.png>)

i

w

w3

w = e2πi/8 w8 = 1

−1 1 = w8

1 + w + w2 + ··· + wN−1 = 0

w5 w7 = w1

![image 639](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile639.png>)

![image 640](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile640.png>)

FNFN = NI Then FN/√N is a unitary matrix. It has orthonormal columns N = 2

![image 641](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile641.png>)

![image 642](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile642.png>)

![image 643](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile643.png>)

![image 644](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile644.png>)

![image 645](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile645.png>)

![image 646](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile646.png>)

![image 647](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile647.png>)

![image 648](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile648.png>)

2 0 0 2

1 1 1 −1

![image 649](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile649.png>)

F2F2 =

= NI

F2 =

- w = eπi = −1


Discrete Fourier Transform f to c c = FN−1f Inverse Fourier Transform c to f f = FNc

###### 9.4 Cyclic Convolution and the Convolution Rule

c = (1, 2, 3) Convolution c ∗ d = (5, 10, 19, 8, 12) 1 2 3 d = (5,0,4) Cyclic c ∗ d = (5 + 8,10 + 12,19) 5 0 4 (1 + 2x + 3x2) (5 + 4x2) = 5 + 10x + 19x2 + 8x3 + 12x4 4 8 12

![image 650](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile650.png>)

- x3 = 1 for cyclic (5 + 8) + (10 + 12)x + 19x2 5 10 15 5 10 19 8 12


![image 651](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile651.png>)

⎡ ⎣

⎤ ⎦ D=

⎡ ⎣

⎤ ⎦ CD =

⎡ ⎣

⎤ ⎦

1 3 2 2 1 3 3 2 1

5 4 0 0 5 4 4 0 5

13 19 22 22 13 19 19 22 13

Convolution matrices Constant diagonals

C =

DC =

Eigenvectors of C and D = columns of the Fourier matrix F Eigenvalues of C = F−1c Eigenvalues of D = F−1d

![image 652](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile652.png>)

![image 653](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile653.png>)

![image 654](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile654.png>)

![image 655](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile655.png>)

###### Convolve vectors Multiply transforms

Convolution Rule F(c ∗ d) = (Fc) .∗ (Fd)

![image 656](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile656.png>)

![image 657](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile657.png>)

![image 658](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile658.png>)

![image 659](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile659.png>)

![image 660](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile660.png>)

![image 661](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile661.png>)

![image 662](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile662.png>)

###### x . ∗ y = (x1y1, . . ., xnyn) Key to Signal Processing

![image 663](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile663.png>)

![image 664](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile664.png>)

![image 665](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile665.png>)

![image 666](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile666.png>)

###### 9.5 FFT: The Fast Fourier Transform

Direct matrix multiplication of c by FN needs N2 multiplications FFT factorization with many zeros :

- 1

![image 667](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile667.png>)

- 2


N log2 N multiplications

N = 210 = 1024 log2 N = 10 1 million reduced to 5000

- Step 1 of the FFT : From 1024 to 512 (Cooley-Tukey)

F1024 =

I D I −D

F512 0 0 F512

P1024

Permutation P1024 puts columns 0, 2, . . ., 1022 ahead of 1, 3, . . ., 1023 Two zero blocks reduce the computing time nearly by 50%

- Step 2 of the FFT : 512 to 256 (same factorization of F512) Recursion continues to small N : log2 N steps to Fast Transform Each step has N multiplications from the diagonal matrices D One overall permutation = product of the P’s FFTW is hardwired in many computers/bases other than 2


# Part 10 Learning from Data by Gradient Descent

- 10.1 Learning Function F(x, v0): Data v0 and Weights x
- 10.2 Counting Flat Pieces in the Graph of F
- 10.3 Minimizing the Loss: Stochastic Gradient Descent
- 10.4 Slow Convergence with Zigzag: Add Momentum
- 10.5 Convolutional Neural Nets : CNN in 1D and 2D
- 10.6 Backpropagation : Chain Rule for ∇F


### Part 10:

### Learning from Data by Gradient Descent

###### 10.1 Learning Function F(x, v0): Data v0 and Weights x

Training data = p features for N samples = N vectors v0 Each of those N vectors enters level zero of the neural net Level k from k − 1 : Multiply each vector by Ak, add bk, apply ReLU

![image 668](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile668.png>)

![image 669](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile669.png>)

![image 670](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile670.png>)

vk = Fk(vk−1) = ReLU(Akvk−1 + bk) ReLU applies to each component of each vector: ReLU(y) = max(y, 0)

![image 671](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile671.png>)

![image 672](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile672.png>)

![image 673](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile673.png>)

ReLU = ramp function = Rectified Linear Unit

ReLU(y)

y

This gives the nonlinearity that learning functions need Levels 0 to L Output vL = FL(. . .(F2(F1(v0)))) = F(v0) F(x, v0) = Composition of L piecewise linear Fk : F is piecewise linear Each level contributes a weight matrix Ak and a vector bk to x

![image 674](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile674.png>)

![image 675](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile675.png>)

![image 676](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile676.png>)

![image 677](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile677.png>)

![image 678](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile678.png>)

###### Neural Net (Av)1 [(Av + b)1]+ One hidden layer

ReLU ReLU ReLU ReLU

pq + 2q = 20 weights

v1

Inputs C[Av + b]+ = w

vp

r(4, 3) = 15 linear pieces in the graph of w = F(v)

p=3, q=4 (Av)q [(Av + b)q]+

65

###### 10.2 Counting Flat Pieces in the Graph of F

The weight matrices Ak and bias vectors bk produce F = learning function Each application of ReLU creates a fold in the graph of F

4 1a 3a 2a 1b 2b 3b

N = 3 folds in p = 2 dimensions

H

Start with 2 folds ← r(2, 2) = 4 Add new fold H

← r(2, 1) = 3 Total 7 regions

The r(2, 1) = 3 pieces of the new fold H create new regions 1b, 2b, 3b. Then the count becomes r(3, 2) = 4+3 = 7 flat regions in the continuous piecewise linear surface v2 = F(v0). A fourth fold would cross all three existing folds and create 4 new regions, so r (4, 2) = 7 + 4 = 11.

The count r of linear pieces of F will follow from the recursive formula r(N, p) = r(N − 1, p) + r(N − 1, p − 1)

![image 679](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile679.png>)

![image 680](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile680.png>)

![image 681](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile681.png>)

![image 682](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile682.png>)

![image 683](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile683.png>)

![image 684](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile684.png>)

![image 685](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile685.png>)

![image 686](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile686.png>)

![image 687](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile687.png>)

Theorem For v in Rp, suppose the graph of F(v) has folds along N hyperplanes H1, . . ., HN. Those come from ReLU at N neurons. Then the number of regions bounded by the N hyperplanes is r(N, p):

![image 688](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile688.png>)

![image 689](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile689.png>)

N 0

N 1

N p

r(N, p) =

+

+ · · · +

.

These binomial coefficients are

![image 690](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile690.png>)

![image 691](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile691.png>)

N ! i!(N − i) !

N i

N 0

N i

with 0 !=1 and

=1 and

=0 for i>N.

=

![image 692](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile692.png>)

![image 693](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile693.png>)

With more layers: N folds from N ReLU’s: still ≈ r(N, p) ≈ cNp pieces

###### 10.3 Minimizing the Loss: Stochastic Gradient Descent

The gradient of a function F(x1, . . ., xp) is a vector ∇F = grad F ∇F = (∂F/∂x1, . . ., ∂F/∂xn) points in the steepest direction for F(x) The graph of y = F(x) = F(x1, . . ., xN) is a surface in N + 1 dimensions The graph of F = x21 + x22 + 5 is a bowl in 2 + 1 = 3 dimensions Minimum of F = ||x||2 + 5 is Fmin = 5 at the point x = arg min F = 0 We want the minimizing point x = arg min F for a complicated F(x) Gradient descent starts from a point x0. Go down along the gradient ∇F(x0) Stop at a point x1=x0 − s∇F(x0). Stepsize=learning rate=s=maybe .001 Recompute the gradient ∇F(x1) at the new point x1

![image 694](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile694.png>)

![image 695](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile695.png>)

![image 696](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile696.png>)

At every step follow the gradient ∇F(xk) to xk+1 = xk − sk∇F(xk) Big Problem 1 Many unknowns x1 to xN : all weights in all L layers Big Problem 2 F(x) = sum of errors in all training samples: many terms

![image 697](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile697.png>)

![image 698](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile698.png>)

![image 699](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile699.png>)

Error Square loss

output layerL −

known output

2

###### or “Cross-entropy loss”

Solution 1 Use error in only one randomly chosen sample / one v0 Solution B Use sum of errors in only B random samples: minibatch Stochastic gradient descent has new sampling at every step. Successful

###### 10.4 Slow Convergence with Zigzag: Add Momentum

Test example: Minimize F(x, y) = 12(x2 + by2) with small b > 0 Gradient ∇F = (x, by). Exact search (xk+1, yk+1) = (xk, yk) − (best s)∇F

![image 700](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile700.png>)

![image 701](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile701.png>)

![image 702](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile702.png>)

![image 703](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile703.png>)

k

k

2k

![image 704](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile704.png>)

![image 705](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile705.png>)

b − 1 b + 1

1 − b 1 + b

1 − b 1 + b

xk = b

yk =

F(xk, yk) =

F(b, 1)

![image 706](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile706.png>)

![image 707](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile707.png>)

![image 708](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile708.png>)

![image 709](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile709.png>)

2

1 − b 1 + b

is near 1 for small b: Slow convergence ! The path zig-zags across a narrow valley: moves slowly down to (0, 0) Heavy ball Add momentum Direction zk+1 remembers zk

Crucial ratio

![image 710](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile710.png>)

![image 711](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile711.png>)

![image 712](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile712.png>)

![image 713](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile713.png>)

![image 714](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile714.png>)

![image 715](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile715.png>)

(x, y)k+1 = (x, y)k − szk zk+1 − ∇F(x, y)k+1 = βzk

√b 1 + √b

![image 716](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile716.png>)

Optimal s Optimal β

![image 717](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile717.png>)

1 −

1 − b 1 + b

changes to

give fast descent : ratio

![image 718](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile718.png>)

![image 719](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile719.png>)

![image 720](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile720.png>)

1 100

b =

![image 721](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile721.png>)

1 − b 1 + b

![image 722](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile722.png>)

2

=

.99 1.01

![image 723](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile723.png>)

2

≈ .96 changes to

0.9 1.1

![image 724](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile724.png>)

2

≈ .67 !

ADAM Gk combines all earlier gradients by Gk = δGk−1 + (1 − δ)∇F(xk) Question Why do the weights (matrices Ak) work well for unseen data ?

###### 10.5 Convolutional Neural Nets: CNN in 1D and 2D

⎡ ⎢ ⎣

Convolution matrix = Moving average A has constant diagonals

- 1

![image 725](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile725.png>)

- 2


A =

- 1

![image 726](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile726.png>)

- 2


- 1

![image 727](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile727.png>)

- 2


in each window

Sliding window: same weights

,

|1 2 3 4 5 6 7 8 9|
|---|


2D Convolution for Images Windows move across and down Nine 3 × 3 windows in 5 × 5 square Center points are marked 1 to 9 Only 32 = 9 weights to choose

- 1

![image 728](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile728.png>)

- 2


- 1

![image 729](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile729.png>)

- 2


- 1

![image 730](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile730.png>)

- 2


- 1

![image 731](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile731.png>)

- 2


- 1

![image 732](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile732.png>)

- 2


⎤ ⎥ ⎦

A convolutional filter treats all positions the same

- 1. Many weights repeated—distant weights are zero
- 2. 32 = 9 weights copied in every window
- 3. No reason to treat positions differently—“shift invariant”


Recognizing digits (like Zip codes) in MNIST : Basic test data Max-pooling Reduce dimensions Take max from each block of outputs Softmax Convert outputs wk to probabilities pk = ew

/ ew

k

k

Residual network Add skip connections that jump several layers Batch normalization Reset the input variance at each new layer

###### 10.6 Backpropagation: Chain Rule for ∇F

F(x)= minimum ∇F = partial derivatives ∂ errors / ∂ weights=zero

dF2 dF1

dF1 dx

d dx

Chain rule

F2(F1(x)) =

(F1(x))

(x)

![image 733](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile733.png>)

![image 734](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile734.png>)

![image 735](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile735.png>)

Multivariable chain rule

∂w ∂u

=

![image 736](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile736.png>)

∂w ∂v

![image 737](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile737.png>)

∂v ∂u

![image 738](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile738.png>)

L layers in chain Multiply L matrices

⎡

⎡

⎤

⎤

∂w1 ∂v1 · · ·

∂v1 ∂u1 · · ·

∂w1 ∂vn

∂v1 ∂um

![image 739](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile739.png>)

![image 740](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile740.png>)

![image 741](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile741.png>)

![image 742](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile742.png>)

∂v ∂u

∂w ∂v

· · ·

· · ·

=

=

⎢ ⎣

⎢ ⎣

⎥ p × n n × m ⎦

⎥ ⎦

![image 743](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile743.png>)

![image 744](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile744.png>)

∂wp ∂vn

∂vn ∂um

∂wp ∂v1 · · ·

∂vn ∂u1 · · ·

![image 745](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile745.png>)

![image 746](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile746.png>)

![image 747](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile747.png>)

![image 748](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile748.png>)

At each layer Derivatives before ReLU

∂wi ∂Ajk

∂wi ∂bj

= δij = 0 or 1

= δijvk Product of matrices ABC AB first or BC first ? Forward or back ? For ∇F in deep learning, going backward is faster: Reverse mode BC first Example A=m × n B=n × p C =p × 1 vector Don’t multiply AB ! Backpropagation = Automatic Differentiation = the key to speed

w = Av + b

![image 749](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile749.png>)

![image 750](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile750.png>)

# Part 11 Basic Statistics : Mean, Variance, Covariance

- 11.1 Mean and Variance: Actual and Expected
- 11.2 Probability Distributions : Binomial, Poisson, Normal
- 11.3 Covariance Matrices and Joint Probabilities
- 11.4 Three Basic Inequalities of Statistics
- 11.5 Markov Matrices and Markov Chains


### Part 11:

### Basic Statistics : Mean, Variance, Covariance

###### 11.1 Mean and Variance : Actual and Expected

The sample mean µ is the average of outputs from N trials The expected mean m is based on probabilities p1, . . ., pn of outputs x1, . . ., xn

![image 751](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile751.png>)

![image 752](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile752.png>)

![image 753](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile753.png>)

Expected value m = E[x] = p1x1 + · · · + pnxn Law of Large Numbers: With probability 1, sample mean → m as N →∞ The sample variance measures the spread around the sample mean µ

![image 754](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile754.png>)

![image 755](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile755.png>)

![image 756](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile756.png>)

2

1 N − 1

(x1 − µ)2 + · · · + (xN − µ)

S2 =

![image 757](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile757.png>)

The variance is the expected value of (x − m)2 based on probabilities

![image 758](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile758.png>)

![image 759](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile759.png>)

![image 760](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile760.png>)

σ2 = E[(x − m)2] = p1(x1 − m)2 + · · · + pn (xn − m)2 Second formula for this important number: σ2 = pi x2i − m2 Fair coin flip x=0 or 1, p1=p2= 12 : Mean m= 12 Variance σ2= 12−14 = 14 Continuous probability distributions: Sums change to integrals

![image 761](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile761.png>)

![image 762](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile762.png>)

![image 763](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile763.png>)

![image 764](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile764.png>)

![image 765](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile765.png>)

![image 766](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile766.png>)

![image 767](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile767.png>)

![image 768](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile768.png>)

![image 769](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile769.png>)

![image 770](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile770.png>)

![image 771](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile771.png>)

p(x) dx=1 m= x p(x) dx σ2= (x−m)2 p(x) dx

![image 772](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile772.png>)

![image 773](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile773.png>)

![image 774](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile774.png>)

72

###### 11.2 Probability Distributions : Binomial, Poisson, Normal

###### 1 Binomial: pk,n = probability of k heads in n trials (coin flips)

n! k! (n − k)!

p1,1 = p pn,n = pn pk,n =

pk(1 − p)n−k (0 ! = 1)

![image 775](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile775.png>)

Mean m in n trials = np Variance σ2 in n trials = np (1 − p)

###### 2 Poisson: Rare events p → 0, many trials n → ∞ Keep np=λ constant

n

λk k!

λ n

→e−λ k successes pk,n→

No successes p0,n=(1 − p)n= 1 −

e−λ

![image 776](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile776.png>)

![image 777](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile777.png>)

Poisson mean = λ variance σ2 = λ Limits of binomial np and np (1 − p)

![image 778](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile778.png>)

![image 779](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile779.png>)

![image 780](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile780.png>)

1 √2π σ

![image 781](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile781.png>)

![image 782](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile782.png>)

2/2σ2

e−(x − m)

###### 3 Normal distribution: N(m, σ2) has p(x) =

![image 783](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile783.png>)

![image 784](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile784.png>)

![image 785](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile785.png>)

1 √2π

e−x2/2

Bell-shaped curve / Symmetric around mean / Standard N(0, 1) is

![image 786](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile786.png>)

![image 787](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile787.png>)

x − m σ

Shifted and scaled X =

Centered and normalized Central Limit Theorem for any distribution p(x) Average many samples The probabilities for the average X of X1 to XM approaches N(0, 1) as M → ∞ Normal p(x) for n variables Means m = (m1, . . ., mn) Covariance matrix V

![image 788](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile788.png>)

![image 789](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile789.png>)

1 √2π

e−(x−m)TV −1(x−m)/2

p(x) = p(x1, . . ., xn) =

n √det V

![image 790](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile790.png>)

![image 791](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile791.png>)

![image 792](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile792.png>)

###### 11.3 Covariance Matrices and Joint Probabilities

M experiments at once M = 2 for (age x, height y) Mean m = (mx, my) = (average age, average height)

![image 793](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile793.png>)

![image 794](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile794.png>)

![image 795](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile795.png>)

Joint probabilities pij = probability that age = i and height = j

![image 796](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile796.png>)

![image 797](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile797.png>)

![image 798](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile798.png>)

pi =

j

pij = probability that age = i allowing all heights j

Expected value of (x − mx)2 = σ112 = pi (xi − mx)2 = usual variance Expected value of (x−mx)(y−my)=σ12=

pij(xi−mx)(yj−my)

i j

###### Covariance matrix V =

i j

pij

(xi−mx)2 (xi−mx)(yj−my) (xi−mx)(yj−my) (yj−my)2

V = sum of positive semidefinite rank 1 matrices = semidefinite or definite V is positive definite unless age tells you the exact height (dependent case) V is a diagonal matrix if age and height are independent : covariance = 0

Coin flip

Glue 2 coins together V =

Separate the coins V =

1/4 1/4 1/4 1/4

1/4 0 0 1/4

=

dependent case: semidefinite V

=

independent: diagonal V

###### 11.4 Three Basic Inequalities of Statistics

###### Markov’s inequality when x ≥ 0 : No negative samples

![image 799](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile799.png>)

![image 800](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile800.png>)

![image 801](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile801.png>)

mean m a Suppose a = 3 and mean m = xipi = 0p0 + 1p1 + 2p2 + · · · Markov’s inequality says probability p3 + p4 + p5+· · · ≤

E[x] a

![image 802](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile802.png>)

![image 803](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile803.png>)

The probability of x ≥ a is at most

=

![image 804](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile804.png>)

![image 805](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile805.png>)

![image 806](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile806.png>)

m 3 Write m = p1 + 2p2 + 3(p3 + p4 + p5 + · · · ) + p4 + 2p5 + · · · No negative terms so m ≥ 3(p3 + p4 + p5 + · · ·) THIS IS MARKOV

![image 807](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile807.png>)

![image 808](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile808.png>)

![image 809](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile809.png>)

![image 810](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile810.png>)

σ2 a2

![image 811](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile811.png>)

![image 812](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile812.png>)

Chebyshev’s inequality The probability of |x − m| ≥ a is at most

![image 813](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile813.png>)

![image 814](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile814.png>)

Proof Apply Markov’s inequality to the new variable y = |x − m|2 The mean value E[y] for y is the variance σ2 for x Apply Markov! The probability of y ≥ a2 is at most

E[y] a2

σ2 a2

=

![image 815](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile815.png>)

![image 816](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile816.png>)

Chernoff’s inequality S = X1 + · · · + Xn independent random variables What is the probability that S is far from its mean S ?

![image 817](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile817.png>)

![image 818](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile818.png>)

![image 819](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile819.png>)

![image 820](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile820.png>)

![image 821](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile821.png>)

![image 822](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile822.png>)

![image 823](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile823.png>)

Prob S ≥ (1 + δ)S ≤ e−Sδ2/(2+δ) Exponential dropoff ! Prob S ≤ (1 − δ)S ≤ e−Sδ2/2 Bound for 2δ = (Bound for δ)4

![image 824](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile824.png>)

![image 825](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile825.png>)

![image 826](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile826.png>)

![image 827](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile827.png>)

![image 828](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile828.png>)

![image 829](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile829.png>)

Reason : A large sum S usually needs several Xi to be large / unlikely!

###### 11.5 Markov Matrices and Markov Chains

Markov matrix All Mij ≥ 0 All columns add to 1

Perron-Frobenius Eigenvalues of M

|other λ |< 1 if all Mij > 0 |other λ |≤ 1 if all Mij ≥ 0

λmax = 1

Markov chain pn+1 = Mpn Probabilities at times n + 1 and n

M =

0.8 0.3 0.2 0.7

- 1

![image 830](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile830.png>)

- 2


has λ = 1 and λ =

Mn has λ = 1 and λ =

1 2

![image 831](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile831.png>)

n

Rental cars in Chicago Rental cars in Denver n + 1 = M

in Chicago in Denver n yn+1 = Myn

Start in Chicago y0 =

100 0

y1 =

80 20

y2 =

70 30

y3 =

65 35

Start in Denver y0 =

0 100

y1 =

30 70

y2 =

45 55

y∞ =

60 40

Steady state from every start : Eigenvector of M for λ = 1 is

60 40

Other eigenvalue λ =

1 2

: Distance to

![image 832](<4d876a9159e32543eb0d73b4d4382f4c_MIT18_06S10ZoomNotes_images/imageFile832.png>)

60 40

is halved at every step

MIT OpenCourseWare https://ocw.mit.edu/

18.06 Linear Algebra

Spring 2010

For information about citing these materials or our Terms of Use, visit: https://ocw.mit.edu/terms.

