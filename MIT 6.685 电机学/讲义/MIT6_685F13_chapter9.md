# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machinery

Class Notes 9: Synchronous Machine Simulation Models c 2005 James L. Kirtley Jr.

# 1 Introduction

In this document we develop models useful for calculating the dynamic behavior of synchronous machines. We start with a commonly accepted picture of the synchronous machine, assuming that the rotor can be fairly represented by three equivalent windings: one being the field and the other two, the d- and q- axis “damper” windings, representing the effects of rotor body, wedge chain, amortisseur and other current carrying paths.

While a synchronous machine is assumed here, the results are fairly directly applicable to induction machines. Also, extension to situations in which the rotor representation must have more than one extra equivalent winding per axis should be straightforward.

# 2 Phase Variable Model

To begin, assume that the synchronous machine can be properly represented by six equivalent windings. Four of these, the three armature phase windings and the field winding, really are windings. The other two, representing the effects of distributed currents on the rotor, are referred to as the “damper” windings. Fluxes are, in terms of currents:

λph L M I

ph IR

= ph λR MT LR

![image 1](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile1.png>)

![image 2](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile2.png>)

![image 3](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile3.png>)

![image 4](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile4.png>)

![image 5](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile5.png>)

![image 6](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile6.png>)

![image 7](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile7.png>)

![image 8](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile8.png>)

![image 9](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile9.png>)

![image 10](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile10.png>)

where phase and rotor fluxes (and, similarly, currents) are:

(1)

⎡

⎤

λa

λph =

⎢ ⎣ λb

⎦ (2)

λc ⎥

![image 11](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile11.png>)

⎡

⎤ ⎢

λf

λR =

λkd

(3) λkq

⎥

⎣

⎦

![image 12](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile12.png>)

f these describes armature winding inductances:

first o

There are three inductance sub- matrices. The

⎤

⎡

La Lab La

c

L =

ph ⎣ Lab Lb Lbc )

(4 L ⎦

Lac bc Lc ⎥

⎢

![image 13](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile13.png>)

![image 14](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile14.png>)

where, for a machine that may have some saliency: La = La0 + L2 cos 2θ (5)

- 2π

Lb = La0 + L2 cos 2(θ − ) (6)

- 3


![image 15](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile15.png>)

- 2π

Lc = La0 + L2 cos 2(θ + ) (7)

- 3 π


![image 16](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile16.png>)

- Lab = Lab0 + L2 cos 2(θ − ) (8) 3

Lbc = Lab0 + L2 cos 2θ (9) π

- Lac = Lab0 + L2 cos 2(θ + ) (10) 3


![image 17](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile17.png>)

![image 18](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile18.png>)

Note that, in this last set of expressions, we have assumed a particular form for the mutual inductances. This is seemingly restrictive, because it constrains the form of phase- to- phase mutual inductance variations with rotor position. The coefficient L2 is actually the same in all six of these last expressions. As it turns out, this assumption does not really restrict the accuracy of the model very much. We will have more to say about this a bit later.

The rotor inductances are relatively simply stated:

⎡ ⎢

⎤

Lf Lfkd 0 LR =

Lfkd Lkd 0

0 0 Lkq ⎥

⎣

⎦

![image 19](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile19.png>)

![image 20](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile20.png>)

And the stator- to- rotor mutual indu

ctances are:

(11)

⎡

⎤

M cos θ Lakd cos θ −Lakq sin θ M =

⎢ ⎣ M cos(θ − 23π) Lakd cos(θ − 23π) −Lakq sin(θ − 23π)

⎦ (12)

3 ) Lakd cos(θ + 23π) −Lakq sin(θ + 23π) ⎥

![image 21](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile21.png>)

![image 22](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile22.png>)

![image 23](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile23.png>)

![image 24](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile24.png>)

![image 25](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile25.png>)

