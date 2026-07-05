# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machinery Class Notes 5: Winding Inductances

c 2005 James L. Kirtley Jr.

# 1 Introduction

The purpose of this document is to show how the inductances of windings in round- rotor machines with narrow air gaps may be calculated. We deal only with the idealized air- gap magnetic fields, and do not consider slot, end winding, peripheral or skew reactances. We do, however, consider the space harmonics of winding magneto-motive force (MMF).

# 2 Description of Stators

Back Iron

Slots

Slot Depression

Teeth

Figure 1: Stator Cross-Section

Figure 1 shows a cartoon view of an axial cross-section of a twelve-slot stator. Actually, what is shown is the shape of a thin sheet of steel, or lamination that is used to make up the magnetic circuit. The iron is made of thin sheets to control eddy current losses. Thickness varies according to freuqency of operation, but in machines for 60 Hz (the vast bulk of machines made for industrial

use), lamination thickness is typically .014” (.355 mm). These are stacked to make the magnetic circuit of the appropriate length. Windings are carried in the slots of this structure.

Figure 1 shows trapezoidal slots with teeth of approximately uniform cross-section over most of their length but wider extent near the air-gap. The tooth ends, in combination with the relatively narrow slot depression region, help control certain parasitic losses in the rotor of many machines by improving uniformity of the air-gap fields, increase the air-gap permeance and help hold the windings in the slots. It should be noted that large machines, with what are called “form wound” coils, have straight-sided rectangular slots and consequently teeth of non-uniform cross-section. The description that follows will hold for both types of machine.

A A C’ C’ B B A’ A’ C C B’ B’

1 2 3 4 5 6 7 8 9 10 11 12

Figure 2: Full-Pitched Winding

To simplify the discussion, imagine the slot/tooth region to be “straightened out” as shown in Figure 2. This shows a three-phase, two-pole winding in the twelve slots. Such a winding would have two slots per pole per phase. One of the two coils of phase A would be wound in slots 1 and 7 (six slots apart).

| |A| |A| |C’| |C’| |B| |B| |A’| |A’| |C| |C| |B’| |B’| |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| |A| |C’| |C’| |B| |B| |A’| |A’| |C| |C| |B’| |B’| |A| |


#### 1 2 3 4 5 6 7 8 9 10 11 12

Figure 3: Five-Sixths-Pitched Winding

Machines are seldom wound as shown in Figure 2 for a variety of reasons. It is usually advantageous in reducing the length of the end turns and to reducing space harmonic effects in the machine (usually bad effects!) to wind the machine with “short-pitched” windings as shown in Figure 3. Each phase in this case consists of four coils (two per slot). The four coils of Phase A would span between slots 1 and 6, slots 2 and 7, slots 7 and 12 and slots 8 and 1. Each of these coil spans is five slots, so this choice of winding pattern is referred to as “Five-Sixths” pitch.

So this cartoon-figure machine stator (which could represent either a synchronous or induction motor or generator) has both breadth because there are more than one slots per pole per phase, and it may have the need for accounting for winding pitch. What follows in this note is a simple protocol for estimating the important air-gap fields and inductances.

# 3 Winding MMF

To start, consider the MMF of a full- pitch, concentrated winding as shown in schematic form in Figure 4. Assuming that the winding has a total of N turns over p pole- pairs, and is carrying

current I the MMF is: ∞ F = −

4 NI

sin npθ (1) nπ 2p

![image 1](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile1.png>)

![image 2](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile2.png>)

n = 1 nodd

This distribution is shown, as a function of angle θ in Figure 5. This leads directly to magnetic flux density in the air- gap:

∞ µ0 4 NI Br = − sin npθ (2) g nπ 2p

![image 3](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile3.png>)

![image 4](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile4.png>)

![image 5](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile5.png>)

n = 1 nodd

Note that a real winding, which will most likely not be full- pitched and concentrated, will have a winding factor which is the product of pitch and breadth factors, to be discussed later.

Magnetic Circuit: Stator Rotor

NI p

θ

µ

r z

g R

Air-Gap

µ

Figure 4: Primitive Geometry Problem

Now, suppose that there is a polyphase winding, consisting of more than one phase (we will use three phases), driven with one of two types of current. The first of these is balanced, current:

Ia = I cos(ωt)

- 2π

Ib = I cos(ωt − )

- 3


![image 6](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile6.png>)

- 2π

Ic = I cos(ωt + ) (3)

- 3


![image 7](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile7.png>)

Conversely, we might consider Zero Sequence currents: Ia = Ib = Ic = I cos ωt (4)

θ NI

F( )

p

π

π

3 π 2 p

π

θ

2

2 p

p

p

Figure 5: Air-Gap MMF

Then it is possible to express magnetic flux density for the two distinct cases. For the balanced case: ∞

Br = Brn sin(npθ ∓ ωt) (5)

n=1

where

- • The upper sign holds for n = 1,7,...
- • The lower sign holds for n = 5,11,...
- • all other terms are zero


and

3 µ0 4 NI Brn = (6) 2 g nπ 2p

