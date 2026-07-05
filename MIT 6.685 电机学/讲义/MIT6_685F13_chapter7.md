# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines

Class Notes 7: Permanent Magnet “Brushless DC” Motors c 2005 James L. Kirtley Jr.

# 1 Introduction

This document is a brief introduction to the design evaluation of permanent magnet motors, with an eye toward servo and drive applications. It is organized in the following manner: First, we describe three different geometrical arrangements for permanent magnet motors:

- 1. Surface Mounted Magnets, Conventional Stator,
- 2. Surface Mounted Magnets, Air-Gap Stator Winding, and
- 3. Internal Magnets (Flux Concentrating).


After a qualitative discussion of these geometries, we will discuss the elementary rating parameters of the machine and show how to arrive at a rating and how to estimate the torque and power vs. speed capability of the motor. Then we will discuss how the machine geometry can be used to estimate both the elementary rating parameters and the parameters used to make more detailed estimates of the machine performance.

Some of the more involved mathematical derivations are contained in appendices to this note.

# 2 Motor Morphologies

There are, of course, many ways of building permanent magnet motors, but we will consider only a few in this note. Actually, once these are understood, rating evaluations of most other geometrical arrangements should be fairly straightforward. It should be understood that the “rotor inside” vs. “rotor outside” distinction is in fact trivial, with very few exceptions, which we will note.

## 2.1 Surface Magnet Machines

Figure 1 shows the basic magnetic morphology of the motor with magnets mounted on the surface of the rotor and an otherwise conventional stator winding. This sketch does not show some of the important mechanical aspects of the machine, such as the means for fastening the permanent magnets to the rotor, so one should look at it with a bit of caution. In addition, this sketch and the other sketches to follow are not necessarily to a scale that would result in workable machines.

This figure shows an axial section of a four-pole (p = 2) machine. The four magnets are mounted on a cylindrical rotor “core”, or shaft, made of ferromagnetic material. Typically this would simply be a steel shaft. In some applications the magnets may be simply bonded to the steel. For applications in which a glue joint is not satisfactory (e.g. for high speed machines) some sort of rotor banding or retaining ring structure is required.

Rotor Core

Stator Winding (Shaft) in Slots

Stator Core

Air−Gap

Rotor Magnets

Figure 1: Axial View of a Surface Mount Motor

The stator winding of this machine is “conventional”, very much like that of an induction motor, consisting of wires located in slots in the surface of the stator core. The stator core itself is made of laminated ferromagnetic material (probably silicon iron sheets), the character and thickness of the sheets determined by operating frequency and efficiency requirements. They are required to carry alternating magnetic fields, so must be laminated to reduce eddy current losses.

This sort of machine is simple in construction. Note that the operating magnetic flux density in the air-gap is nearly the same as in the magnets, so that this sort of machine cannot have air-gap flux densities higher than that of the remanent flux density of the magnets. If low cost ferrite magnets are used, this means relatively low induction and consequently relatively low efficiency and power density. (Note the qualifier “relatively” here!). Note, however, that with modern, high performance permanent magnet materials in which remanent flux densities can be on the order of

- 1.2 T, air-gap working flux densities can be on the order of 1 T. With the requirement for slots to carry the armature current, this may be a practical limit for air-gap flux density anyway.

It is also important to note that the magnets in this design are really in the “air gap” of the machine, and therefore are exposed to all of the time- and space- harmonics of the stator winding MMF. Because some permanent magnets have electrical conductivity (particularly the higher performance magnets), any asynchronous fields will tend to produce eddy currents and consequent losses in the magnets.

- 2.2 Interior Magnet or Flux Concentrating Machines


Interior magnet designs have been developed to counter several apparent or real shortcomings of surface mount motors:

- • Flux concentrating designs allow the flux density in the air-gap to be higher than the flux density in the magnets themselves.


- • In interior magnet designs there is some degree of shielding of the magnets from high order space harmonic fields by the pole pieces.
- • There are control advantages to some types of interior magnet motors, as we will show anon. Essentially, they have relatively large negative saliency which enhances “flux weakening” for high speed operation, in rather direct analogy to what is done in DC machines.
- • Some types of internal magnet designs have (or claim) structural advantages over surface mount magnet designs.


Rotor Pole Pieces

Armature in Slots

Rotor Magnets

Non−magnetic Rotor Core (shaft)

Stator Core

Figure 2: Axial View of a Flux Concentrating Motor

The geometry of one type of internal magnet motor is shown (crudely) in Figure 2. The permanent magnets are oriented so that their magnetization is azimuthal. They are located between wedges of magnetic material (the pole pieces) in the rotor. Flux passes through these wedges, going radially at the air- gap, then azimuthally through the magnets. The central core of the rotor must be non-magnetic, to prevent “shorting out” the magnets. No structure is shown at all in this drawing, but quite obviously this sort of rotor is a structural challenge. Shown is a six-pole machine. Typically, one does not expect flux concentrating machines to have small pole numbers, because it is difficult to get more area inside the rotor than around the periphery. On the other hand, a machine built in this way but without substantial flux concentration will still have saliency and magnet shielding properties.

A second morphology for an internal magnet motor is shown in Figure 3. This geometry has been proposed for highly salient synchronous machines without permanent magnets: such machines would run on the saliency torque and are called synchronous reluctance motors. however, the saliency slots may be filled with permanent magnet material, giving them some internally generated flux as well. The rotor iron tends to short out the magnets, so that the ’bridges’ around the ends of the permanent magnets must be relatively thin. They are normally saturated.

Stator Core

Stator Slots

Air Gap

Rotor

Saliency Slots

Figure 3: Axial View of Internal Magnet Motor

At first sight, these machines appear to be quite complicated to analyze, and that judgement seems to hold up.

## 2.3 Air Gap Armature Windings

Shown in Figure 4 is a surface-mounted magnet machine with an air-gap, or surface armature winding. Such machines take advantage of the fact that modern permanent magnet materials have very low permeabilities and that, therefore, the magnetic field produced is relatively insensitive to the size of the air-gap of the machine. It is possible to eliminate the stator teeth and use all of the periphery of the air-gap for windings.

Not shown in this figure is the structure of the armature winding. This is not an issue in “conventional” stators, since the armature is contained in slots in the iron stator core. The use of an air-gap winding gives opportunities for economy of construction, new armature winding forms such as helical windings, elimination of “cogging” torques, and (possibly) higher power densities.

# 3 Zeroth Order Rating

In determining the rating of a machine, we may consider two separate sets of parameters. The first set, the elementary rating parameters, consist of the machine inductances, internal flux linkage and stator resistance. From these and a few assumptions about base and maximum speed it is possible to get a first estimate of the rating and performance of the motor. More detailed performance estimates, including efficiency in sustained operation, require estimation of other parameters. We will pay more attention to that first set of parameters, but will attempt to show how at least some of the more complete operating parameters can be estimated.

Rotor Core Stator Winding (Shaft)

Stator Core

Rotor Magnets

Figure 4: Axial View of a PM Motor With an Air-Gap Winding

## 3.1 Voltage and Current: Round Rotor

To get started, consider the equivalent circuit shown in Figure 5. This is actually the equivalent circuit which describes all round rotor synchronous machines. It is directly equivalent only to some of the machines we are dealing with here, but it will serve to illustrate one or two important points.

Ia

X

∩∩∩∩

![image 1](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile1.png>)

![image 2](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile2.png>)

![image 3](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile3.png>)

![image 4](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile4.png>)

![image 5](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile5.png>)

![image 6](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile6.png>)

![image 7](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile7.png>)

+ Vt -

+ − Ea

![image 8](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile8.png>)

![image 9](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile9.png>)

![image 10](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile10.png>)

Figure 5: Synchronous Machine Equivalent Circuit

What is shown here is the equivalent circuit of a single phase of the machine. Most motors are three-phase, but it is not difficult to carry out most of the analysis for an arbitrary number of phases. The circuit shows an internal voltage Ea and a reactance X which together with the terminal current I determine the terminal voltage V . In this picture armature resistance is ignored. If the machine is running in the sinusoidal steady state, the major quantities are of the form:

Ea = ωλa cos (ωt + δ) Vt = V cos ωt

I

ψ

V

![image 11](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile11.png>)

![image 12](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile12.png>)

![image 13](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile13.png>)

δ

Ea

jXI

Figure 6: Phasor Diagram For A Synchronous Machine

Ia = I cos (ωt − ψ)