M cos(θ + 2π

![image 26](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile26.png>)

![image 27](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile27.png>)

![image 28](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile28.png>)

# 3 Park’s Equations

The first step in the development of a suitable model is to transform the armature winding variables to a coordinate system in which the rotor is stationary. We identify equivalent armature windings in the direct and quadrature axes. The direct axis armature winding is the equivalent of one of the phase windings, but aligned directly with the field. The quadrature winding is situated so that its axis leads the field winding by 90 electrical degrees. The transformation used to map the armature currents, fluxes and so forth onto the direct and quadrature axes is the celebrated Park’s Transformation, named after Robert H. Park, an early investigator into transient behavior in synchronous machines. The mapping takes the form:

⎡

⎢

⎣

Where the transformation and it

⎡ ⎤

⎤

u u

ud a

1 u ⎢

= udq = Tuph = T

ub ( 3) 0 uc ⎥

⎥

q

⎦

⎣ ⎦

![image 29](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile29.png>)

![image 30](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile30.png>)

![image 31](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile31.png>)

![image 32](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile32.png>)

![image 33](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile33.png>)

![image 34](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile34.png>)

s inve

rse are:

⎡

cos θ cos(θ − 23π) cos(θ + 2π

) T =

![image 35](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile35.png>)

![image 36](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile36.png>)

2 3

−sin θ −sin(θ − 2π) 3

⎣ 3 −sin(θ + 23π)

⎥ ⎦ (14)

⎢

![image 37](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile37.png>)

![image 38](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile38.png>)

![image 39](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile39.png>)

![image 40](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile40.png>)

![image 41](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile41.png>)

- 1 1 1

⎤

- 2 2 2


![image 42](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile42.png>)

![image 43](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile43.png>)

![image 44](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile44.png>)

⎤

⎡

1 T

cosθ −sin θ −1 =

cos(θ − 23π) −sin(θ − 23π) 1 (15) cos(θ + 2π) −sin(θ + 2π

3 3 ) 1 ⎥ This transformation maps balanc

⎢

![image 45](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile45.png>)

![image 46](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile46.png>)

⎣

⎦

![image 47](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile47.png>)

![image 48](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile48.png>)

![image 49](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile49.png>)

![image 50](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile50.png>)

tant currents in the d-q frame. That is, if rotor angle is θ = ωt + θ0, and phase currents are:

ed sets of phase currents into cons

Ia = I cos ωt

Then the transformed set of currents is:

- 2π

Ib = I cos(ωt − )

- 3


![image 51](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile51.png>)

- 2π

Ic = I cos(ωt + )

- 3


![image 52](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile52.png>)

Id = I cos θ0 Iq = −I sinθ0

Now, we apply this transformation to (1) to express fluxes and currents in the armature in the d-q reference frame. To do this, extract the top line in (1):

λph = LphIph + MIR (16)

![image 53](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile53.png>)

![image 54](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile54.png>)

![image 55](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile55.png>)

![image 56](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile56.png>)

![image 57](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile57.png>)

![image 58](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile58.png>)

![image 59](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile59.png>)

The transformed flux is obtained by premultiplying this whole expression by the transformation matrix. Phase current may be obtained from d-q current by multiplying by the inverse of the transformation matrix. Thus:

λdq = TLphT−1Idq + TMIR (17) The same process carried out for the lower line of (1) yields:

![image 60](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile60.png>)

![image 61](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile61.png>)

![image 62](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile62.png>)

![image 63](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile63.png>)

![image 64](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile64.png>)

![image 65](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile65.png>)

![image 66](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile66.png>)

![image 67](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile67.png>)

![image 68](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile68.png>)

![image 69](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile69.png>)

![image 70](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile70.png>)

![image 71](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile71.png>)

![image 72](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile72.png>)

λR = MTT−1Idq + LRIR (18) Thus the fully transformed version of (1) is:

![image 73](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile73.png>)

![image 74](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile74.png>)

![image 75](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile75.png>)

![image 76](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile76.png>)

![image 77](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile77.png>)

![image 78](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile78.png>)

![image 79](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile79.png>)

![image 80](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile80.png>)

![image 81](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile81.png>)

λdq λR

![image 82](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile82.png>)

![image 83](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile83.png>)

=

L

dq LC

![image 84](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile84.png>)

![image 85](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile85.png>)

![image 86](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile86.png>)

![image 87](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile87.png>)

3 2LTC LR

![image 88](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile88.png>)

![image 89](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile89.png>)

![image 90](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile90.png>)

![image 91](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile91.png>)

![image 92](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile92.png>)

Idq IR

(19)

If the conditions of (5) through (10) are satisfied, the inductance submatrices of (19) wind up being of particularly simple form. (Please note that a substantial amount of algebra has been left out here!)

⎤

⎡

L Ldq =

d 0 0

⎢ ⎣ 0 Lq 0

(20) 0 0 L0 ⎥

⎦

![image 93](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile93.png>)

![image 94](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile94.png>)

⎤

⎡

M Lakd 0

⎢ ⎣ 0 0 Lakq

⎦ (21)

LC =

0 0 0 ⎥

![image 95](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile95.png>)

![image 96](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile96.png>)

Note that (19) through (21) express three separate sets of apparently independent flux/current relationships. These may be re-cast into the following form:

⎤

⎡

⎤ ⎡

⎤ ⎡

λd

Ld Lakd M Id

⎢ 3 ⎣ 2Lakd Lkd Lfkd

(22) λf 2M Lfkd Lf ⎥

⎣ k ⎦ =

λ d

Ikd

⎢ ⎣ If ⎥

⎢

⎥

![image 97](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile97.png>)

⎦

⎦

3

![image 98](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile98.png>)

λq

Lq Lakq Iq

3 (23) λkq 2Lakq Lkq Ikq

=

![image 99](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile99.png>)

λ0 = L0I0 (24) Where the component inductances are:

3

Ld = La0 − Lab0 + L2 (25) Lq = La0 − Lab0 − L2 (26)

![image 100](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile100.png>)

- 2
- 3


![image 101](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile101.png>)

2 L0 = La0 + 2Lab0 (27)

Note that the apparently restrictive assumptions embedded in (5) through (10) have resulted in the very simple form of (21) through (24). In particular, we have three mutually independent sets of fluxes and currents. While we may be concerned about the restrictiveness of these expressions, note that the orthogonality between the d- and q- axes is not unreasonable. In fact, because these axes are orthogonal in space, it seems reasonable that they should not have mutual flux linkages. The principal consequence of these assumptions is the de-coupling of the zero-sequence component of flux from the d- and q- axis components. We are not in a position at this time to determine the reasonableness of this. However, it should be noted that departures from this form (that is, coupling between the “direct” and “zero” axes) must be through higher harmonic fields that will not couple well to the armature, so that any such coupling will be weak.

Next, armature voltage is, ignoring resistance, given by: d d V ph = λph = T−1λ dt dt dq

(28) and that the transformed armature voltage must be:

![image 102](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile102.png>)

![image 103](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile103.png>)

![image 104](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile104.png>)

![image 105](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile105.png>)

![image 106](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile106.png>)

![image 107](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile107.png>)

![image 108](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile108.png>)

V dq = TV ph

![image 109](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile109.png>)

![image 110](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile110.png>)

![image 111](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile111.png>)

![image 112](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile112.png>)

d = T (T−1λ

) d d

dt dq

![image 113](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile113.png>)

![image 114](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile114.png>)

![image 115](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile115.png>)

![image 116](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile116.png>)

![image 117](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile117.png>)

![image 118](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile118.png>)

= λdq + (T T−1)λdq (29) dt dt

![image 119](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile119.png>)

![image 120](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile120.png>)

![image 121](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile121.png>)

![image 122](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile122.png>)

![image 123](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile123.png>)

![image 124](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile124.png>)

![image 125](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile125.png>)

![image 126](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile126.png>)

A good deal of manupulation goes into reducing the second term of this, resulting in:

⎡

⎤

0 −dθdt 0

![image 127](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile127.png>)

d T T−1 = dt

⎢ ⎣ dθdt 0 0

⎦ 30)