![image 8](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile8.png>)

![image 9](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile9.png>)

![image 10](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile10.png>)

![image 11](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile11.png>)

The zero- sequence case is simpler: it is nonzero only for the triplen harmonics:

∞ Br =

µ0 4 NI 3

(sin(npθ − ωt) + sin(npθ + ωt)) (7) n=3,9,... g nπ 2p 2

![image 12](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile12.png>)

![image 13](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile13.png>)

![image 14](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile14.png>)

![image 15](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile15.png>)

Next, consider the flux from a winding on the rotor: that will have the same form as the flux produced by a single armature winding, but will be referred to the rotor position:

∞ 4 B =

µ0 NI rf sin npθ′ (8) g nπ 2p

![image 16](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile16.png>)

![image 17](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile17.png>)

![image 18](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile18.png>)

n = 1 nodd

which is, substituting θ′ = θ − ωtp ,

![image 19](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile19.png>)

∞ Brf =

n = 1 nodd

µ0 4 NI

sin n(pθ − ωt) (9) g nπ 2p

![image 20](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile20.png>)

![image 21](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile21.png>)

![image 22](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile22.png>)

The next step here is to find the flux linked if we have some air- gap flux density of the form:

∞ Br =

=1

n

Brn sin(npθ ± ωt) (10)

Now, it is possible to calculate flux linked by a single-turn, full-pitched winding by:

π

![image 23](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile23.png>)

Φ = p BrRldθ (11)

0

and, using (10), this is:

∞

Brn

cos(ωt) (12) n=1 np

Φ = 2Rl

![image 24](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile24.png>)

This allows us to compute self- and mutual- inductances, since winding flux is: λ = NΦ (13)

The end of this is a set of expressions for various inductances. It should be noted that, in the real world, most windings are not full-pitched nor concentrated. Fortunately, these shortcomings can be accommodated by the use of winding factors.

The simplest and perhaps best definition of a winding factor is the ratio of flux linked by an actual winding to flux that would have been linked by a full- pitch, concentrated winding with the same number of turns. That is:

λactual kw = (14) λfull−pitch

![image 25](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile25.png>)

It is relatively easy to show, using reciprocity arguments, that the winding factors are also the ratio of effective MMF produced by an actual winding to the MMF that would have been produced by the same winding were it to be full- pitched and concentrated. The argument goes as follows: mutual inductance between any pair of windings is reciprocal. That is, if the windings are designated one and two, the mutual inductance is flux induced in winding one by current in winding two, and it is also flux induced in winding two by current in winding one. Since each winding has a winding factor that influences its linking flux, and since the mutual inductance must be reciprocal, the same winding factor must influence the MMF produced by the winding.

The winding factors are often expressed for each space harmonic, although sometimes when a winding factor is referred to without reference to a harmonic number, what is meant is the space factor for the space fundamental.

Two winding factors are commonly specified for ordinary, regular windings. These are usually called pitch and breadth factors, reflecting the fact that often windings are not full pitched, which means that individual turns do not span a full π electrical radians and that the windings occupy a range or breadth of slots within a phase belt. The breadth factors are ratios of flux linked by a given winding to the flux that would be linked by that winding were it full- pitched and concentrated. These two winding factors are discussed in a little more detail below. What is interesting to note, although we do not prove it here, is that the winding factor of any given winding is the product of the pitch and breadth factors:

kw = kpkb (15) With winding factors as defined by (14) and the sections below, it is possible to define winding inductances. For example, the synchronous inductance of a winding will be the apparent inductance of one phase when the polyphase winding is driven by a balanced set of currents as in (3). This is, approximately:

∞ 3 4 µ0N2Rlk2 Ld = w

n (16) ,5,7,... p2gn2

![image 26](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile26.png>)

![image 27](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile27.png>)

![image 28](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile28.png>)

n=1 2 π

This expression is approximate because it ignores the asynchronous interactions between higher order harmonics and the rotor of the machine. These are beyond the scope of this note.

Zero- sequence inductance is the ratio of flux to current if a winding is excited by zero sequence currents, as in (4):

4 µ0N2Rlk2

∞ L0 =

3 wn (17) n=3,9,... π p2gn2 And then mutual inductance, as between a field winding (f) and an armature winding (a), is:

![image 29](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile29.png>)

![image 30](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile30.png>)

∞ 4 µ0NfNakfnkanRl M(φ) = cos(npφ) (18)

![image 31](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile31.png>)

![image 32](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile32.png>)

π p2gn2

n = 1 nodd

# 4 Winding Factors

Now we turn our attention to computing the winding factors for simple, regular winding patterns. We do not prove but only state that the winding factor can, for regular winding patterns, be expressed as the product of a pitch factor and a breadth factor, each of which can be estimated separately.

- 4.1 Pitch Factor


α

θ

r z

Figure 6: Short-Pitched Coils

Pitch factor is found by considering the flux linked by a less- than- full pitched winding. Consider he situation in which radial magnetic flux density is:

t

Br = Bn sin(npθ − ωt) (19) A winding with pitch α will link flux (see Figure 6:

2πp+2αp

![image 33](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile33.png>)

![image 34](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile34.png>)

λ = Nl Bn sin(npθ − ωt)Rdθ (20)

2πp−2αp

![image 35](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile35.png>)

![image 36](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile36.png>)

Pitch α refers to the angular displacement between sides of the coil, expressed in electrical radians. For a full- pitch coil α = π.

The flux linked is:

2NlRBn nπ nα λ = sin( )sin( ) (21)

![image 37](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile37.png>)

![image 38](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile38.png>)

![image 39](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile39.png>)

np 2 2 Using the definition (14), the pitch factor is seen to be:

nα kpn = sin (22) 2

![image 40](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile40.png>)

## 4.2 Breadth Factor

Now for breadth factor. This describes the fact that a winding may consist of a number of coils, each linking flux slightly out of phase with the others. A regular winding will have a number (say m) coil elements, separated by electrical angle γ. (See Figure 7

θ γ

r z

Figure 7: Distributed Coils

A full- pitch coil with one side at angle ξ will, in the presence of magnetic flux density as described by (19), link flux:

This is readily evaluated to be:

λ = Nl

πp −pξ

![image 41](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile41.png>)

![image 42](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile42.png>)

Bn sin(npθ − ωt)Rdθ (23)

ξ p

![image 43](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile43.png>)

2NlRBn λ = Re ej(ωt−nξ) (24) np

![image 44](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile44.png>)

where in (24), complex number notation has been used for convenience in carrying out the rest of this derivation.

What happens here is that the coils link fluxes that differ in phase, so the addition of flux is as shown in vector form in Figure 8.

Individual Flux Linkages Total Flux

Linkage

Figure 8: Vector Flux Addition

Now: if the winding is distributed into m sets of slots and the slots are evenly spaced, the angular position of each slot will be:

m − 1 ξi = iγ − γ (25) 2

![image 45](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile45.png>)

and the number of turns in each slot will be mpN , so that actual flux linked will be: 2NlRBn 1 m−1 λ = Re e ( ) np m i

![image 46](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile46.png>)

j ωt−nξi

![image 47](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile47.png>)

![image 48](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile48.png>)

=0

(26)

The breadth factor is then simply:

kb = 1 m−1 e−jn(iγ− m2−1γ) (27)

![image 49](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile49.png>)

![image 50](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile50.png>)

m i=0 Note that (27) can be written as:

ejnγm2−1 m kb = e−jniγ (28) m i=0

![image 51](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile51.png>)

![image 52](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile52.png>)

Now, focus on that sum. We know that any coverging geometric sum has a simple sum:

∞

1

xi

= (29) i=0 1 − x

![image 53](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile53.png>)

and that a truncated sum is:

m−1 ∞ ∞

=

(30)

−

i i=0 i

=0

=m

Then the sum in (28) can be written as: m−1 ∞ 1 ejn γ e−jniγ

− m

= 1 − ejnmγ e−jniγ =

jnγ (31) i=0 i=0

![image 54](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile54.png>)

1 − e−

Now, inserting the results of (31) into (28), and using the definitions for sine, the breadth factor is found:

sin nmγ kbn = 2

![image 55](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile55.png>)

(32)

![image 56](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile56.png>)

msin nγ

![image 57](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile57.png>)

2

## 4.3 Alternate Derivation of Breadth Factor

Most textbooks, if they bother to prove the Breadth Factor, use a geometric proof as shown in Figure 9.

C

A

B

γ

2

m γ 2

O

Figure 9: Alternate Proof of Breadth Factor

The short vectors (e.g. AC) represent the voltages induced in individual coils. In fact, what is shown in this figure is the same as is shown in Figure 8, but spread out to show the actual addition. Now, note that if each of the vectors is bisected by a line segment at right angles, all of those line segments meet at point O. The line segment that includes OB is one of these. Line segments that run from O to the ends of the vectors will have an angle γ2 from the bisectors of the vectors. Similarly, the line segment OA has an angle of mγ2 with respect to the bisector of the resultant voltage vector.

![image 58](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile58.png>)

![image 59](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile59.png>)

Now, if we note F1 as the length of each of the individual coil voltage vectors and F as the length of the resultant sum, the length of half of the bisector is:

F mγ AB = = OAsin (33)

![image 60](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile60.png>)

![image 61](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile61.png>)

2 2 but then

- 1 1 γ AC = F1 = OAsin (34)
- 2 2 2


![image 62](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile62.png>)

![image 63](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile63.png>)

![image 64](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile64.png>)

Then the resultant vector is:

sin mγ F = 2AB = mF1 2 msin γ

![image 65](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile65.png>)

(35)

![image 66](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile66.png>)

![image 67](<dfdada3721c1a7a26637d0df45ebb08c_MIT6_685F13_chapter5_images/imageFile67.png>)

2

MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