The machine is in synchronous operation if the internal and external voltages are at the same frequency and have a constant (or slowly changing) phase relationship (δ). The relationship between the major variables may be visualized by the phasor diagram shown in Figure 3.1. The internal voltage is just the time derivative of the internal flux from the permanent magnets, and the voltage drop in the machine reactance is also the time derivative of flux produced by armature current in the air-gap and in the “leakage” inductances of the machine. By convention, the angle ψ is positive when current I lags voltage V and the angle δ is positive then internal voltage Ea leads terminal voltage V . So both of these angles have negative sign in the situation shown in Figure 3.1.

If there are q phases, the time average power produced by this machine is simply: q P = V I cos ψ 2

![image 14](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile14.png>)

For most polyphase machines operating in what is called “balanced” operation (all phases doing the same thing with uniform phase differences between phases), torque (and consequently power) are approximately constant. Since we have ignored power dissipated in the machine armature, it must be true that power absorbed by the internal voltage source is the same as terminal power, or:

q P = EaI cos (ψ − δ)

![image 15](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile15.png>)

2 Since in the steady state:

ω P = T

![image 16](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile16.png>)

p where T is torque and ω/p is mechanical rotational speed, torque can be derived from the terminal quantities by simply:

q T = p λaI cos (ψ − δ) 2

![image 17](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile17.png>)

In principal, then, to determine the torque and hence power rating of a machine it is only necessary to determine the internal flux, the terminal current capability, and the speed capability of the rotor. In fact it is almost that simple. Unfortunately, the model shown in Figure 5 is not quite complete for some of the motors we will be dealing with, and we must go one more level into machine theory.

## 3.2 A Little Two-Reaction Theory

The material in this subsection is framed in terms of three-phase (q = 3) machine theory, but it is actually generalizable to an arbitrary number of phases. Suppose we have a machine whose three-phase armature can be characterized by internal fluxes and inductance which may, in general, not be constant but is a function of rotor position. Note that the simple model we presented in the previous subsection does not conform to this picture, because it assumes a constant terminal inductance. In that case, we have:

λph = LphIph + λR (1)

![image 18](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile18.png>)

![image 19](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile19.png>)

![image 20](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile20.png>)

![image 21](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile21.png>)

![image 22](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile22.png>)

where λR is the set of internally produced fluxes (from the permanent magnets) and the stator winding may have both self- and mutual- inductances.

![image 23](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile23.png>)

Now, we find it useful to do a transformation on these stator fluxes in the following way: each armature quantity, including flux, current and voltage, is projected into a coordinate system that is fixed to the rotor. This is often called the Park’s Transformation. For a three phase machine it is:

⎡

⎢

⎣

Where the transformation and it

⎤

⎡

⎤

ud

ua

uq

= udq = Tuph = T

u

⎥

u0 ⎢

uc ⎥

b

⎣ ⎦

⎦

![image 24](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile24.png>)

![image 25](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile25.png>)

![image 26](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile26.png>)

![image 27](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile27.png>)

![image 28](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile28.png>)

![image 29](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile29.png>)

s inve

rse are:

(2)

cos θ cos(θ − 2π) cos(θ + 2π)

⎡

⎤

![image 30](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile30.png>)

![image 31](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile31.png>)

- 2 3 3

T = −sin θ −sin(θ − 2π) −sin(θ + 2π)

- 3 1 1 3 1 3


⎥ ⎦ (3)

⎢ ⎣ 2 2 2

![image 32](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile32.png>)

![image 33](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile33.png>)

![image 34](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile34.png>)

![image 35](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile35.png>)

![image 36](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile36.png>)

![image 37](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile37.png>)

![image 38](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile38.png>)

![image 39](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile39.png>)

⎡ ⎢

⎤

cosθ −sin θ 1 T−1 =

cos(θ − 23π) −sin(θ − 23π) 1 ( ) cos(θ + 2π) −sin(θ + 2π

4 3 3 ) 1 ⎥

![image 40](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile40.png>)

![image 41](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile41.png>)

⎣

⎦

![image 42](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile42.png>)

![image 43](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile43.png>)

![image 44](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile44.png>)

![image 45](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile45.png>)

nary, or phase variable frame, translate into constant quantities in the so-called “d-q” frame. For example:

It is easy to show that balanced

polyphase quantities in the statio

Ia = I cos ωt

θ = ωt + θ0 maps to:

- 2π

Ib = I cos(ωt − )

- 3


![image 46](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile46.png>)

- 2π

Ic = I cos(ωt + )

- 3


![image 47](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile47.png>)

Id = I cos θ0 Iq = −I sinθ0

Now, if θ = ωt+θ0, the transformation coordinate system is chosen correctly and the “d-” axis will correspond with the axis on which the rotor magnets are making positive flux. That happens

if, when θ = 0, phase A is linking maximum positive flux from the permanent magnets. If this is the case, the internal fluxes are:

- λaa = λf cosθ

- 2π

λab = λf cos(θ − )

- 3




![image 48](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile48.png>)

- 2π

λac = λf cos(θ + )

- 3


![image 49](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile49.png>)

Now, if we compute the fluxes in the d-q frame, we have:

λdq = LdqIdq + λR = TLphT−1Idq + λR (5)

![image 50](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile50.png>)

![image 51](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile51.png>)

![image 52](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile52.png>)

![image 53](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile53.png>)

![image 54](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile54.png>)

![image 55](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile55.png>)

![image 56](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile56.png>)

![image 57](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile57.png>)

![image 58](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile58.png>)

![image 59](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile59.png>)

![image 60](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile60.png>)

![image 61](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile61.png>)

![image 62](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile62.png>)

Now: two things should be noted here. The first is that, if the coordinate system has been chosen as described above, the flux induced by the rotor is, in the d-q frame, simply:

⎡

⎤

λf

λR =

0

⎦ (6)

⎢

⎣ 0 ⎥

![image 63](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile63.png>)

That is, the magnets produce flux only on the d- axis.

The second thing to note is that, under certain assumptions, the inductances in the d-q frame are independent of rotor position and have no mutual terms. That is:

⎡

⎤ ⎣

Ld 0 0 Ldq = TLphT−1 = 0 L

q 0 0 0 L0 ⎥ ⎦ (7)

⎢

![image 64](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile64.png>)

![image 65](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile65.png>)

![image 66](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile66.png>)

![image 67](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile67.png>)

![image 68](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile68.png>)

![image 69](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile69.png>)

![image 70](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile70.png>)

![image 71](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile71.png>)

The assertion that inductances in the d-q frame are constant is actually questionable, but it is close enough to being true and analyses that use it have proven to be close enough to being correct that it (the assertion) has held up to the test of time. In fact the deviations from independence on rotor position are small. Independence of axes (that is, absence of mutual inductances in the d-q frame) is correct because the two axes are physically orthogonal. We tend to ignore the third, or “zero” axis in this analysis. It doesn’t couple to anything else and has neither flux nor current anyway. Note that the direct- and quadrature- axis inductances are in principle straightforward to compute. They are

direct axis the inductance of one of the armature phases (corrected for the fact of multiple phases) with the rotor aligned with the axis of the phase, and

quadrature axis the inductance of one of the phases with the rotor aligned 90 electrical degrees away from the axis of that phase.

Next, armature voltage is, ignoring resistance, given by:

d d V ph = λ

= T−1λ dt dq

(8) and that the transformed armature voltage must be:

dt ph

![image 72](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile72.png>)

![image 73](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile73.png>)

![image 74](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile74.png>)

![image 75](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile75.png>)

![image 76](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile76.png>)

![image 77](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile77.png>)

![image 78](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile78.png>)

V dq = TV ph

![image 79](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile79.png>)

![image 80](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile80.png>)

![image 81](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile81.png>)

![image 82](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile82.png>)

d = T (T−1λ

) d d

dt dq

![image 83](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile83.png>)

![image 84](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile84.png>)

![image 85](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile85.png>)

![image 86](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile86.png>)

![image 87](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile87.png>)

![image 88](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile88.png>)

= λdq + (T T−1)λdq (9) dt dt

![image 89](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile89.png>)

![image 90](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile90.png>)

![image 91](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile91.png>)

![image 92](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile92.png>)

![image 93](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile93.png>)

![image 94](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile94.png>)

![image 95](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile95.png>)

![image 96](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile96.png>)

The second term in this expresses “speed voltage”. A good deal of straightforward but tedious manipulation yields:

⎤ ⎥

⎡