(

0 0 0 ⎥

![image 128](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile128.png>)

![image 129](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile129.png>)

![image 130](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile130.png>)

![image 131](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile131.png>)

![image 132](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile132.png>)

![image 133](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile133.png>)

This expresses the speed voltage that arises from a coordinate transformation. The two voltage/flux relationships that are affected are:

dλd Vd = − ωλq (31)

![image 134](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile134.png>)

dt dλq

Vq = + ωλd (32)

![image 135](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile135.png>)

dt where we have used

dθ ω = (33) dt

![image 136](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile136.png>)

# 4 Power and Torque

Instantaneous power is given by:

P = VaIa + VbIb + VcIc (34) Using the transformations given above, this can be shown to be:

3 3 P = VdId + VqIq + 3V0I0 (35)

![image 137](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile137.png>)

![image 138](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile138.png>)

2 2 which, in turn, is:

3 3 dλd dλq dλ0 P = ω (λdIq − λqId) + ( Id + Iq) + 3 I0 (36)

![image 139](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile139.png>)

![image 140](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile140.png>)

![image 141](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile141.png>)

![image 142](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile142.png>)

![image 143](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile143.png>)

2 2 dt dt dt Then, noting that electrical speed ω and shaft speed Ω are related by ω = pΩ and that (36) describes electrical terminal power as the sum of shaft power and rate of change of stored energy, we may deduce that torque is given by:

3 T = p(λdIq − λqId) (37) 2

![image 144](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile144.png>)

# 5 Per-Unit Normalization

The next thing for us to do is to investigate the way in which electric machine system are normalized, or put into what is called a per-unit system. The reason for this step is that, when the voltage, current, power and impedance are referred to normal operating parameters, the behavior characteristics of all types of machines become quite similar, giving us a better way of relating how a particular machine works to some reasonable standard. There are also numerical reasons for normalizing performance parameters to some standard.

The first step in normalization is to establish a set of base quantities. We will be normalizing voltage, current, flux, power, impedance and torque, so we will need base quantities for each of these. Note, however, that the base quantities are not independent. In fact, for the armature, we need only specify three quantities: voltage (VB), current (IB) and frequency (ω0). Note that we do not normalize time nor frequency. Having done this for the armature circuits, we can derive each of the other base quantities:

- • Base Power 3

PB = VBIB 2

- • Base Impedance

VB ZB =

IB

- • Base Flux

VB λB =

ω0

- • Base Torque p


![image 145](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile145.png>)

![image 146](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile146.png>)

![image 147](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile147.png>)

TB = PB ω0

![image 148](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile148.png>)

Note that, for our purposes, base voltage and current are expressed as peak quantities. Base voltage is taken on a phase basis (line to neutral for a “wye” connected machine), and base current is similarly taken on a phase basis, (line current for a “wye” connected machine).

Normalized, or per-unit quantities are derived by dividing the ordinary variable (with units) by the corresponding base. For example, per-unit flux is:

λ ω0λ ψ = = (38)

![image 149](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile149.png>)

![image 150](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile150.png>)

λB VB In this derivation, per- unit quantities will usually be designated by lower case letters. Two notable exceptions are flux, where we use the letter ψ, and torque, where we will still use the upper case T and risk confusion.

Now, we note that there will be base quantities for voltage, current and frequency for each of the different coils represented in our model. While it is reasonable to expect that the frequency base will be the same for all coils in a problem, the voltage and current bases may be different. We might write (22) as:

⎡ ω0IdB L ω0VIkB L ω0IfB

⎤

⎡ ⎥

ψd Vdb d db akd V M

⎡

⎤

⎤

![image 151](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile151.png>)

![image 152](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile152.png>)

![image 153](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile153.png>)

db id ⎢ ψ ω I

⎣ kd ⎦ = ⎢ ωV0IkbdB 23Lakd ω0VIkbkB Lkd V0 fB Lfkd

(39 ψ

ikd )

⎢ ⎦

⎥ ⎦

![image 154](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile154.png>)

![image 155](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile155.png>)

![image 156](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile156.png>)

![image 157](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile157.png>)

⎥

⎣

kdb

f ω0IdB 3 ω0IkB ω0IfB if V 2M fkd Lf fb V L

⎣

![image 158](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile158.png>)

![image 159](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile159.png>)

![image 160](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile160.png>)

![image 161](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile161.png>)

fb Vfb

where i = I/IB denotes per-unit, or normalized current. Note that (39) may be written in simple form:

⎡

⎤ ⎥

⎡

⎤ ⎡ ⎢

⎤

ψd xd xakd xad id

⎢ ⎣ ψkd

(40) ψf ⎦ ⎣ xad xfkd xf ⎦

=

xakd xkd xfk ikd

⎥

⎣ ⎢ if ⎥

d

⎦

It is important to note that (40) assumes reciprocity in the normalized system. To wit, the following expressions are implied:

IdB xd = ω0 Ld (41) VdB

![image 162](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile162.png>)

IkB xkd = ω0 Lkd (42)

![image 163](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile163.png>)

VkB IfB

xf = ω0 Lf (43)

![image 164](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile164.png>)

VfB IkB

xakd = ω0 Lakd VdB

![image 165](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile165.png>)

3 IdB

= ω0 Lakd (44)

![image 166](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile166.png>)

![image 167](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile167.png>)

2 VkB IfB

xad = ω0 M

![image 168](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile168.png>)

VdB 3 IdB

= ω0 M (45)

![image 169](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile169.png>)

![image 170](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile170.png>)

2 VfB IkB

xfkd = ω0 Lfkd

![image 171](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile171.png>)

Vfb IfB

= ω0 Lfkd (46)

![image 172](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile172.png>)

Vkb These in turn imply:

3

VdBIdB = VfBIfB (47) VdBIdB = VkBIkB (48)

![image 173](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile173.png>)

- 2
- 3


![image 174](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile174.png>)

2

VfBIfB = VkBIkB (49)

These expressions imply the same power base on all of the windings of the machine. This is so because the armature base quantities Vdb and Idb are stated as peak values, while the rotor base quantities are stated as DC values. Thus power base for the three- phase armature is 23 times the product of peak quantities, while the power base for the rotor is simply the product of those quantities.

![image 175](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile175.png>)

The quadrature axis, which may have fewer equivalent elements than the direct axis and which may have different numerical values, still yields a similar structure. Without going through the details, we can see that the per-unit flux/current relationship for the q- axis is:

ψq ψkq

x

xakq iq

= q

(50) xakq xkq ikq

The voltage equations, including speed voltage terms, (31) and (32), may be augmented to reflect armature resistance:

dλd Vd = − ωλq + RaId (51) dt

![image 176](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile176.png>)

dλq Vq = ωλd + + RaIq (52)

![image 177](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile177.png>)

dt The per-unit equivalents of these are:

1 dψd ω vd = − ψq + raid (53) ω0 dt ω0

![image 178](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile178.png>)

![image 179](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile179.png>)

![image 180](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile180.png>)

ω 1 dψq vq = ψd + + raiq (54)

![image 181](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile181.png>)

![image 182](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile182.png>)

![image 183](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile183.png>)

ω0 ω0 dt Where the per-unit armature resistance is just ra = ZRa

![image 184](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile184.png>)

B

Note that none of the other circuits in this model have speed voltage terms, so their voltage expressions are exactly what we might expect:

1 dψf vf = + rfif (55) ω0 dt

![image 185](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile185.png>)

![image 186](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile186.png>)

1 dψkd vkd = + rkdikd (56) ω0 dt

![image 187](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile187.png>)

![image 188](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile188.png>)

1 dψkq vkq = + rkqikq (57)

![image 189](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile189.png>)

![image 190](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile190.png>)

ω0 dt 1 dψ0

v0 = + rai0 (58)

![image 191](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile191.png>)

![image 192](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile192.png>)

ω0 dt It should be noted that the damper winding circuits represent closed conducting paths on the rotor, so the two voltages vkd and vkq are always zero.

Per-unit torque is simply:

Te = ψdiq − ψqid (59)

Often, we need to represent the dynamic behavior of the machine, including electromechanical dynamics involving rotor inertia. If we note J as the rotational inertia constant of the machine system, the rotor dynamics are described by the two ordinary differential equations:

1 dω

J = Te + Tm (60) p dt

![image 193](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile193.png>)

![image 194](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile194.png>)

dδ

= ω − ω0 (61) dt

![image 195](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile195.png>)

where Te and Tm represent electrical and mechanical torques in “ordinary” variables. The angle δ represents rotor phase angle with respect to some synchronous reference.

It is customary to define an “inertia constant” which is not dimensionless but which nevertheless fits into the per-unit system of analysis. This is:

Rotational kinetic energy at rated speed H ≡ (62)

![image 196](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile196.png>)

Base Power Or:

- 1
- 2J ωp0 2 Jω0


![image 197](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile197.png>)

![image 198](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile198.png>)

H = = (63)

![image 199](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile199.png>)

![image 200](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile200.png>)

PB 2pTB Then the per-unit equivalent to (60) is:

2H dω

= Te + Tm (64) ω0 dt

![image 201](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile201.png>)

![image 202](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile202.png>)

where now we use Te and Tm to represent per-unit torques.

# 6 Equal Mutual’s Base

In normalizing the differential equations that make up our model, we have used a number of base quantities. For example, in deriving (40), the per-unit flux- current relationship for the direct axis, we used six base quantities: VB, IB, VfB, IfB, VkB and IkB. Imposing reciprocity on (40) results in two constraints on these six variables, expressed in (47) through (49). Presumably the two armature base quantities will be fixed by machine rating. That leaves two more “degrees of freedom” in selection of base quantities. Note that the selection of base quantities will affect the reactance matrix in (40).

While there are different schools of thought on just how to handle these degrees of freedom, a commonly used convention is to employ what is called the equal mutuals base system. The two degrees of freedom are used to set the field and damper base impedances so that all three mutual inductances of (40) are equal:

xakd = xfkd = xad (65) The direct- axis flux- current relationship becomes:

⎡

⎤ ⎡

⎤ ⎡

⎤

ψd

xd xad xad

id

⎣ ik

ψkd

=

xad xkd xad

⎦ (66)

⎢

ψf ⎦ ⎣ xad xad xf ⎦ ⎣ ifd ⎥

⎥

⎢

⎥ ⎢

# 7 Equivalent Circuit

id ra xal x fl rf if ∧ ∧ ∧ ∧ ∧ ∧ ∨ ∨ ∩∩∩∩ ∩∩∩∩ ∨ ∨

![image 203](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile203.png>)

![image 204](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile204.png>)

![image 205](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile205.png>)

![image 206](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile206.png>)

![image 207](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile207.png>)

![image 208](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile208.png>)

![image 209](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile209.png>)

![image 210](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile210.png>)

![image 211](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile211.png>)

![image 212](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile212.png>)

![image 213](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile213.png>)

![image 214](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile214.png>)

![image 215](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile215.png>)

+ + ⊃⊃x +

⊃ kdl ⊃ ⊃

![image 216](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile216.png>)

(ω0vd + ωψq) ψd ⊃⊃xad vf ⊃ <>

![image 217](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile217.png>)

![image 218](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile218.png>)

![image 219](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile219.png>)

- - <<>rkd -

![image 220](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile220.png>)

![image 221](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile221.png>)

![image 222](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile222.png>)

Figure 1: D- Axis Equivalent Circuit

The flux- current relationship of (66) is represented by the equivalent circuit of Figure 1, if the “leakage” inductances are defined to be:

xal = xd − xad (67) xkdl = xkd − xad (68) xfl = xf − xad (69)

Many of the interesting features of the electrical dynamics of the synchronous machine may be discerned from this circuit. While a complete explication of this thing is beyond the scope of this note, it is possible to make a few observations.

The apparent inductance measured from the terminals of this equivalent circuit (ignoring resistance ra) will, in the frequency domain, be of the form:

ψd(s) Pn(s) x(s) = = xd (70) id(s) Pd(s)

![image 223](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile223.png>)

![image 224](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile224.png>)

Both the numerator and denominator polynomials in s will be second order. (You may convince yourself of this by writing an expression for terminal impedance). Since this is a “diffusion” type circuit, having only resistances and inductances, all poles and zeros must be on the negative real axis of the “s-plane”. The per-unit inductance is, then:

(1 + Td′s)(1 + T′′

s) d ) (1 + ′ ′′

x(s) = x d

(71 Tdos)(1 + Tdos)

![image 225](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile225.png>)

The two time constants Td′ and Td′′ are the reciprocals of the zeros of the impedance, which are the poles of the admittance. These are called the short circuit time constants.

The other two time constants Tdo′ and Tdo′′ are the reciprocals of the poles of the impedance, and so are called the open circuit time constants.

We have cast this thing as if there are two sets of well- defined time constants. These are the

transient time constants Td′ and Tdo′ , and the subtransient time constants Td′′ and Tdo′′ . In many cases, these are indeed well separated, meaning that:

Td′ ≫ Td′′ (72) Tdo′ ≫ Tdo′′ (73)

If this is true, then the reactance is described by the pole-zero diagram shown in Figure 2. Under this circumstance, the apparent terminal inductance has three distinct values, depending on frequency. These are the synchronous inductance, the transient inductance, and the subtransient inductance, given by:

′ T′ xd = xd d (74) Tdo′

![image 226](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile226.png>)

′ x′′ = x′

Td′ d dTdo′′

![image 227](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile227.png>)

T′ T′′ = xd d d Tdo′ T′′

(75)

![image 228](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile228.png>)

![image 229](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile229.png>)

do

A Bode Plot of the terminal reactance is shown in Figure 3. If the time constants are spread widely apart, they are given, approximately, by:

xf do = (76) ω0rf

T′

![image 230](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile230.png>)

′′ xkdl + xfl||xad Tdo = (77) ω0rkd

![image 231](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile231.png>)

![image 232](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile232.png>)

1 Tdo′

1 Tdo”

![image 233](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile233.png>)

![image 234](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile234.png>)

× ×

![image 235](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile235.png>)

1 Td”

1 Td′

![image 236](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile236.png>)

![image 237](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile237.png>)

- Figure 2: Pole-Zero Diagram For Terminal Inductance

![image 238](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile238.png>)

![image 239](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile239.png>)

![image 240](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile240.png>)

![image 241](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile241.png>)

![image 242](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile242.png>)

![image 243](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile243.png>)

![image 244](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile244.png>)

![image 245](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile245.png>)

![image 246](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile246.png>)

1 Tdo′

![image 247](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile247.png>)

1 Td′

![image 248](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile248.png>)

1 Tdo”

![image 249](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile249.png>)

1

![image 250](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile250.png>)

log |x(jω)|

T ” log ω

d

- Figure 3: Frequency Response of Terminal Inductance


Finally, note that the three reactances are found simply from the model:

xd = xal + xad (78) x′d = xal + xad||xfl (79) x′′d = xal + xad||xfl||xkdl (80)

# 8 Statement of Simulation Model

Now we can write down the simulation model. Actually, we will derive more than one of these, since the machine can be driven by either voltages or currents. Further, the expressions for permanent magnet machines are a bit different. So the first model is one in which the terminals are all constrained by voltage.

The state variables are the two stator fluxes ψd, ψq, two “damper” fluxes ψkd, ψkq, field flux ψf, and rotor speed ω and torque angle δ. The most straightforward way of stating the model employs currents as auxiliary variables, and these are:

⎡ −1

⎤

⎡

⎤ ⎡

⎤

id xd xad xad ψd

i

=

x x x

ψ

⎦ (81)

⎢

⎣ ikdf ⎥

⎢ ⎣ xadad kdad xadf ⎥

⎢

x ⎣ ψfkd ⎥

⎦

⎦

xq xaq −1 ψq

iq ikq

=

(82) xaq xkq ψkq

Then the state equations are:

and, of course,

dψd

= ω0vd + ωψq − ω0raid (83) dt

![image 251](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile251.png>)

dψq

= ω0vq − ωψd − ω0raiq (84) dt

![image 252](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile252.png>)

dψkd

= −ω0rkdikd (85) dt

![image 253](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile253.png>)

dψkq

= −ω0rkqikq (86) dt

![image 254](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile254.png>)

dψf

= ω0vf − ω0rfif (87)

![image 255](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile255.png>)

dt dω ω0

= (Te + Tm) (88) dt 2H dδ

![image 256](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile256.png>)

![image 257](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile257.png>)

= ω − ω0 (89) dt

![image 258](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile258.png>)

Te = ψdiq − ψqid

## 8.1 Statement of Parameters:

Note that often data for a machine may be given in terms of the reactances xd, x′d, x′′d, Tdo′ and Tdo′′ , rather than the elements of the equivalent circuit model. Note that there are four inductances in the equivalent circuit so we have to assume one. There is no loss in generality in doing so. Usually one assumes a value for the stator leakage inductance, and if this is done the translation is straightforward:

xad = xd − xal

xad(x′ − xal) xfl = d

![image 259](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile259.png>)

xad − x′d + xal

1 xkdl = 1

![image 260](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile260.png>)

x′′−x − 1 − 1

![image 261](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile261.png>)

![image 262](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile262.png>)

![image 263](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile263.png>)

d al xad xfl xfl + xad

rf =

![image 264](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile264.png>)

ω0Tdo′

xkdl + xad||xfl rkd =

![image 265](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile265.png>)

ω0Tdo′′

## 8.2 Linearized Model

Often it becomes desirable to carry out a linearized analysis of machine operation to, for example, examine the damping of the swing mode at a particular operating point. What is done, then, is to assume a steady state operating point and examine the dynamics for deviations from that operating point that are “small”. The definition of “small” is really “small enough” that everything important appears in the first-order term of a Taylor series about the steady operating point.

Note that the expressions in the machine model are, for the most part, linear. There are, however, a few cases in which products of state variables cause us to do the expansion of the

Taylor series. Assuming a steady state operating point [ψd0 ψkd0 ψf0 ψq0 ψkq0 ω0 δ0], the firstorder (small-signal) variations are described by the following set of equations. First, since the flux-current relationship is linear:

⎤ ⎡ −1

⎤ ⎡

⎤

⎡

id1

xd xad xad ψd1

(90) if1 xad xad xf

ψ

⎥ ⎣ d1 ⎦ = ⎣ x

ik

ad xkd xad

⎥ ⎦

⎢ ⎣ ψkdf11 ⎦

⎥

⎢

⎢

−1

iq1 x

xq aq ψ ikq1 xaq xkq

q1 ) ψkq

