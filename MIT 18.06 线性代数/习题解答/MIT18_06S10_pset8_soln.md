---
title: pset8_soln
tags: [MIT-18.06, 线性代数, 习题解答]
category: MIT 18.06 线性代数
status: done
created: 2026-06-25
type: pset
pset: 8
---
18.06 PSET 8 SOLUTIONS

APRIL 15, 2010

![image 1](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile1.png>)

![image 2](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile2.png>)

![image 3](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile3.png>)

Problem 1. (§6.3, #14) The matrix in this question is skew-symmetric (AT = −A): ⎡ ⎤ ′

0 c −b u1 = cu2 − bu3 du ′

= ⎣−c 0 a ⎦ u oru2 = au3 − cu1 dt

![image 4](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile4.png>)

b −a 0 u′3 = bu1 − au2

- (a) The derivative of u(t) 2 = u12 + u22 + u33 is 2u1u1′ + 2u2u2′ + 2u3u3′ . Substitute u1′ ,u2′ ,u3′ to get zero. Then u(t) 2 stays equal to u(0) 2.
- (b) When A is skew-symmetric, Q = eAt is orthogonal. Prove QT = e−At from the series for Q = eAt. Then QTQ = I.


![image 5](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile5.png>)

Solution. (4 points)

- (a) 2u1u′1 + 2u2u′2 + 2u3u′3 = 2u1(cu2 − bu3) + 2u2(au3 − cu1) + 2u3(bu1 − au2) = 0.
- (b) The important points are that (An)T = (AT)n = (−A)n, and that we can take transpose termwise


in a sum:

T QT =

∞

∞

∞

tn

tn

tn

(An)T

= e−At. n=0 n! n=0 n! n=0 n!

(−A)n

An

=

=

![image 6](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile6.png>)

![image 7](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile7.png>)

![image 8](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile8.png>)

Then,

QTQ = e−AteAt = e0 = I

because A and −A commute (but I don’t think the problem intended for you to have to actually check this!).

![image 9](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile9.png>)

![image 10](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile10.png>)

![image 11](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile11.png>)

1 3

as SΛS−1. Multiply SeΛtS−1 to find the matrix exponential 0 0

Problem 2. (§6.3, #24) Write A =

eAt. Check eAt and the derivative of eAt when t = 0. Solution. (4 points)

![image 12](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile12.png>)

and S = −1 1 . 0 3 0 1

1 0

![image 13](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile13.png>)

![image 14](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile14.png>)

Λ = 2 2

Then,

t e3 t et SeΛtS−1 =

−

e 2

![image 15](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile15.png>)

![image 16](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile16.png>)

2

3

t

0 e This is the identity matrix when t = 0, as it should be.

The derivative matrix is

et 3/2e3t − 1/2et 0 3e3t

which is equal to A when t = 0, as it should be.

![image 17](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile17.png>)

![image 18](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile18.png>)

![image 19](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile19.png>)

Problem 3. (§6.3, #28) Centering y ′′ = −y in Example 3 will produce Yn+1 − 2Yn + Yn−1 = −(Δt)2Yn. This can be written as a one-step difference equation for U = (Y,Z):

Yn+1 = Yn + ΔtZn 1 0 Yn+1 1 Δt Yn

= . Zn+1 = Zn − ΔtYn+1 Δt 1 Zn+1 0 1 Zn

Invert the matrix on the left side to write this as Un+1 = AUn. Show that detA = 1. Choose the large time step Δt = 1 and find the eigenvalues λ1 and λ2 = λ1 of A:

![image 20](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile20.png>)

1

1

has |λ1| = |λ2| = 1. Show that A6 is exactly I.

A =

−

1

0

After 6 steps to t = 6, U6 equals U0. The exact y = cost returns to 1 at t = 2π. Solution. (12 points) We have

![image 21](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile21.png>)

1 0 −1 1 0 1 0 1 Δt 1 Δt Δt 1

=

and so A =

=

−Δt 1 − (Δt)2

−Δt 1

−Δt 1 0 1

Clearly detA = 1: it is the product of two matrices that are triangular with ones on the diagonal, and so each have determinant 1.

1

1

. The eigenvalues are the roots of the polynomial λ2 −λ+1 = 0:

For Δt = 1, the matrix becomes

−

1 0

1 + i√3 1 − i√3 λ1 = and λ2 = = λ1. 2 2

![image 22](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile22.png>)

![image 23](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile23.png>)

![image 24](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile24.png>)

![image 25](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile25.png>)

![image 26](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile26.png>)

These numbers are actually pretty special: Since λ2 = λ−1, they satisfy λ3 = λ2 −λ = −1 and so λ6 = 1. Since λ1 = λ2, there is a basis v1,v2 consisting of eigenvectors for A. So to check that A6 = I, it is enough

to check this on the basis v1 and v2. But, A6v1 = λ61v1 = v1 and A6v2 = λ62v2 = v2! (I don’t think there was a question in the last sentence...)

![image 27](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile27.png>)

![image 28](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile28.png>)

![image 29](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile29.png>)

Problem 4. (§6.3, #29) The centered choice (leapfrog method) in Problem 28 is very successful for small time steps Δt. But find the eigenvalues of A for Δt = √2 and 2:

![image 30](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile30.png>)

1 √2 1 2 A = and A =

![image 31](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile31.png>)

√2 −1 −2 −3

![image 32](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile32.png>)

−

Both matrices have |λ| = 1. Compute A4 in both cases and find the eigenvectors of A. That value Δt = 2 is at the border of instability. Time steps Δt > 2 will lead to |λ| > 1, and the powers in Un = AnU0 will explode.

Note You might say that nobody would compute with Δt > 2. But if an atom vibrates with y′′ = −1000000y, then Δt > .0002 will give instability. Leapfrog has a very strict stability limit. Yn+1 = Yn + 3Zn and Zn+1 = Zn − 3Yn+1 will explode because Δt = 3 is too large.

![image 33](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile33.png>)

Solution. (12 points) For Δt = √2, the eigenvalues are the roots of λ2 + 1 = 0, that is ±i . For Δt = 2, the eigenvalues are the roots of λ2 + 2λ + 1 = 0, that is −1 (with algebraic multiplicity two).

![image 34](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile34.png>)

![image 35](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile35.png>)

![image 36](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile36.png>)

![image 37](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile37.png>)

![image 38](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile38.png>)

![image 39](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile39.png>)

![image 40](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile40.png>)

![image 41](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile41.png>)

![image 42](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile42.png>)

In the first case, A4 = I (for the same reason as in the previous problem, or just multiply it out). The eigenvectors of A (for i,−i respectively) are (multiples of)

1 − i

1 + i

√2i √2i In the second case, we don’t get distinct eigenvectors and have to multiply it out:

. −

and v2 =

v1 =

![image 43](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile43.png>)

![image 44](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile44.png>)

A4 −7 −8

= .

8 9 The eigenvectors of A for λ = −1 are (multiples of)

1 −1

(Note that the algebraic multiplicity of λ = 0 is two, while the geometric multiplicity is one: That is, there is a one-dimensional space of eigenvectors.)

![image 45](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile45.png>)

![image 46](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile46.png>)

![image 47](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile47.png>)

Problem 5. (§6.3, #30) Another good idea for y ′′ = −y is the trapezoidal method (half forward/half back): This may be the best way to keep (Yn,Zn) exactly on a circle.

1 Δt/2 Yn Δt/2 1 Zn+1 −Δt/2 1 Zn

1 −Δt/2 Yn+1

Trapezoidal

=

- (a) Invert the left matrix to write this equation as Un+1 = AUn. Show that A is an orthogonal matrix: ATA = I. These points Un never leave the circle. A = (I−B)−1(I+B) is always an orthogonal matrix if BT = −B.
- (b) (Optional MATHLAB) Take 32 steps from U0 = (1,0) to U32 with Δt = 2π/32. Is U32 = U0? I think there is a small error.


![image 48](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile48.png>)

Solution. (12 points)

- (a) I get

1 −Δt/2 −1 (Δt)42+4 (Δ2tΔ)2t+4 (Δ4−t(Δ)2+4t)2 (Δ 4tΔ)2t+4 Δt/2 1

= 2Δt 4 and A = 4Δt 4−(Δt)2

− (Δt)2+4 (Δt)2+4 −(Δt)2+4 (Δt)2 +4 It’s an annoying computation to check directly that ATA = I, but it works.

- (b) It’s pretty close (approx. (0.9992,0.0401))....


![image 49](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile49.png>)

![image 50](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile50.png>)

![image 51](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile51.png>)

![image 52](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile52.png>)

![image 53](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile53.png>)

![image 54](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile54.png>)

![image 55](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile55.png>)

![image 56](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile56.png>)

![image 57](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile57.png>)

![image 58](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile58.png>)

![image 59](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile59.png>)

Problem 6. (§6.4, #7)

1 b

- (a) Find a symmetric matrix that has a negative eigenvalue. b 1
- (b) How do you know it must have a negative pivot?
- (c) How do you know it can’t have two negative eigenvalues?


![image 60](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile60.png>)

Solution. (4 points)

- (a) The eigenvalues of that matrix are 1±b. So take any b > 1 (or b < −1). In this case, the determinant is 1 − b2 < 0.
- (b) We saw in the book that the signs of the pivots coincide with the signs of the eigenvalues. (Alternatively, the product of the pivots is the determinant, which is negative in this case. So, precisely one of the two pivots must be negative.)
- (c) The product of the eigenvalues equals the determinant, which is negative in this case. Two negative numbers cannot have a negative product!


![image 61](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile61.png>)

![image 62](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile62.png>)

![image 63](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile63.png>)

Problem 7. (§6.4, #10) Here is a quick “proof” that the eigenvalues of all real matrices are real: xTAx False proof Ax = λx gives x TAx = λx Tx so λ = is real.

![image 64](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile64.png>)

xTx Find the flaw in this reasoning—a hidden assumption that is not justified. You could test those steps on the 90-degree rotation matrix [0,−1;1,0] with λ = i and x = (i,1).

![image 65](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile65.png>)

Solution. (4 points) The vector x doesn’t have real components. So, xTx can be zero and neither numerator nor denominator is obviously real...

![image 66](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile66.png>)

![image 67](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile67.png>)

![image 68](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile68.png>)

Problem 8. (§6.4, #23) Which of these classes of matrices do A and B belong to: Invertible, orthogonal, projection, permutation, diagonalizable, Markov?

⎡ ⎤ ⎡ ⎤ 0 0 1 1 1 1

1 A = ⎣0 1 0⎦ B = ⎣1 1 1⎦ . 3 1 0 0 1 1 1

![image 69](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile69.png>)

Which of these factorizations are possible for A and B: LU, QR, SΛS−1, QΛQT?

Solution. (4 points) One at a time:

- (a) Matrix A is invertible, orthogonal, a permutation matrix, diagonalizable, and Markov! (So everything but a projection...)

Let’s see why: A satisfies A2 = I and A = AT, and so also AAT = I. This means it is invertible, symmetric, and orthogonal. Since it is symmetric, it is diagonalizable (with real eigenvalues!). It is a permutation matrix by just looking at it. It is Markov since the columns add to 1 (just by looking at it), or alternatively because every permutation matrix is. It is not a projection since A2 = I = A.

All of the factorizations are possible for it: LU and QR are always possible, SΛS−1 is possible since it is diagonalizable, and QΛQT is possible since it is symmetric.

- (b) Matrix B is a projection, diagonalizable, and Markov. It is not invertible, not orthogonal, and not a permutation.


Let’s see why: B is a projection since B2 = B, it is symmetric and thus diagonalizable, and it’s Markov since the columns add to 1. It is not invertible since the columns are visibly linearly dependent, it is not orthogonal since the columns are far from orthonormal, and it’s clearly not a permutation.

All the factorizations are possible for it: LU and QR are always possible, SΛS−1 is possible since it is diagonalizable, and QΛQT is possible since it is symmetric.

![image 71](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile71.png>)

![image 72](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile72.png>)

![image 73](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile73.png>)

Problem 9. (§6.4, #28) For complex matrices, the symmetry AT = A that produces real eigenvalues changes to AT = A. From det(A − λI) = 0, find the eigenvalues of the 2 by 2 “Hermitian” matrix

![image 74](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile74.png>)

A = 4 2 + i = AT 2 − i 0

![image 75](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile75.png>)

To see why eigenvalues are real when AT = A, adjust equation (1) of the text to Ax = λx.

![image 76](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile76.png>)

![image 77](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile77.png>)

![image 78](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile78.png>)

![image 79](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile79.png>)

![image 80](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile80.png>)

Transpose to x TAT = x Tλ. With AT = A, reach equation (2): λ = λ. Solution. (12 points) We solve λ2 − 4λ − 5 = 0 to find λ = −1 or λ = 5.

![image 81](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile81.png>)

![image 82](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile82.png>)

![image 83](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile83.png>)

![image 84](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile84.png>)

![image 85](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile85.png>)

![image 86](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile86.png>)

![image 87](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile87.png>)

Now let’s do the proof:

λx Tx = x TAx T = x TATx = x TAx = λx Tx.

![image 88](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile88.png>)

![image 89](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile89.png>)

![image 90](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile90.png>)

![image 91](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile91.png>)

![image 92](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile92.png>)

![image 93](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile93.png>)

![image 94](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile94.png>)

But now, xTx is the complex conjugate of x Tx. Since x Tx = i |xi|2 is a non-negative real number, it is its own complex conjugate (and non-zero). Dividing the previous displayed equation by this non-zero number,

![image 95](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile95.png>)

![image 96](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile96.png>)

![image 97](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile97.png>)

![image 98](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile98.png>)

we get λ = λ.

![image 99](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile99.png>)

![image 100](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile100.png>)

![image 101](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile101.png>)

Problem 10. (§6.4, #30) If λmax is the largest eigenvalue of a symmetric matrix A, no diagonal entry can be larger tha λmax. What is the first entry a11 of A = QΛQT? Show why a11 ≤ λmax.

![image 102](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile102.png>)

Solution. (12 points) Set e1 = (1,0,0,...)T and v = QTe1 = (v1,...,vn). Then,

n

a11 = eT1 Ae1 = eT1 QΛQTe1 = (QTe1)TΛ(QTe1) = vTΛv = λivi2.

i=1 Since QT is orthogonal,

v = QTe1 = e1 = 1 and so

n

a11 ≤ λmax vi2 = λmax v 2 = λmax.

i=1

![image 103](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile103.png>)

![image 104](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile104.png>)

![image 105](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile105.png>)

Problem 11. (§8.3, #9) Prove that the square of a Markov matrix is also a Markov matrix.

Solution. (4 points) A matrix A is matrix precisely if the sum of the components of Ax is equal to the sum of the components of x, i.e. xi = (Ax)i. (In other words, if the “transition probabilities” given by A keep the total probability the same.) But if A doesn’t change the sum of the components, then certainly A2 doesn’t either.

![image 107](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile107.png>)

![image 108](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile108.png>)

![image 109](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile109.png>)

Problem 12. (§8.3, #12) A Markov differential equation is not du/dt = Au but du/dt = (A − I)u. The diagonal is negative, the rest of A − I is positive. The coulmns add to zero. Find the eigenvalues of B = A − I = −

.2

.3

. Why does A − I have λ = 0? When eλ

.2

−

.3

1 t and eλ

2 t multiply x1 and x2, what is the steady state as t → ∞?

![image 110](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile110.png>)

![image 111](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile111.png>)

![image 112](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile112.png>)

![image 113](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile113.png>)

Solution. (4 points) The eigenvalues are the roots of λ2 + 1/2λ, that is 0,−1/2 . This has λ = 0 as an eigenvalue since A has λ = 1 as an eigenvalue (since it is Markov).

![image 114](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile114.png>)

- For λ1 = 0, eλ

1 tx1 = x1 is already the steady state.

- For λ2 = −1/2, eλ


2tx2 = e−1/2tx2 goes to the steady state (0,0) as t → ∞.

![image 115](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile115.png>)

![image 116](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile116.png>)

![image 117](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile117.png>)

Problem 13. (§8.3, #16) (Markov again) This matrix has zero determinant. What are its eigenvalues?

⎡ ⎤ .4 .2 .3

A = ⎣.2 .4 .3⎦ .

.4 .4 .4 Find the limits of Aku0 starting from u0 = (1,0,0) and then u0 = (100,0,0). Solution. (12 points) The eigenvalues are the roots of λ3 − 6/5λ2 + 1/5λ = 0, which are 0,1/5,1 We can find corresponding eigenvectors:

![image 118](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile118.png>)

![image 119](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile119.png>)

![image 120](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile120.png>)

![image 121](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile121.png>)

![image 122](<6e0208c1241f197797f2757d680740c0_MIT18_06S10_pset8_s10_soln_images/imageFile122.png>)

- • For λ = 0: (1,1,−2).
- • For λ = 1/5: (1,−1,0).
- • For λ = 1: (3,3,4) (for λ = 1).


(And in fact, we only care about the last one since the others have |λ| < 1)

So, limk→∞ Ak is a (non-orthogonal) projection onto the line spanned by (3,3,4). Since A is Markov, limk→∞ Ak is as well and its columns are vectors parallel to (3,3,4) whose components sum to 1. This tells us right away what this limit must be:

⎡ ⎤ .3 .3 .3

lim Ak = ⎣.4 .4 .4⎦ k→∞ .4 .4 .4

The limits we wanted are

⎡ ⎤ ⎡ ⎤ ⎡ ⎤ ⎡ ⎤ 1 .3 100 30

limAk ⎣0 0⎦ = ⎣..34⎦ and lim AK ⎣ 00 ⎦ = ⎣3040⎦ Note that we knew ahead of time that the second answer would just be 100 times the first by linearity. I have no idea why the book would ask such a silly thing.

MIT OpenCourseWare http://ocw.mit.edu

18.06 Linear Algebra

Spring 2010

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