0 −dθdt 0 ⎢ dθ

![image 97](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile97.png>)

d T T−1 =

(10) dt dt

0 0

![image 98](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile98.png>)

![image 99](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile99.png>)

⎣

⎦

![image 100](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile100.png>)

![image 101](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile101.png>)

![image 102](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile102.png>)

![image 103](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile103.png>)

0 0 0 The direct- and quadrature- axis voltage ex

pressions are t

hen: dλd

Vd = − ωλq (11)

![image 104](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile104.png>)

dt dλq

Vq = + ωλd (12)

![image 105](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile105.png>)

dt where

dθ ω =

![image 106](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile106.png>)

dt Instantaneous power is given by:

P = VaIa + VbIb + VcIc (13) Using the transformations given above, this can be shown to be:

3 3 P = VdId + VqIq + 3V0I0 (14)

![image 107](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile107.png>)

![image 108](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile108.png>)

2 2 which, in turn, is:

3 3 dλd dλq dλ0 P = ω (λdIq − λqId) + ( Id + Iq) + 3 I0 (15)

![image 109](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile109.png>)

![image 110](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile110.png>)

![image 111](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile111.png>)

![image 112](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile112.png>)

![image 113](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile113.png>)

2 2 dt dt dt Then, noting that ω = pΩ and that (15) describes electrical terminal power as the sum of shaft power and rate of change of stored energy, we may deduce that torque is given by:

q T = p(λdIq − λqId) (16) 2

![image 114](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile114.png>)

Note that we have stated a generalization to a q- phase machine even though the derivation given here was carried out for the q = 3 case. Of course three phase machines are by far the most common case. Machines with higher numbers of phases behave in the same way (and this generalization is valid for all purposes to which we put it), but there are more rotor variables analogous to “zero axis”.

Now, noting that, in general, Ld and Lq are not necessarily equal,

λd = LdId + λf (17) λq = LqIq (18)

then torque is given by:

q T = p (λf + (Ld − Lq)Id)Iq (19) 2

![image 115](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile115.png>)

## 3.3 Finding Torque Capability

For high performance drives, we will generally assume that the power supply, generally an inverter, can supply currents in the correct spatial relationship to the rotor to produce torque in some reasonably effective fashion. We will show in this section how to determine, given a required torque (or if the torque is limited by either voltage or current which we will discuss anon), what the values of Id and Iq must be. Then the power supply, given some means of determining where the rotor is (the instantaneous value of θ), will use the inverse Park’s transformation to determine the instantaneous valued required for phase currents. This is the essence of what is known as “field oriented control”, or putting stator currents in the correct location in space to produce the required torque.

Our objective in this section is, given the elementary parameters of the motor, find the capability of the motor to produce torque. There are three things to consider here:

- • Armature current is limited, generally by heating,
- • A second limit is the voltage capability of the supply, particularly at high speed, and
- • If the machine is operating within these two limits, we should consider the optimal placement of currents (that is, how to get the most torque per unit of current to minimize losses).


Often the discussion of current placement is carried out using, as a tool to visualize what is going on, the Id, Iq plane. Operation in the steady state implies a single point on this plane. A simple illustration is shown in Figure 7. The thermally limited armature current capability is represented as a circle around the origin, since the magnitude of armature current is just the length of a vector from the origin in this space. In general, for permanent magnet machines with buried magnets, Ld < Lq, so the optimal operation of the machine will be with negative Id. We will show how to determine this optimum operation anon, but it will in general follow a curve in the Id, Iq plane as shown.

Finally, an ellipse describes the voltage limit. To start, consider what would happen if the terminals of the machine were to be short-circuited so that V = 0. If the machine is operating at sufficiently high speed so that armature resistance is negligible, armature current would be simply:

λf Id = −

![image 116](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile116.png>)

Ld Iq = 0

Now, loci of constant flux turn out to be ellipses around this point on the plane. Since terminal flux is proportional to voltage and inversely proportional to frequency, if the machine is operating with a given terminal voltage, the ability of that voltage to command current in the Id, Iq plane is an ellipse whose size “shrinks” as speed increases.

To simplify the mathematics involved in this estimation, we normalize reactances, fluxes, cur-

rents and torques. First, let us define the base flux to be simply λb = λf and the base current Ib to be the armature capability. Then we define two per-unit reactances:

LdIb xd = (20)

![image 117](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile117.png>)

λb LqIb

xq = (21) λb

![image 118](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile118.png>)

Voltage Limit Loci

i

Optimal Torque Locus

q

Armature Current Limit

Speed = Base Speed > Base

id

Short Circuit Point

Figure 7: Limits to Operation

Next, define the base torque to be:

q Tb = p λbIb 2

![image 119](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile119.png>)

and then, given per-unit currents id and iq, the per-unit torque is simply: te = (1 − (xq − xd)id) iq (22)

It is fairly straightforward (but a bit tedious) to show that the locus of current-optimal operation (that is, the largest torque for a given current magnitude or the smallest current magnitude for a given torque) is along the curve:

id = −

![image 120](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile120.png>)

![image 121](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile121.png>)

i a2 1 2 1 1 2 i2

+ 2 − + a (23) 2 4(xq − xd) 2(xq − xd) 4(xq − xd) 2

![image 122](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile122.png>)

![image 123](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile123.png>)

![image 124](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile124.png>)

![image 125](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile125.png>)

![image 126](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile126.png>)

![image 127](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile127.png>)

![image 128](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile128.png>)

i2 2 2 iq = a − 2

1 1 1 i2 − + + a (24) 4(xq − xd) 2(xq − xd) 4(xq − xd) 2

![image 129](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile129.png>)

![image 130](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile130.png>)

![image 131](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile131.png>)

![image 132](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile132.png>)

![image 133](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile133.png>)

2

The “rating point” will be the point along this curve when ia = 1, or where this curve crosses the armature capability circle in the id, iq plane. It should be noted that this set of expressions only works for salient machines. For non-salient machines, of course, torque-optimal current is on the q-axis. In general, for machines with saliency, the “per-unit” torque will not be unity at the rating, so that the rated, or “Base Speed” torque is not the “Base” torque, but:

Tr = Tb × te (25) where te is calculated at the rating point (that is, ia = 1 and id and iq as per (23) and (24)).

For sufficiently low speeds, the power electronic drive can command the optimal current to produce torque up to rated. However, for speeds higher than the “Base Speed”, this is no longer true. Define a per-unit terminal flux:

V ψ =

![image 134](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile134.png>)

ωλb Operation at a given flux magnitude implies:

ψ2 = (1 + xdid)2 + (xqiq)2

which is an ellipse in the id, iq plane. The Base Speed is that speed at which this ellipse crosses the point where the optimal current curve crosses the armature capability. Operation at the highest attainable torque (for a given speed) generally implies d-axis currents that are higher than those on the optimal current locus. What is happening here is the (negative) d-axis current serves to reduce effective machine flux and hence voltage which is limiting q-axis current. Thus operation above the base speed is often referred to as “flux weakening”.

The strategy for picking the correct trajectory for current in the id, iq plane depends on the value of the per-unit reactance xd. For values of xd > 1, it is possible to produce some torque at any speed. For values of xd < 1, there is a speed for which no point in the armature current capability is within the voltage limiting ellipse, so that useful torque has gone to zero. Generally, the maximum torque operating point is the intersection of the armature current limit and the voltage limiting ellipse:

![image 135](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile135.png>)

xd xd 2 x2q − ψ2 + 1 id = −

+ (26) x2q − x2d

![image 136](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile136.png>)

![image 137](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile137.png>)

![image 138](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile138.png>)

x2q − x2d x2q − x2d

![image 139](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile139.png>)

iq = 1 − i2d (27)

It may be that there is no intersection between the armature capability and the voltage limiting ellipse. If this is the case and if xd < 1, torque capability at the given speed is zero.

If, on the other hand, xd > 1, it may be that the intersection between the voltage limiting ellipse and the armature current limit is not the maximum torque point. To find out, we calculate the maximum torque point on the voltage limiting ellipse. This is done in the usual way by differentiating torque with respect to id while holding the relationship between id and iq to be on the ellipse. The algebra is a bit messy, and results in:

![image 140](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile140.png>)

- 3xd (xq − xd) − x2d 3xd (xq − xd) − x2d 2 (xq − xd)(ψ2 − 1) + xd

id = − − + (28)

- 4x2d (xq − xd) 4x2d (xq − xd) 2(xq − xd)x2d