(91

=

1

Terminal voltage will be, for operation against a voltage source: Vd = V sin δ Vq = V cos δ Then the differential equations governing the first-order variations are: dψd1

= ω0V cos δ0δ1 + ω0ψq1 + ω1ψq0 − ω0raid1 (92) dt

![image 266](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile266.png>)

dψq1

= −ω0V sinδ0δ1 − ω0ψd1 − ω1ψd0 − ω0raiq1 (93) dt

![image 267](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile267.png>)

dψkd1

= −ω0rkdikd1 (94) dt

![image 268](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile268.png>)

dψkq1

= −ω0rkqikq1 (95) dt

![image 269](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile269.png>)

dψf1

= −ω0rfif1 (96)

![image 270](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile270.png>)

dt dω1 ω0

= (Te1 + Tm1) (97) dt 2H

![image 271](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile271.png>)

![image 272](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile272.png>)

dδ1

= ω1 (98) dt

![image 273](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile273.png>)

Te = ψd0iq1 + ψd1iq0 − ψq0id1 − ψq1id0

## 8.3 Reduced Order Model for Electromechanical Transients

In many situations the two armature variables contribute little to the dynamic response of the machine. Typically the armature resistance is small enough that there is very little voltage drop across it and transients in the difference between armature flux and the flux that would exist in the “steady state” decay rapidly (or are not even excited). Further, the relatively short armature time constant makes for very short time steps. For this reason it is often convenient, particularly when studying the relatively slow electromechanical transients, to omit the first two differential equations and set:

ψd = vq = V cos δ (99) ψq = −vd = −V sinδ (100)

The set of differential equations changes only a little when this approximation is made. Note, however, that it can be simulated with far fewer “cycles” if the armature time constant is short.

# 9 Current Driven Model: Connection to a System

The simulation expressions developed so far are useful in a variety of circumstances. They are, however, difficult to tie to network simulation programs because they use terminal voltage as an input. Generally, it is more convenient to use current as the input to the machine simulation and accept voltage as the output. Further, it is difficult to handle unbalanced situations with this set of equations.

An alternative to this set would be to employ the phase currents as state variables. Effectively,

this replaces ψd, ψq and ψ0 with ia, ib, and ic. The resulting model will, as we will show, interface nicely with network simulations.

To start, note that we could write an expression for terminal flux, on the d- axis:

xad||xkdl xad||xfl did + ψf + ψkd (101)

ψd = x′′

![image 274](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile274.png>)

![image 275](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile275.png>)

xad||xkdl + xfl xad||xfl + xkdl and here, of course,

x′′d = xal + xad||xkdl||xfl

This leads us to define a “flux behind subtransient reactance”: ′′ xadxkdlψf + xadxflψkd

ψd = (102)

![image 276](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile276.png>)

xadxkdl + xadxfl + xkdlxfl So that

ψd = ψd′′ + x′′did

On the quadrature axis the situation is essentially the same, but one step easier if there is only one quadrature axis rotor winding:

xaq ψq = x′′qiq + ψkq (103)

![image 277](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile277.png>)

xaq + xkql where

x′′q = xal + xaq||xkql

Very often these fluxes are referred to as “voltage behind subtransient reactance, with ψd′′ = eq′′ and ψq′′ = −e′′d. Then:

ψd = x′′did + e′′q (104) ψq = x′′qiq − e′′d (105)

Now, if id and iq are determined, it is a bit easier to find the other currents required in the simulation. Note we can write:

ψkd

xkd xad ikd x

d ) f xad xf i xad

+ a f

id (106 ψ

=

and this inverts easily:

ikd −1

xkd xad ψkd x

− a x

d ) if xad f ψf x d

=

id (107 a

The quadrature axis rotor current is simply:

1 xaq ikq = ψkq − iq (108) xkq xkq

![image 278](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile278.png>)

![image 279](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile279.png>)

The torque equation is the same, but since it is usually convenient to assemble the fluxes behind subtransient reactance, it is possible to use:

Te = e′′qiq + e′′did + (x′′d − x′′q)idiq (109)

Now it is necessary to consider terminal voltage. This is most conveniently cast in matrix notation. The vector of phase voltages is:

⎡

vph =

⎢

⎣

![image 280](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile280.png>)

Then, with similar notation for phase flux, te

⎤

va

(110)

vb

vc ⎥

⎦

rmina

l voltage is, ignoring armature resistance:

1 dψph vph =

![image 281](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile281.png>)

![image 282](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile282.png>)

![image 283](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile283.png>)

ω0 dt 1 d

![image 284](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile284.png>)

T−1ψdq (111) Note that we may define the transformed vector of fluxes to be:

=

![image 285](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile285.png>)

![image 286](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile286.png>)

ω0 dt

![image 287](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile287.png>)

![image 288](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile288.png>)

![image 289](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile289.png>)

ψdq = x′′idq + e′′ (112) where the matrix of reactances shows orthogonality:

![image 290](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile290.png>)

![image 291](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile291.png>)

![image 292](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile292.png>)

![image 293](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile293.png>)

![image 294](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile294.png>)

⎡ ⎢

⎤

x′′d 0 0 x′′ =

0 x′′q 0

3 0 0 x ⎥

(11 )

⎣ ⎦

![image 295](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile295.png>)

![image 296](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile296.png>)

0

and the vector of internal fluxes is:

⎡

⎤

e′′q

e′′ =

−e′′d

(114)

⎢

0 ⎥

⎣ ⎦

![image 297](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile297.png>)

dq Tiph, so that we may re-cast (111) as: 1 d vph = T−1x′′Tiph + T−1e′′ (115) ω0 dt

Now, of course, i =

![image 298](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile298.png>)

![image 299](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile299.png>)

![image 300](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile300.png>)

![image 301](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile301.png>)

![image 302](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile302.png>)

![image 303](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile303.png>)

![image 304](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile304.png>)

![image 305](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile305.png>)

![image 306](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile306.png>)

![image 307](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile307.png>)

![image 308](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile308.png>)

![image 309](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile309.png>)

![image 310](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile310.png>)

![image 311](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile311.png>)

![image 312](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile312.png>)

![image 313](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile313.png>)

![image 314](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile314.png>)

Now it is necessary to make one assumption and one definition. The assumption, which is only moderately restrictive, is that subtransient saliency may be ignored. That is, we assume that x′′d = x′′q. The definition separates the “zero sequence” impedance into phase and neutral components:

x0 = x′′d + 3xg (116)

Note that according to this definition the reactance xg accounts for any impedance in the neutral of the synchronous machine as well as mutual coupling between phases.

Then, the impedance matrix becomes:

x′′ =

![image 315](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile315.png>)

![image 316](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile316.png>)

In compact notation, this is:

⎡

⎤ ⎥

⎡

⎤

x′′d 0 0 0

0 0

0 x′′d 0

0 0 0 (11 0 0 x′′

+

7)

⎢

⎢

d 0 0 3xg ⎥

⎣ ⎦ ⎣ ⎦

where I is the identity matrix. Now the vector of phase voltages is:

![image 317](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile317.png>)

![image 318](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile318.png>)

x′′ = x′′dI + xg (118)

![image 319](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile319.png>)

![image 320](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile320.png>)

![image 321](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile321.png>)

![image 322](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile322.png>)

![image 323](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile323.png>)

![image 324](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile324.png>)

1 d vph = ′ ω dt

x′diph + T−1xgTiph + T−1e′′ 0

![image 325](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile325.png>)

![image 326](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile326.png>)

![image 327](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile327.png>)

![image 328](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile328.png>)

![image 329](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile329.png>)

![image 330](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile330.png>)

![image 331](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile331.png>)

![image 332](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile332.png>)

![image 333](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile333.png>)

![image 334](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile334.png>)

![image 335](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile335.png>)

![image 336](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile336.png>)

![image 337](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile337.png>)

![image 338](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile338.png>)

(119)

Note that in (119), we have already factored out the multiplication by the identity matrix. The next step is to carry out the matrix multiplication in the third term of (119). This operation turns out to produce a remarkably simple result:

- T−1xgT = xg

⎡

1 1 1 1 1 1

⎤

⎢ 1 1 1 ⎥

(120)

The impact of this is that each of the three

⎣

phase volta

⎦

ges has the same term, and that is related to the time derivative of the sum of the three currents, multiplied by xg.

The third and final term in (119) describes voltages induced by rotor fluxes. It can be written as:

1 d 1 d 1 e′′ T−1

d

- e′′ = T−1 e′′ + T−1 (121) ω0 dt ω0 dt ω0 dt


![image 339](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile339.png>)

![image 340](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile340.png>)

![image 341](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile341.png>)

![image 342](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile342.png>)

![image 343](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile343.png>)

![image 344](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile344.png>)

![image 345](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile345.png>)

![image 346](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile346.png>)

![image 347](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile347.png>)

![image 348](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile348.png>)

![image 349](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile349.png>)

![image 350](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile350.png>)

![image 351](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile351.png>)

![image 352](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile352.png>)

![image 353](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile353.png>)

![image 354](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile354.png>)

![image 355](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile355.png>)

![image 356](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile356.png>)

![image 357](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile357.png>)

![image 358](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile358.png>)

![image 359](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile359.png>)

Now, the time derivative of the inve rse transfo rm is :

⎡ ⎢

⎤

−sin(θ) −cos(θ) 0 1 d

ω

T−1

−sin(θ − 23π) −cos(θ − 23π) 0 (122) ω0 dt ω0

=

3 3 ) 0 ⎥ Now the three phase voltages can be extracted from all of this matrix