![image 141](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile141.png>)

![image 142](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile142.png>)

![image 143](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile143.png>)

1 iq = ψ2 − (1 + xdid)2 (29) xq

![image 144](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile144.png>)

![image 145](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile145.png>)

Ordinarily, it is probably easiest to compute (28) and (29) first, then test to see if the currents are outside the armature capability, and if they are, use (26) and (27).

These expressions give us the capability to estimate the torque-speed curve for a machine. As an example, the machine described by the parameters cited in Table 1 is a (nominal) 3 HP, 4-pole, 3000 RPM machine.

The rated operating point turns out to have the following attributes:

Table 1: Example Machine

![image 146](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile146.png>)

D- Axis Inductance 2.53 mHy Q- Axis Inductance 6.38 mHy Internal Flux 58.1 mWb Armature Current 30 A

Table 2: Operating Characteristics of Example Machine

![image 147](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile147.png>)

Per-Unit D-Axis Current At Rating Point id -.5924 Per-Unit Q-Axis Current At Rating Point iq .8056 Per-Unit D-Axis Reactance xd 1.306 Per-Unit Q-Axis Reactance xq 3.294 Rated Torque (Nm) Tr 9.17 Terminal Voltage at Base Point (V) 97

The loci of operation in the Id, Iq plane is shown in Figure 8. The armature current limit is shown only in the second and third quadrants, so shows up as a semicircle. The two ellipses correspond with the rated point (the larger ellipse) and with a speed that is three times rated (9000 RPM). The torque-optimal current locus can be seen running from the origin to the rating point, and the higher speed operating locus follows the armature current limit. Figure 9 shows the torque/speed and power/speed curves. Note that this sort of machine only approximates “constant power” operation at speeds above the “base” or rating point speed.

# 4 Parameter Estimation

We are now at the point of estimating the major parameters of the motors. Because we have a number of different motor geometries to consider, and because they share parameters in not too orderly a fashion, this section will have a number of sub-parts. First, we calculate flux linkage, then reactance.

## 4.1 Flux Linkage

Given a machine which may be considered to be uniform in the axial direction, flux linked by a single, full-pitched coil which spans an angle from zero to π/p, is:

φ =

π

![image 148](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile148.png>)

p BrRldφ 0

where Br is the radial flux through the coil. And, if Br is sinusoidally distributed this will have a peak value of

2RlBr φp =

![image 149](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile149.png>)

p

PM Brushless Machine Current Loci

60

40

20

Q-AxisCurrent(A)

0

- -60

- -40

- -20


-80 -60 -40 -20 0 20

D-Axis Current (A)

### Figure 8: Operating Current Loci of Example Machine

PM Brushless Machine

10

8

Torque,N-m

6

4

2

0

0 1000 2000 3000 4000 5000 6000 7000 8000 9000

4000

3000

Power,Watts

2000

1000

0

0 1000 2000 3000 4000 5000 6000 7000 8000 9000

Speed, RPM

### Figure 9: Torque- and Power-Speed Capability

Now, if the actual winding has Na turns, and using the pitch and breadth factors derived in Appendix 1, the total flux linked is simply:

2RlB1Nakw λf = (30)

![image 150](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile150.png>)

p where

kw = kpkb

α kp = sin

![image 151](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile151.png>)

2

sin mγ kb = 2

![image 152](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile152.png>)

msin γ2 The angle α is the pitch angle,

![image 153](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile153.png>)

![image 154](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile154.png>)

Np α = 2πp

![image 155](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile155.png>)

Ns

where Np is the coil span (in slots) and Ns is the total number of slots in the stator. The angle γ is the slot electrical angle:

2πp γ =

![image 156](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile156.png>)

Ns Now, what remains to be found is the space fundamental magnetic flux density B1. In Appendix 2 it is shown that, for magnets in a surface-mount geometry, the magnetic field at the surface of the magnetic gap is:

B1 = µ0M1kg (31) where the space-fundamental magnetization is:

Br 4 pθm M1 = sin

![image 157](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile157.png>)

![image 158](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile158.png>)

![image 159](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile159.png>)

µ0 π 2 where Br is remanent flux density of the permanent magnets and θm is the magnet angle.

and where the factor that describes the geometry of the magnetic gap depends on the case. For magnets inside and p = 1,

Rp−1 kg = s

p p+1 p+1 p 2p 1 p

p 2p R2 − R1 + R 1 p s − i p 1 p − 1 i

2 R1− − R − R R + 2

![image 160](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile160.png>)

![image 161](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile161.png>)

![image 162](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile162.png>)

For magnets inside and p = 1,

1 1 k = R2 R2 + R2

R2 g o

R 2 2 − 1 i l g s − Ri2 2 R1

![image 163](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile163.png>)

![image 164](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile164.png>)

![image 165](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile165.png>)

For the case of magnets outside and p = 1:

Rp−1 p k = i

p +1 p+1 p g 2p 2p R2 − R + R2p 1 Rs − Ri p + 1 1 p − 1 s

R1−p − R21−p

![image 166](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile166.png>)

![image 167](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile167.png>)

![image 168](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile168.png>)

and for magnets outside and p = 1,

1 1 kg = R2 2 2

R2 2 − R

+ Rs log

Rs2 − Ri2 2 1

![image 169](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile169.png>)

![image 170](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile170.png>)

![image 171](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile171.png>)

R1

Where Rs and Ri are the outer and inner magnetic boundaries, respectively, and R2 and R1 are the outer and inner boundaries of the magnets.

Note that for the case of a small gap, in which both the physical gap g and the magnet thickness hm are both much less than rotor radius, it is straightforward to show that all of the above expressions approach what one would calculate using a simple, one-dimensional model for the permanent magnet:

hm kg →

![image 172](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile172.png>)

g + hm

This is the whole story for the winding-in-slot, narrow air-gap, surface magnet machine. For airgap armature windings, it is necessary to take into account the radial dependence of the magnetic field.

## 4.2 Air-Gap Armature Windings

With no windings in slots, the conventional definition of winding factor becomes difficult to apply. If, however, each of the phase belts of the winding occupies an angular extent θw, then the equivalent to (31) is:

sin pθw kw = 2

![image 173](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile173.png>)

![image 174](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile174.png>)

pθ2w

![image 175](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile175.png>)

Next, assume that the “density” of conductors within each of the phase belts of the armature winding is uniform, so that the density of turns as a function of radius is:

2Nar N(r) =

![image 176](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile176.png>)

Rwo2 − Rwi2

This just expresses the fact that there is more azimuthal room at larger radii, so with uniform density the number of turns as a function of radius is linearly dependent on radius. Here, Rwo and Rwi are the outer and inner radii, respectively, of the winding.

Now it is possible to compute the flux linked due to a magnetic field distribution: Rwo 2lNakwr 2r λf = µ0Hr(r)dr (32) Rwi p Rwo2 − Rwi2

![image 177](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile177.png>)

![image 178](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile178.png>)

Note the form of the magnetic field as a function of radius expressed in 80 and 81 of the second appendix. For the “winding outside” case it is:

Hr = A rp−1 + Rs2pr−p−1 Then a winding with all its turns concentrated at the outer radius r = Rwo would link flux: 2lRwokw 2lRwokw λc = µ0Hr(Rwo) = µ0A p p p

Rwo−1 + Rs2pRwo−p−1

![image 179](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile179.png>)

![image 180](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile180.png>)

Carrying out (32), it is possible, then, to express the flux linked by a thick winding to the flux that would have been linked by a radially concentrated winding at its outer surface by:

λf kt =

![image 181](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile181.png>)

λc where, for the winding outside, p = 2 case:

2 1 − x2+p ξ2p 1 − x2−p kt =

+ 2 + p 2 − p

![image 182](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile182.png>)

![image 183](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile183.png>)

![image 184](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile184.png>)

(1 − x2) (1 + ξ2p)

(33)

where we have used the definitions ξ = Rwo/Rs and x = Rwi/Rwo. In the case of winding outside, p = 2,

ξ4

2 1 − x4 kt =

− log x (34)

![image 185](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile185.png>)

![image 186](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile186.png>)

(1 − x2) (1 + ξ2p) 4

In a very similar way, we can define a winding factor for a thick winding in which the reference radius is at the inner surface. (Note: this is done because the inner surface of the inside winding is likely to be coincident with the inner ferromagnetic surface, as the outer surface of the outer winding ls likely to be coincident with the outer ferromagnetic surface). For p = 2:

2x−p 1 − x2+p 2p 1 − x2−p kt = + (ηx) (35)

![image 187](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile187.png>)

![image 188](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile188.png>)

![image 189](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile189.png>)

(1 − x2) (1 + η2p) 2 + p 2 − p and for p = 2:

2x−2 x kt =

1 − 4

− (ηx)4 log x (1 − x2) (1 + η2p) 4

(36)

![image 190](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile190.png>)

![image 191](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile191.png>)

where η = Ri/Rwi So, in summary, the flux linked by an air-gap armature is given by:

2RlB1Nakwkt λf = (37) p

![image 192](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile192.png>)

where B1 is the flux density at the outer radius of the physical winding (for outside winding machines) or at the inner radius of the physical winding (for inside winding machines). Note that the additional factor kt is a bit more than one (it approaches unity for thin windings), so that, for small pole numbers and windings that are not too thick, it is almost correct and in any case “conservative” to take it to be one.

## 4.3 Interior Magnet Motors:

For the flux concentrating machine, it is possible to estimate air-gap flux density using a simple reluctance model.

The air- gap permeance of one pole piece is:

Rθp ℘ag = µ0l

![image 193](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile193.png>)

g where θp is the angular width of the pole piece.

And the incremental permeance of a magnet is:

hml ℘m = µ0

![image 194](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile194.png>)

wm

The magnet sees a unit permeance consisting of its own permeance in series with one half of each of two pole pieces (in series) :

℘ag Rθp wm ℘u = =

![image 195](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile195.png>)

![image 196](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile196.png>)

![image 197](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile197.png>)

℘m 4g hm Magnetic flux density in the magnet is:

℘u Bm = B0

![image 198](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile198.png>)

1 + ℘u And then flux density in the air gap is:

2hm 2hmwm Bg = Bm = B0

![image 199](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile199.png>)

![image 200](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile200.png>)

Rθp 4ghm + Rθpwm The space fundamental of that can be written as:

4 pθp wm B1 = sin B0 γm

![image 201](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile201.png>)

![image 202](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile202.png>)

![image 203](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile203.png>)

π 2 2g where we have introduced the shorthand:

1 γm =

![image 204](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile204.png>)

1 + wgm θ4p hR

![image 205](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile205.png>)

![image 206](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile206.png>)

![image 207](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile207.png>)

m

The flux linkage is then computed as before: 2RlB1Nakw λf = (38) p

![image 208](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile208.png>)

## 4.4 Winding Inductances

The next important set of parameters to compute are the d- and q- axis inductances of the machine. We will consider three separate cases, the winding-in-slot, surface magnet case, which is magnetically “round”, or non-salient, the air-gap winding case, and the flux concentrating case which is salient, or has different direct- and quadrature- axis inductances.

- 4.4.1 Surface Magnets, Windings in Slots


In this configuration there is no saliency, so that Ld = Lq. There are two principal parts to inductance, the air-gap inductance and slot leakage inductance. Other components, including end turn leakage, may be important in some configurations, and they would be computed in the same way as for an induction machine. If magnet thickness is not too great, we may make the narrow air-gap assumption, in which case the fundamental part of air-gap inductance is:

q 4 µ 2 L = a

0N kw2 lRs d1 (39) 2 π p2(g + hm)

![image 209](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile209.png>)

![image 210](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile210.png>)

![image 211](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile211.png>)

Here, g is the magnetic gap, including the physical rotational gap and any magnet retaining means that might be used. hm is the magnet thickness.

Since the magnet thickness is included in the air-gap, the air-gap permeance may not be very large, so that slot leakage inductance may be important. To estimate this, assume that the slot shape is rectangular, characterized by the following dimensions:

hs height of the main portion of the slot ws width of the top of the main portion of the slot hd height of the slot depression

- wd slot depression opening Of course not all slots are rectangular: in fact in most machines the slots are trapezoidal in


shape to maintain teeth cross-sections that are radially uniform. However, only a very small error (a few percent) is incurred in calculating slot permeance if the slot is assumed to be rectangular and the top width is used (that is the width closest to the air-gap). Then the slot permeance is, per unit length:

1 hs hd P = µ0 +

![image 212](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile212.png>)

![image 213](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile213.png>)

![image 214](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile214.png>)

3 ws wd

Assume for the rest of this discussion a standard winding, with m slots in each phase belt (this assumes, then, that the total number of slots is Ns = 2pqm), and each slot holds two halfcoils. (A half-coil is one side of a coil which, of course, is wound in two slots). If each coil has Nc turns (meaning Na = 2pmNc) , then the contribution to phase self-inductance of one slot is, if both half-coils are from the same phase, 4lPNc2. If the half-coils are from different phases, then the contribution to self inductance is lPNc2 and the magnitude of the contribution to mutual inductance is lPNc2. (Some caution is required here. For three phase windings the mutual inductance is negative, so are the senses of the currents in the two other phases, so the impact of “mutual leakage” is to increase the reactance. This will be true for other numbers of phases as well, even if the algebraic sign of the mutual leakage inductance is positive, in which case so will be the sense of the other- phase current.)

We will make two other assumptions here. The standard one is that the winding “coil throw”,

or span between sides of a coil, is N2ps − Nsp. Nsp is the coil “short pitch”. The other is that each phase belt will overlap with, at most two other phases: the ones on either side in sequence. This

![image 215](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile215.png>)