![image 360](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile360.png>)

![image 361](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile361.png>)

![image 362](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile362.png>)

![image 363](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile363.png>)

![image 364](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile364.png>)

⎣ −sin(θ + 2π) −cos(θ + 2π

⎦

![image 365](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile365.png>)

![image 366](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile366.png>)

![image 367](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile367.png>)

![image 368](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile368.png>)

algebra:

x′′d dia xg d

va = + (ia + ib + ic) + e′′ ω0 dt ω0 dt a

(123) x′′d dib xg d

![image 369](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile369.png>)

![image 370](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile370.png>)

![image 371](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile371.png>)

![image 372](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile372.png>)

vb = + (ia + ib + ic) + e′′ ω0 dt ω0 dt b

(124) x′′

![image 373](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile373.png>)

![image 374](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile374.png>)

![image 375](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile375.png>)

![image 376](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile376.png>)

dic xg d

vc = d

+ (ia + ib + ic) + e′′c (125) ω0 dt ω0 dt

![image 377](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile377.png>)

![image 378](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile378.png>)

![image 379](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile379.png>)

![image 380](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile380.png>)

Where the internal voltages are:

ω a = − (e′′ sin(θ) − e′′ ω q d

e′′

cos(θ))

![image 381](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile381.png>)

- 0
- 1 de′′q 1 de′′


+ cos(θ) + sin(θ) d (126)

![image 382](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile382.png>)

![image 383](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile383.png>)

![image 384](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile384.png>)

![image 385](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile385.png>)

ω0 dt ω0 dt e′′

ω 2 b = − (e′′

2π ω q

π 3 d

sin(θ − ) − e′′

cos(θ − ))

![image 386](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile386.png>)

![image 387](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile387.png>)

![image 388](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile388.png>)

- 0 3
- 1 2π deq′′ 1 2π de′′


+ cos(θ − ) + sin(θ − ) d (127)

![image 389](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile389.png>)

![image 390](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile390.png>)

![image 391](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile391.png>)

![image 392](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile392.png>)

![image 393](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile393.png>)

![image 394](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile394.png>)

ω0 3 dt ω0 3 dt e′′

ω 2π π c = − ( ′′

2

eq sin(θ + ) − e′′d cos(θ + )) ω0 3 3

![image 395](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile395.png>)

![image 396](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile396.png>)

![image 397](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile397.png>)

1 2π de′′q 1 2π de′′

+ cos(θ + ) + sin(θ + ) d (128) ω0 3 dt ω0 3 dt

![image 398](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile398.png>)

![image 399](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile399.png>)

![image 400](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile400.png>)

![image 401](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile401.png>)

![image 402](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile402.png>)

![image 403](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile403.png>)

This set of expressions describes the equivalent circuit shown in Figure 4.

- ia x′′d e′′a va ∩∩∩∩ + −
- ib x′′ eb′ ′ v ∩∩ d∩


![image 404](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile404.png>)

![image 405](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile405.png>)

![image 406](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile406.png>)

![image 407](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile407.png>)

![image 408](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile408.png>)

![image 409](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile409.png>)

x ∩

g b −

![image 410](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile410.png>)

+ ∩∩∩∩

![image 411](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile411.png>)

![image 412](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile412.png>)

![image 413](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile413.png>)

![image 414](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile414.png>)

![image 415](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile415.png>)

![image 416](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile416.png>)

![image 417](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile417.png>)

![image 418](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile418.png>)

![image 419](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile419.png>)

![image 420](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile420.png>)

![image 421](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile421.png>)

ic d′ e′′c vc ∩∩∩∩ + −

x′

![image 422](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile422.png>)

![image 423](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile423.png>)

![image 424](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile424.png>)

![image 425](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile425.png>)

![image 426](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile426.png>)

Figure 4: Equivalent Network Model

# 10 Restatement Of The Model

The synchronous machine model which uses the three phase currents as state variables may now be stated in the form of a set of differential and algebraic equations:

dψkd

= −ω0rkdikd (129) dt

![image 427](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile427.png>)

dψkq

= −ω0rkqikq (130) dt

![image 428](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile428.png>)

dψf

= −ω0rfif (131) dt

![image 429](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile429.png>)

dδ

= ω − ω0 (132) dt

![image 430](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile430.png>)

dω ω0 = dt 2H

![image 431](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile431.png>)

![image 432](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile432.png>)

Tm + e′′qiq + e′d′id (133)

where: − ikd x x 1

ψkd x − ad i

= kd ad

if xad xf ψf xad d and

1 xaq ikq = ψkq − iq

![image 433](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile433.png>)

![image 434](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile434.png>)

xkq xkq (It is assumed here that the difference between subtransient reactances is small enough to be neglected.)

The network interface equations are, from the network to the machine:

- 2π 2π

id = ia cos(θ) + ib cos(θ − ) + ic cos(θ + ) (134)

- 3 3


![image 435](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile435.png>)

![image 436](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile436.png>)

- 2π 2π

iq = −ia sin(θ) − ib sin(θ − ) − ic sin(θ + ) (135)

- 3 3


![image 437](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile437.png>)

![image 438](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile438.png>)

and, in the reverse direction, from the machine to the network: ′′ ω ea = − (e′′q sin(θ) − e′′ ω d

cos(θ))

![image 439](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile439.png>)

- 0
- 1 de′′q 1 de′′


+ cos(θ) + sin(θ) d (136)

![image 440](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile440.png>)

![image 441](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile441.png>)

![image 442](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile442.png>)

![image 443](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile443.png>)

ω0 dt ω0 dt e′′

ω 2π b = − (e′′

2π q sin(θ − ) − e′′

cos(θ − )) 3

![image 444](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile444.png>)

![image 445](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile445.png>)

![image 446](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile446.png>)

ω0 3 d

1 2π de′′q 1 2π de′′

+ cos(θ − ) + sin(θ − ) d (137) ω0 3 dt ω0 3 dt ω

![image 447](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile447.png>)

![image 448](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile448.png>)

![image 449](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile449.png>)

![image 450](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile450.png>)

![image 451](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile451.png>)

![image 452](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile452.png>)

2π c ω0 q 3 d

2 sin(θ + ) − e′′

π

e′′

= − (e′′

cos(θ + )) 3

![image 453](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile453.png>)

![image 454](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile454.png>)

![image 455](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile455.png>)

1 2π deq′′ 1 2π de′′

+ cos(θ + ) + sin(θ + ) d (138)

![image 456](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile456.png>)

![image 457](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile457.png>)

![image 458](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile458.png>)

![image 459](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile459.png>)

![image 460](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile460.png>)

![image 461](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile461.png>)

ω0 3 dt ω0 3 dt And, of course,

θ = ω0t + δ (139) e′′q = ψd′′ (140) e′′d = −ψq′′ (141)

′′ xadxkdlψf + xadxflψkd ψd = (142)

![image 462](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile462.png>)

xadxkdl + xadxfl + xkdlxfl ψ′′

xaq q = ψkq (143) xaq + xkql

![image 463](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile463.png>)

# 11 Network Constraints

This model may be embedded in a number of networks. Different configurations will result in different constraints on currents. Consider, for example, the situation in which all of the terminal voltages are constrained, but perhaps by unbalanced (not entirely positive sequence) sources. In that case, the differential equations for the three phase currents would be:

x ′ xg x a) d − (vb − e′′) + (vc − e′′)

x′′d dia ′ + 2 g

= (va − e′′

(144) 0 d g d + 3xg

![image 464](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile464.png>)

![image 465](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile465.png>)

![image 466](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile466.png>)

![image 467](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile467.png>)

ω dt x′′ + 3x b c x′′

x′′d dib ′ x′′ g

xg b b ′′ a a) + (vc − e′′

+ 2x

= (v − e′ ) d

− (v − e′′

)

(145) x′′d + 3xg

![image 468](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile468.png>)

![image 469](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile469.png>)

![image 470](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile470.png>)

![image 471](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile471.png>)

ω0 dt xd + 3x c

g

x′′d dic ′′

+ 2xg c − (v − eb′′) + (v − e′′

x ) d

xg

= (v − e′′

c ′′ b a a) ′′ (146) ω0 dt xd + 3xg xd + 3xg

![image 472](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile472.png>)

![image 473](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile473.png>)

![image 474](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile474.png>)

![image 475](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile475.png>)

# 12 Example: Line-Line Fault

We are not, however, constrained to situations defined in this way. This model is suitable for embedding into network analysis routines. It is also possible to handle many different situations directly. Consider, for example, the unbalanced fault represented by the network shown in Figure

- 5. This shows a line-line fault situation, with one phase still connected to the network.


ia

ra

va

![image 476](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile476.png>)

∧ ∧ ∧ ∨ ∨

![image 477](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile477.png>)

![image 478](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile478.png>)

x′′d

∩∩∩∩

![image 479](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile479.png>)

![image 480](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile480.png>)

![image 481](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile481.png>)

e′′a

ib

ra

![image 482](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile482.png>)

∧ ∧ ∧ ∨ ∨

![image 483](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile483.png>)

![image 484](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile484.png>)

![image 485](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile485.png>)

ra

∧ ∧ ∧ ∨ ∨

![image 486](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile486.png>)

![image 487](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile487.png>)

x′′d

∩∩∩∩

![image 488](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile488.png>)

![image 489](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile489.png>)

![image 490](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile490.png>)

x′′d

∩∩∩∩

![image 491](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile491.png>)

![image 492](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile492.png>)

![image 493](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile493.png>)

e′′b

e′′c

+ −

![image 494](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile494.png>)

![image 495](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile495.png>)

xg

∩∩∩∩

+ −

![image 496](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile496.png>)

![image 497](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile497.png>)

![image 498](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile498.png>)

![image 499](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile499.png>)

![image 500](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile500.png>)

![image 501](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile501.png>)

![image 502](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile502.png>)

![image 503](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile503.png>)

+ −

![image 504](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile504.png>)

Figure 5: Line-Line Fault Network Model

In this situation, we have only two currents to worry about, and their differential equations would be:

dib ω0

= ′′(e′′ − e′′ − 2raib) (147) dt 2xd c b

![image 505](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile505.png>)

![image 506](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile506.png>)

dia ω0

= ′′ (va − e′′ − raia) (148) dt xd + xg a

![image 507](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile507.png>)

![image 508](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile508.png>)

and, of course, ic = −ib.

Note that here we have included the effects of armature resistance, ignored in the previous section but obviously important if the results are to be believed.

# 13 Permanent Magnet Machines

Permanent Magnet machines are one state variable simpler than their wound-field counterparts. They may be accurately viewed as having constant field current. Assuming that we can define the internal (field) flux as:

ψ0 = xadif0 (149)

## 13.1 Model: Voltage Driven Machine

We have a reasonably simple expression for the rotor currents, in the case of a voltage driven machine:

id x

d xad xad xkd

= i

kd

−1 ψd − ψ0 ψkd − ψ0

iq x −1

xaq ikq xaq xkq

= q

ψq ψkq

(150)

(151)

The simulation model then has six states: dψd

= ω0vd + ωψq − ω0raid (152) dt

![image 509](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile509.png>)

dψq

= ω0vq − ωψd − ω0raiq (153) dt

![image 510](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile510.png>)

dψkd

= −ω0rkdikd (154) dt

![image 511](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile511.png>)

dψkq

= −ω0rkqikq (155) dt

![image 512](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile512.png>)

dω ω0

= (ψdiq − ψqid + Tm) (156) dt 2H dδ

![image 513](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile513.png>)

![image 514](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile514.png>)

= ω − ω0 (157) dt

![image 515](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile515.png>)

## 13.2 Curent-Driven Machine Model In the case of a current-driven machine, rotor currents required in the simulation are:

1 ikd = (ψkd − xadid − ψ0) (158)

![image 516](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile516.png>)

xkd 1

ikq = (ψkq − xaqiq) (159) xkq

![image 517](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile517.png>)

Here, the “flux behind subtransient reactance” is, on the direct axis: ′′ xkdlψ0 + xadψkd ψd = (160)

![image 518](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile518.png>)

xad + xkdl and the subtransient reactance is:

x′′d = xal + xad||xkdl (161)

On the quadrature axis,

′′ xadψkq ψq = (162)

![image 519](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile519.png>)

xad + xkql and

x′′q = xal + xaq||xkql (163) In this case there are only four state equations:

dψkd

= −ω0rkdikd (164) dt

![image 520](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile520.png>)

dψkq

= −ω0rkqikq (165) dt

![image 521](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile521.png>)

dω ω0

= e′′qiq + e′′did + Tm (166) dt 2H dδ

![image 522](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile522.png>)

![image 523](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile523.png>)

= ω − ω0 (167) dt

![image 524](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile524.png>)

The interconnections to and from the network are the same as in the case of a wound-field machine: in the “forward” direction, from network to machine:

- 2π 2π

id = ia cos(θ) + ib cos(θ − ) + ic cos(θ + ) (168)

- 3 3


![image 525](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile525.png>)

![image 526](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile526.png>)

- 2π 2π

iq = −ia sin(θ) − ib sin(θ − ) − ic sin(θ + ) (169)

- 3 3


![image 527](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile527.png>)

![image 528](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile528.png>)

and, in the reverse direction, from the machine to the network: e′′

ω a = − (e′′q sin(θ) − e′′ ω d

cos(θ))

![image 529](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile529.png>)

- 0
- 1 deq′′ 1 de′′


+ cos(θ) + sin(θ) d (170)

![image 530](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile530.png>)

![image 531](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile531.png>)

![image 532](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile532.png>)

![image 533](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile533.png>)

ω0 dt ω0 dt e′′

ω 2π 2π b = − (e′′q sin(θ − ) − e′′ c

os(θ − ))

![image 534](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile534.png>)

![image 535](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile535.png>)

![image 536](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile536.png>)

ω d

- 0 3 3
- 1 2π deq′′ 1 2π de′′


+ cos(θ − ) + sin(θ − ) d (171)

![image 537](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile537.png>)

![image 538](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile538.png>)

![image 539](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile539.png>)

![image 540](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile540.png>)

![image 541](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile541.png>)

![image 542](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile542.png>)

ω0 3 dt ω0 3 dt ′′ ω ′′ 2π ′ π

2 ω 3 d

ec = − (eq sin(θ + ) − e ′

cos(θ + ))

![image 543](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile543.png>)

![image 544](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile544.png>)

![image 545](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile545.png>)

- 0 3
- 1 2π de′′q 1 2π de′′


+ cos(θ + ) + sin(θ + ) d (172) ω0 3 dt ω0 3 dt

![image 546](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile546.png>)

![image 547](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile547.png>)

![image 548](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile548.png>)

![image 549](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile549.png>)

![image 550](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile550.png>)

![image 551](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile551.png>)

## 13.3 PM Machines with no damper

PM machines without much rotor conductivity may often behave as if they have no damper winding at all. In this case the model simplifies even further. Armature currents are:

1 id = (ψd − ψ0) (173)

![image 552](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile552.png>)

xd 1

iq = ψq (174) xq

![image 553](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile553.png>)

The state equations are:

dψd

= ω0vd + ωψq − ω0raid (175) dt

![image 554](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile554.png>)

dψq

= ω0vq − ωψd − ω0raiq (176)

![image 555](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile555.png>)

dt dω ω0

= (ψdiq − ψqid + Tm) (177) dt 2H dδ

![image 556](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile556.png>)

![image 557](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile557.png>)

= ω − ω0 (178) dt

![image 558](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile558.png>)

## 13.4 Current Driven PM Machines with no damper

In the case of no damper the machine becomes quite simple. There is no “internal flux” on the quadrature axis. Further, there are no time derivatives of the internal flux on the d- axis. The only machine state equations are mechanical:

dω ω0

= (ψ0iq + Tm) (179) dt 2H dδ

![image 559](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile559.png>)

![image 560](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile560.png>)

= ω − ω0 (180) dt

![image 561](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile561.png>)

The “forward” network interface is as before:

2π 2π id = ia cos(θ) + ib cos(θ − ) + ic cos(θ + ) (181) 3 3

![image 562](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile562.png>)

![image 563](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile563.png>)

- 2π 2π

iq = −ia sin(θ) − ib sin(θ − ) − ic sin(θ + ) (182)

- 3 3


![image 564](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile564.png>)

![image 565](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile565.png>)

and, in the reverse direction, from the machine to the network, things are a bit simpler than before: e′′

ω a = − ψ0 sin(θ) (183)

![image 566](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile566.png>)

ω0 e′′

ω 2π b = − ψ0 sin(θ − ) (184)

![image 567](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile567.png>)

![image 568](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile568.png>)

ω0 3 e′′

ω 2π c = − ψ0 sin(θ + ) (185) ω0 3

![image 569](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile569.png>)

![image 570](<e180bd05abb5ace9ede74973375eee37_MIT6_685F13_chapter9_images/imageFile570.png>)

(186)

MIT OpenCourseWare http://ocw.mit.edu

- 6.685 Electric Machines Fall 2013


For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