last assumption is immediately true for three- phase windings (because there are only two other phases. It is also likely to be true for any reasonable number of phases.

Noting that each phase occupies 2p(m − Nsp) slots with both coil halves in the same slot and 2pNsp slots in which one coil half shares a slot with each of two different phases, we can write down the two components of slot leakage inductance, self- and mutual:

Las = 2pl (m − Nsp) (2Nc) 2 + 2NspNc2 Lam = −2plNspNc2

For a three- phase machine, then, the total slot leakage inductance is:

La = Las − Lam = 2plPNc2 (4m − Nsp) For a uniform, symmetric winding with an odd number of phases, it is possible to show that the effective slot leakage inductance is:

2π La = Las − 2Lam cos

![image 216](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile216.png>)

q

Total synchronous inductance is the sum of air-gap and leakage components: so far this is: Ld = Ld1 + La

- 4.4.2 Air-Gap Armature Windings It is shown in Appendix 1 that the inductance of a single-phase of an air-gap winding is:


where the harmonic components are:

La = Lnp

n

⎡ ⎣

8 µ0lk2 2 1 − x2−kγ2k 1 − x2+k L = wn

Na k π k(1 − x2)2

![image 217](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile217.png>)

![image 218](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile218.png>)

![image 219](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile219.png>)

(4 − k2)( 1 − γ2k) ξ2k 1 − xk+2 2 2 2

ξ−2k 1 − x −k 2k + 2

+ 2 (2 + k) (1 − γ

![image 220](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile220.png>)

![image 221](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile221.png>)

) (2 − k ) (γ−2k − 1) 1 − γ−2kx2+k 1 − x2−k k 1 − x2

⎤ ⎦

+ − (4 − k2)(γ − 2k − 1) 4 − k2 2

![image 222](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile222.png>)

![image 223](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile223.png>)

![image 224](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile224.png>)

where we have used the following shorthand coefficients:

Rwi x =

![image 225](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile225.png>)

Rwo Ri

γ =

![image 226](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile226.png>)

Rs Rwo

ξ =

![image 227](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile227.png>)

Rs This fits into the conventional inductance framework: 4 µ0N2R Ln = a s

Lkwn2

ka π N2p2g

![image 228](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile228.png>)

![image 229](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile229.png>)

if we assign the “thick armature” coefficient to be:

⎡

2gk 1 1 − x2−kγ2k 1 − x2+k ka =

![image 230](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile230.png>)

![image 231](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile231.png>)

![image 232](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile232.png>)

⎣

Rwo (1 − x2)2 2

( − k ) ( 1 − γ2k) ξ2k 1 − xk+2 2 ξ−2k 1 − x2−k 2

4

+ 2 + (2 + k) (1 − γ2k) (2 − k)2 (γ−2k − 1)

![image 233](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile233.png>)

![image 234](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile234.png>)

⎤ ⎦

1 − γ−2kx2+k 1 − x2−k k 1 − x2

+ − (4 − k2)(γ − 2k − 1) 4 − k2 2

![image 235](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile235.png>)

![image 236](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile236.png>)

![image 237](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile237.png>)

and k = np and g = Rs − Ri is the conventionally defined “air gap”. If the aspect ratio Ri/Rs is not too far from unity, neither is ka. In the case of p = 2, the fundamental component of ka is:

2gk 1 1 − x4 2γ4 + x4 1 − γ4 γ4 2 ξ4 1 − x4 2 ka = − log x + (log x) +

![image 238](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile238.png>)

![image 239](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile239.png>)

![image 240](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile240.png>)

![image 241](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile241.png>)

![image 242](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile242.png>)

![image 243](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile243.png>)

Rwo (1 − x2)2 8 4(1 − γ4) ξ4 (1 − γ4) 16 (1 − γ4 )

For a q-phase winding, a good approximation to the inductance is given by just the first space harmonic term, or:

RsLkwn2

q 4 µ0N2 Ld = a

ka 2 π n2p2g

![image 244](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile244.png>)

![image 245](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile245.png>)

![image 246](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile246.png>)

- 4.4.3 Internal Magnet Motor


The permanent magnets will have an effect on reactance because the magnets are in the main flux path of the armature. Further, they affect direct and quadrature reactances differently, so that the machine will be salient. Actually, the effect on the direct axis will likely be greater, so that this type of machine will exhibit “negative” saliency: the quadrature axis reactance will be larger than the direct- axis reactance.

A full- pitch coil aligned with the direct axis of the machine would produce flux density:

µ0NaI Br =

![image 247](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile247.png>)

2g 1 + Rθ4gp whm

![image 248](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile248.png>)

![image 249](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile249.png>)

m

Note that only the pole area is carrying useful flux, so that the space fundamental of radial flux density is:

µ0NaI 4 sin pθm B1 = 2

![image 250](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile250.png>)

![image 251](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile251.png>)

![image 252](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile252.png>)

![image 253](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile253.png>)

2g π 1 + whm Rθp

![image 254](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile254.png>)

![image 255](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile255.png>)

m 4g

Then, since the flux linked by the winding is:

2RlNakwB1 λa =

![image 256](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile256.png>)

p The d- axis inductance, including mutual phase coupling, is (for a q- phase machine):

q 4 µ0Na2Rlkw2 pθp Ld = γm sin

![image 257](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile257.png>)

![image 258](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile258.png>)

![image 259](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile259.png>)

![image 260](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile260.png>)

2 π p2g 2

The quadrature axis is quite different. On that axis, the armature does not tend to push flux through the magnets, so they have only a minor effect. What effect they do have is due to the fact that the magnets produce a space in the active air- gap. Thus, while a full- pitch coil aligned with the quadrature axis will produce an air- gap flux density:

µ0NI Br =

![image 261](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile261.png>)

g the space fundamental of that will be:

µ0NI 4 B1 =

pθt 1 − sin

![image 262](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile262.png>)

![image 263](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile263.png>)

![image 264](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile264.png>)

2 where θt is the angular width taken out of the pole by the magnets. So that the expression for quadrature axis inductance is:

g π

q 4 µ0N2R Lq = a

lkw2 pθt

1 − sin 2 π p2g 2

![image 265](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile265.png>)

![image 266](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile266.png>)

![image 267](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile267.png>)

![image 268](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile268.png>)

# 5 Current Rating and Resistance

The last part of machine rating is its current capability. This is heavily influenced by cooling methods, for the principal limit on current is the heating produced by resistive dissipation. Generally, it is possible to do first-order design estimates by assuming a current density that can be handled by a particular cooling scheme. Then, in an air-gap winding:

θwe wo − Rwi Ja 2

NaIa = R2 2

![image 269](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile269.png>)

and note that, usually, the armature fills the azimuthal space in the machine: 2qθwe = 2π For a winding in slots, nearly the same thing is true: if the rectangular slot model holds true: 2qNaIa = NshswsJs

where we are using Js to note slot current density. Now, suppose we can characterize the total slot area by a “space factor” λs which is the ratio between total slot area and the annulus occupied by the slots: for the rectangular slot model:

Nshsws λs =

![image 270](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile270.png>)

π Rwo2 − Rwi2

where Rwi = R+hd and Rwo = Rwi+hs in a no rmal, stator outside winding. In this case, Ja = Jsλs and the two types of machines can be evaluated in the same way.

It would seem apparent that one would want to make λs as large as possible, to permit high currents. The limit on this is that the magnetic teeth between the conductors must be able to carry the air-gap flux, and making them too narrow would cause them to saturate. The peak of the time fundamental magnetic field in the teeth is, for example,

2πR Bt = B1

![image 271](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile271.png>)

Nswt where wt is the width of a stator tooth:

2π(R + hd) wt = − ws Ns so that

![image 272](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile272.png>)

B1 Bt ≈

![image 273](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile273.png>)

1 − λs

## 5.1 Resistance

Winding resistance may be estimated as the length of the stator conductor divided by its area and its conductivity. The length of the stator conductor is:

lc = 2lNafe

where the “end winding factor” fe is used to take into account the extra length of the end turns (which is usually not negligible). The area of each turn of wire is, for an air-gap winding :

θwe R2 Aw = wo

− Rwi2

λw 2 Na

![image 274](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile274.png>)

![image 275](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile275.png>)

where λw, the “packing factor” relates the area of conductor to the total area of the winding. The resistance is then just:

4lN2 Ra = a

![image 276](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile276.png>)

θwe Rwo2 − Rwi2 λwσ and, of course, σ is the conductivity of the co nductor.

For windings in slots the expression is almost the same, simply substituting the total slot area:

2qlN2 Ra = a

![image 277](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile277.png>)

Nshswsλwσ

The end turn allowance depends strongly on how the machine is made. One way of estimating what it might be is to assume that the end turns follow a roughly circular path from one side of the machine to the other. The radius of this circle would be, very roughly, Rw/p, where Rw is the average radius of the winding: Rw ≈ (Rwo + Rwi)/2

Then the end-turn allowance would be:

πRw fe = 1 +

![image 278](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile278.png>)

pl

# 6 Appendix 1: Air-Gap Winding Inductance

In this appendix we use a simple two-dimensional model to estimate the magnetic fields and then inductances of an air-gap winding. The principal limiting assumption here is that the winding is uniform in the zˆ direction, which means it is long in comparison with its radii. This is generally not true, nevertheless the answers we will get are not too far from being correct. The style of analysis used here can be carried into a three-dimensional, or quasi-three dimensional domain to get much more precise answers, at the expense of a very substantial increase in complexity.

The coordinate system to be used is shown in Figure 10. To maintain generality we have four radii: Ri and Rs are ferromagnetic boundaries, and would of course correspond with the machine shaft and the stator core. The winding itself is carried between radii R1 and R2, which correspond with radii Rwi and Rwo in the body of the text. It is assumed that the armature is carrying a current in the z- direction, and that this current is uniform in the radial dimension of the armature. If a single phase of the armature is carrying current, that current will be:

NaIa Jz0 = θ

![image 279](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile279.png>)

2 R22 − R12

we

![image 280](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile280.png>)

Outer Magnetic Boundary

R

s

Winding

R

i

R

1 R

Inner Magnetic Boundary

2

Figure 10: Coordinate System for Inductance Calculation

over the annular wedge occupied by the phase. The resulting distribution can be fourier analyzed, and the n-th harmonic component of this will be (assuming the coordinate system has been chosen appropriately):

4 θwe 4 NaIa Jzn = Jz0 sin n = kwn

![image 281](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile281.png>)

![image 282](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile282.png>)

![image 283](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile283.png>)

![image 284](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile284.png>)

nπ 2 π R22 − R12 where the n-th harmonic winding factor is:

sin nθwe kwn = 2

![image 285](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile285.png>)

![image 286](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile286.png>)

nθwe2 and note that θwe is the electrical winding angle:

![image 287](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile287.png>)

θwe = pθw

Now, it is easiest to approach this problem using a vector potential. Since the divergence of flux density is zero, it is possible to let the magnetic flux density be represented by the curl of a vector potential:

![image 288](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile288.png>)

![image 289](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile289.png>)

B = ∇ × A Taking the curl of that:

∇ × ∇ × A = µ0J = ∇∇ · A − ∇2A and using the Coulomb gage

![image 290](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile290.png>)

![image 291](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile291.png>)

![image 292](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile292.png>)

![image 293](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile293.png>)

![image 294](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile294.png>)

∇ · A = 0

- we have a reasonable tractable partial differential equation in the vector potential: ∇2A = −µ0J


![image 295](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile295.png>)

![image 296](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile296.png>)

![image 297](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile297.png>)

Now, since in our assumption there is only a z- directed component of J, we can use that one component, and in circular cylindrical coordinates that is:

1 ∂ ∂Az 1 ∂2

r + Az = −µ0Jz r ∂r ∂r r2 ∂θ2

![image 298](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile298.png>)

![image 299](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile299.png>)

![image 300](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile300.png>)

![image 301](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile301.png>)

![image 302](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile302.png>)

For this problem, all variables will be varying sinusoidally with angle, so we will assume that angular dependence ejkθ. Thus:

1 ∂ ∂Az k2

r − Az = −µ0Jz (40) r ∂r ∂r r2

![image 303](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile303.png>)

![image 304](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile304.png>)

![image 305](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile305.png>)

![image 306](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile306.png>)

This is a three-region problem. Note the regions as:

i Ri < r < R1 w R1 < r < R2 o R2 < r < Rs

For i and o, the current density is zero and an appropriate solution to (40) is: Az = A+rk + A−r−k

In the region of the winding, w, a particular solution must be used in addition to the homogeneous solution, and

Az = A+rk + A−r−k + Ap where, for k = 2,

µ0Jzr2 Ap = −

![image 307](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile307.png>)

4 − k2 or, if k = 2,

µ0Jzr2 1 Ap = − l

og r −

![image 308](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile308.png>)

![image 309](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile309.png>)

4 And, of course, the two pertinent components of the magnetic flux density are:

4

1 ∂Az Br =

![image 310](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile310.png>)

![image 311](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile311.png>)

r ∂θ

∂Az Bθ = −

![image 312](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile312.png>)

∂r

Next, it is necessary to match boundary conditions. There are six free variables and correspondingly there must be six of these boundary conditions. They are the following:

- • At the inner and outer magnetic boundaries, r = Ri and r = Rs, the azimuthal magnetic field must vanish.
- • At the inner and outer radii of the winding itself, r = R1 and r = R2, both radial and


azimuthal magnetic field must be continuous. These conditions may be summarized by:

kAi+Rik−1 − kAi−Ri−k−1 = 0 kAo+Rsk−1 − kAo−Rs−k−1 = 0

w k−1 w −k−1 µ0JzR2 A+R2 + A−R2 − 2 = Ao+R2k−1 + Ao−R−k−1 4 − k 2

![image 313](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile313.png>)

w µ0

2

JzR2 − + 2 − 2 + = −kAo Rk−1 + kAo R−k−1

kA Rk−1

+ kAwR−k−1

4 − k2 + 2 − 2 Aw

![image 314](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile314.png>)

µ Rk−1 0

JzR1

+ 1 + Aw−R1−k−1 − = Ai Rk−1 + Ai R−k−1

4 − k2 + 1 − 1 −kAwRk−1 + kAwR−k−1

![image 315](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile315.png>)

2µ0JzR1 + 1 − 1 + = −kAi Rk−1 A

2 + k i−R1−k−1

4 − k + 1

![image 316](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile316.png>)

Note that we are carrying this out here only for the case of k = 2. The k = 2 case may be obtained by substituting its particular solution in at the beginning or by using L’Hopital’s rule on the final solution. This set may be solved (it is a bit tedious but quite straightforward) to yield, for the winding region:

µ0Jz Rs2kR2−k − R2k 2−k R2+k 2+k

R − A 2 1 + 2

R1 z rk

= i

![image 317](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile317.png>)

![image 318](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile318.png>)

![image 319](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile319.png>)

2k (2 − k) Rs2k − Ri2k (2 + k) Rs2k − Ri2k ⎛ R22−k − R2−k R−2kR2+ k − 2k 2 +k

⎞

⎤ ⎠ ⎦

+⎝ 1 i 1 k 2k

R− R

r− − r2 (2 − k) Ri−2k − Rs−2k (2 + k) Ri−2k − R−2k 4 k2

+ s 2

![image 320](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile320.png>)

![image 321](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile321.png>)

![image 322](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile322.png>)

s −

Now, the inductance linked by any single, full-pitched loop of wire located with one side at azimuthal position θ and radius r is:

λi = 2lAz(r,θ)

To extend this to the whole winding, we integrate over the area of the winding the incremental flux linked by each element times the turns density. This is, for the n-th harmonic of flux linked:

R2

4lkwnNa λn =

Az(r)rdr R22 − R12 R1

![image 323](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile323.png>)

Making the appropriate substitutions for current into the expression for vector potential, this becomes:

8 µ0lk2 N2 2k 2−k 2k 2−k 2+k 2+k k+2 k+2 λ = wn a

Ia Rs R2 − Ri R1 R − − n + 2

R1 R2 R1 π k R2 2 − R12 2 (2 − k)

![image 324](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile324.png>)

![image 325](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile325.png>)

![image 326](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile326.png>)

![image 327](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile327.png>)

![image 328](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile328.png>)

Rs2k − Ri2k (2 + k) R22k − Ri2k k + 2

− − ⎤ s

⎞

+⎛ R−2k 2+k −2k 2+k 2−k 2−k 4 4

R22−k − R12−k

⎝ R2 − Ri R1 R2 − R 1 2k R2 − R1 (2 − k) Ri−2 Rs 2k (2 + k

+ s

![image 329](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile329.png>)

![image 330](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile330.png>)

![image 331](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile331.png>)

![image 332](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile332.png>)

![image 333](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile333.png>)

⎠

⎦

Ri−2k − R 2k 2 − k 4 − k2 4

k − − )

# 7 Appendix 2: Permanent Magnet Field Analysis

This section is a field analysis of the kind of radially magnetized, permanent magnet structures commonly used in electric machinery. It is a fairly general analysis, which will be suitable for use with either surface or in-slot windings, and for the magnet inside or the magnet outside case.

This is a two-dimensional layout suitable for situations in which field variation along the length of the structure is negligible.

# 8 Layout

The assumed geometry is shown in Figure 11. Assumed iron (highly permeable) boundaries are at radii Ri and Rs. The permanent magnets, assumed to be polarized radially and alternately (i.e. North-South ...), are located between radii R1 and R2. We assume there are p pole pairs (2p magnets) and that each magnet subsumes an electrical angle of θme. The electrical angle is just p times the physical angle, so that if the magnet angle were θme = π, the magnets would be touching.

Outer Magnetic Boundary

R

s

Magnets

R

i

R

1 R

Inner Magnetic

2

Boundary

Figure 11: Axial View of Magnetic Field Problem

If the magnets are arranged so that the radially polarized magnets are located around the azimuthal origin (θ = 0), the space fundamental of magnetization is:

![image 334](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile334.png>)

![image 335](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile335.png>)

M = irM0 cos pθ (41) where the fundamental magnitude is:

4 θme Brem M0 = sin (42) π 2 µ0

![image 336](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile336.png>)

![image 337](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile337.png>)

![image 338](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile338.png>)

and Brem is the remanent magnetization of the permanent magnet.

Since there is no current anywhere in this problem, it is convenient to treat magnetic field as the gradient of a scalar potential:

![image 339](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile339.png>)

H = −∇ψ (43) The divergence of this is:

∇2ψ = −∇ · H (44)

![image 340](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile340.png>)

Since magnetic flux density is divergence-free,

![image 341](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile341.png>)

∇ · B = 0 (45) we have:

![image 342](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile342.png>)

![image 343](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile343.png>)

∇ · H = −∇ · M (46) or:

2 1 ∇ ψ = ∇ · M = M0 cos pθ (47) r

![image 344](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile344.png>)

![image 345](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile345.png>)

Now, if we let the magnetic scalar potential be the sum of particular and homogeneous parts:

ψ = ψp + ψh (48) where ∇2ψh = 0, then:

2 1 ∇ ψp = M0 cos pθ (49) r

![image 346](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile346.png>)

We can find a suitable solution to the particular part of this in the region of magnetization by trying:

ψp = Crγ cos pθ (50) Carrying out the Laplacian on this:

1 ∇ p − p cospθ = M0 cos pθ (51)

2ψ = Crγ−2 γ2 2

![image 347](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile347.png>)

r which works if γ = 1, in which case:

M0r ψp = cospθ (52) 1 − p2

![image 348](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile348.png>)

Of course this solution holds only for the region of the magnets: R1 < r < R2, and is zero for the regions outside of the magnets.

A suitable homogeneous solution satisfies Laplace’s equation, ∇2ψh = 0, and is in general of the form:

ψh = Arp cos pθ + Br−p cos pθ (53) Then we may write a trial total solution for the flux density as:

Ri < r < R1 ψ = A1rp + B1r−p cos pθ (54) M

- R1 < r < R2 ψ = A2rp + B −p 0

r 2r + cos pθ (55) 1 − p2

- R2 < r < Rs ψ = A3rp + B3r−p cos pθ (56)


![image 349](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile349.png>)

The boundary conditions at the inner and outer (assumed infinitely permeable) boundaries at r = Ri and r = Rs require that the azimuthal field vanish, or ∂ψ∂θ = 0, leading to:

![image 350](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile350.png>)

B1 = −Ri2pA1 (57) B3 = −Rs2pA3 (58)

At the magnet inner and outer radii, Hθ and Br must be continuous. These are: 1 ∂ψ Hθ = − (59) r ∂θ

![image 351](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile351.png>)

![image 352](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile352.png>)

∂ Br = µ0

ψ − + Mr ∂r

(60)

![image 353](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile353.png>)

These become, at r = R1: p−1 2p −p−1 p−1 −p−1 M −pA1 R1 − Ri R1 = −p A2R1 + B2R1 − p 0 (61)

![image 354](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile354.png>)

1 − p2 −pA1 R1 p−1 + Ri2pR1−p−1 = −p A2R1 p− 1 − B2R1−p−1

M0 − + M0 (62)

![image 355](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile355.png>)

1 − p2 and at r = R2:

p 1 2 p 1 p 1 p 1 M0 −pA3 R2− − RspR2− − = −p A2R2− + B2R2− − − p (63)

![image 356](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile356.png>)

1 − p2 −pA3 R p−1 + Rs2pR−p−1 = −p A2R p−1 p 1 0

M 2 2 2 − B2R2− − − + M0 (64)

![image 357](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile357.png>)

1 − p2 Some small-time manipulation of these yields:

M B 1 + R1 (65)

A1 R1 p − Ri2pR1−p = A2R1 p + 2R−p 0

![image 358](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile358.png>)

1 − p2 A1 R1 p + Ri2pR−p p p

M0 1 = A2R1 − B2R1− + pR1 (66)

![image 359](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile359.png>)

1 − p2 A3 R2 p − Rs2pR2−p = A2R2 p + B2R−p

M0 2 + R2 (67) 1 − p2

![image 360](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile360.png>)

M

A R2 p + Rs2pR2−p = A2R2p − B2R2−p + pR2 0 (68)

3

![image 361](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile361.png>)

1 − p2 Taking sums and differences of the first and second and then third and fourth of these we obtain: p p 1 + p 2A1R1 = 2A2R1 + R1M0 (69) 1 − p2 2p −p −p p − 1 2A1Ri R1 = −2B2R1 + R1M0 (70)

![image 362](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile362.png>)

![image 363](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile363.png>)

1 − p2 p p 1 + p

2A3R2 = 2A2R2 + R2M0 (71)

![image 364](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile364.png>)

1 − p2 2A3Rs2pR−p p

p − 1 2 = −2B2R2− + R2M0 (72) 1 − p2

![image 365](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile365.png>)

and then multiplying through by appropriate factors (R2p and R1p) and then taking sums and differences of these,

p p p p M0 p + 1 (A1 − A3)R1R2 = (R1R2 − R2R1) (73)

![image 366](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile366.png>)

![image 367](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile367.png>)

2 1 − p2 A1Ri 2p − A3Rs2p R1−pR−p p p

M0 p − 1 2 = R1R2− − R2R1− (74) 2 1 − p2

![image 368](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile368.png>)

![image 369](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile369.png>)

Dividing through by the appropriate groups:

R1R2p − R2R1p M0 1 + p

A1 − A3 = p p (75) R1R2 2 1 − p2 −p p

![image 370](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile370.png>)

![image 371](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile371.png>)

![image 372](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile372.png>)

2p 2p R1R2 − R2R− −

M0 p 1 1 i 3 s R1−pR−p

A R − A R = 1

(76) 2 2 1 − p2

![image 373](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile373.png>)

![image 374](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile374.png>)

![image 375](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile375.png>)

and then, by multiplying the top equation by Rs2p and subtracting:

p p −p −p 2p 2p R1R2 − R2R1 M0 1 + p 1R

M A 2

R 2 − R2R 0 p − 1 1 s − Ri = p p R p −

R 1

(77) 1 2 2 1 p R1 R2 2 1 − p2

![image 376](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile376.png>)

![image 377](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile377.png>)

![image 378](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile378.png>)

![image 379](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile379.png>)

![image 380](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile380.png>)

![image 381](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile381.png>)

R R − 2 s −p −p

This is readily solved for the field coefficients A1 and A3: M0 p + 1 1 p 1−p

− 1 1+p R −

p 1+p 2p 2p 2 1 − R2 Rs + R2 − R

A1 = − 2p

(78) s − Ri p 1 p − 1

2 R − 2 1

![image 382](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile382.png>)

![image 383](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile383.png>)

![image 384](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile384.png>)

M0 1 1−p 1−p 2p 1 1+p 1+p A3 = − p p R − R −

2 2 R1 2 Rs − Ri −

R2 Ri −

(79)

![image 385](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile385.png>)

![image 386](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile386.png>)

![image 387](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile387.png>)

1 p 1

1 + p 2

Now, noting that the scalar potential is, in region 1 (radii less than the magnet),

ψ = A1(rp − Ri2pr−p)cos pθ r < R1 ψ = A3(rp − Rs2pr−p)cos pθ r > R2 and noting that p(p + 1)/(p2 − 1) = p/(p − 1) and p(p − 1)/(p2 − 1) = p/(p + 1), magnetic field is:

r < R1 (80) M0 p 1−p 1−p 2p p 1+p 1+p p−1 2p

Hr = 2p 2p R1 − R2 Rs + R2 − R1 r + Ri r−p−1 cos pθ 2 Rs − Ri p − 1 p + 1 r > R2 (81)

![image 388](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile388.png>)

![image 389](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile389.png>)

![image 390](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile390.png>)

M0 p 1−p 1−p 2p p 1+p 1+p Hr = R1 − R R + R − R rp−1 r− −1 2

+ Rs2p p co s − i − 1 i p + 1

2p 2p pθ R R

s p 2 2 1

![image 391](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile391.png>)

![image 392](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile392.png>)

![image 393](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile393.png>)

The case of p = 1 appears to be a bit troublesome here, but is easily handled by noting that:

p 1−p 1−p R2 lim R − p→1 p − 1 1

R2 = log

![image 394](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile394.png>)

![image 395](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile395.png>)

R1

Now: there are a number of special cases to consider. For the iron-free case, Ri → 0 and R2 → ∞, this becomes, simply, for r < R1:

M0 p 1−p 1 p Hr = R

− R2− rp−1 cos pθ (82)

![image 396](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile396.png>)

![image 397](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile397.png>)

2 p − 1 1

Note that for the case of p = 1, the limit of this is

M0 R2 Hr = log cos θ

![image 398](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile398.png>)

![image 399](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile399.png>)

2 R1 and for r > R2:

M0 p p+1 p+1 Hr = R −

R 2 + 1

![image 400](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile400.png>)

![image 401](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile401.png>)

p 1 2

r−(p+1) cos pθ

For the case of a machine with iron boundaries and windings in slots, we are interested in the fields at the boundaries. In such a case, usually, either Ri = R1 or Rs = R2. The fields are: at the outer boundary: r = Rs:

Rsp−1 p p+1 p+1 p 2p 1 Hr = M0 2p 2p R − R + R R −p − R1−p cos pθ

![image 402](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile402.png>)

![image 403](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile403.png>)

![image 404](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile404.png>)

Rs − Ri p + 1 2 1 p − 1 i 1 2 or at the inner boundary: r = Ri:

Rip−1 p p+1 p+1 p 1 Hr = M0 2p 2p R2 − R1 + Rs2p R11−p − R2−p cos pθ

![image 405](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile405.png>)

![image 406](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile406.png>)

![image 407](<c5edfb0f28f7c1b1b4d1588f179074c6_MIT6_685F13_chapter7_images/imageFile407.png>)

Rs − Ri p + 1 p − 1

MIT OpenCourseWare http://ocw.mit.edu

- 6.685 Electric Machines Fall 2013


For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

