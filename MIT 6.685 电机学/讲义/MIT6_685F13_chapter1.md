# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines Class Notes 1: Electromagnetic Forces

c 2003 James L. Kirtley Jr.

# 1 Introduction

Stator

Bearings

Stator Conductors

Rotor

|Air Gap|
|---|


Rotor Conductors

Shaft End Windings

Figure 1: Form of Electric Machine

This section of notes discusses some of the fundamental processes involved in electric machinery. In the section on energy conversion processes we examine the two major ways of estimating electromagnetic forces: those involving thermodynamic arguments (conservation of energy) and field methods (Maxwell’s Stress Tensor). But first it is appropriate to introduce the topic by describing a notional rotating electric machine.

Electric machinery comes in many different types and a strikingly broad range of sizes, from those little machines that cause cell ’phones and pagers to vibrate (yes, those are rotating electric machines) to turbine generators with ratings upwards of a Gigawatt. Most of the machines with which we are familiar are rotating, but linear electric motors are widely used, from shuttle drives in weaving machines to equipment handling and amusement park rides. Currently under development are large linear induction machines to be used to launch aircraft. It is our purpose in this subject to develop an analytical basis for understanding how all of these different machines work. We start, however, with a picture of perhaps the most common of electric machines.

# 2 Electric Machine Description:

Figure 1 is a cartoon drawing of a conventional induction motor. This is a very common type of electric machine and will serve as a reference point. Most other electric machines operate in

a fashion which is the same as the induction machine or which differ in ways which are easy to reference to the induction machine.

Most (but not all!) machines we will be studying have essentially this morphology. The rotor of the machine is mounted on a shaft which is supported on some sort of bearing(s). Usually, but not always, the rotor is inside. I have drawn a rotor which is round, but this does not need to be the case. I have also indicated rotor conductors, but sometimes the rotor has permanent magnets either fastened to it or inside, and sometimes (as in Variable Reluctance Machines) it is just an oddly shaped piece of steel. The stator is, in this drawing, on the outside and has windings. With most of the machines we will be dealing with, the stator winding is the armature, or electrical power input element. (In DC and Universal motors this is reversed, with the armature contained on the rotor: we will deal with these later).

In most electrical machines the rotor and the stator are made of highly magnetically permeable materials: steel or magnetic iron. In many common machines such as induction motors the rotor and stator are both made up of thin sheets of silicon steel. Punched into those sheets are slots which contain the rotor and stator conductors.

Figure 2 is a picture of part of an induction machine distorted so that the air-gap is straightened out (as if the machine had infinite radius). This is actually a convenient way of drawing the machine and, we will find, leads to useful methods of analysis.

Stator Core

Stator Conductors In Slots

Air Gap

Rotor Conductors In Slots

Figure 2: Windings in Slots

What is important to note for now is that the machine has an air gap g which is relatively small (that is, the gap dimension is much less than the machine radius r). The air-gap also has a physical length l. The electric machine works by producing a shear stress in the air-gap (with of course side effects such as production of “back voltage”). It is possible to define the average airgap shear stress, which we will refer to as τ. Total developed torque is force over the surface area times moment (which is rotor radius):

T = 2πr2ℓ < τ > Power transferred by this device is just torque times speed, which is the same as force times

surface velocity, since surface velocity is u = rΩ: Pm = ΩT = 2πrℓ < τ > u If we note that active rotor volume is , the ratio of torque to volume is just: T

= 2 < τ > Vr

![image 1](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile1.png>)

Now, determining what can be done in a volume of machine involves two things. First, it is clear that the volume we have calculated here is not the whole machine volume, since it does not include the stator. The actual estimate of total machine volume from the rotor volume is actually quite complex and detailed and we will leave that one for later. Second, we need to estimate the value of the useful average shear stress. Suppose both the radial flux density Br and the stator surface current density Kz are sinusoidal flux waves of the form:

√

![image 2](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile2.png>)

2B0 cos (pθ − ωt) Kz =

Br =

√

![image 3](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile3.png>)

2K0 cos (pθ − ωt)

Note that this assumes these two quantities are exactly in phase, or oriented to ideally produce torque, so we are going to get an “optimistic” bound here. Then the average value of surface traction is:

- 1 2π

< τ >= BrKzdθ = B0K0

- 2π 0


![image 4](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile4.png>)

The magnetic flux density that can be developed is limited by the characteristics of the magnetic materials (iron) used. Current densities are a function of technology and are typically limited by how much effort can be put into cooling and the temperature limits of insulating materials. In practice, the range of shear stress encountered in electric machinery technology is not terribly broad: ranging from a few kPa in smaller machines to about 100 kPa in very large, well cooled machines.

It is usually said that electric machines are torque producing devices, meaning tht they are defined by this shear stress mechanism and by physical dimensions. Since power is torque times rotational speed, high power density machines necessarily will have high shaft speeds. Of course there are limits on rotational speed as well, arising from centrifugal forces which limit tip velocity.

Our first step in understanding how electric machinery works is to understand the mechanisms which produce forces of electromagnetic origin.

# 3 Energy Conversion Process:

In a motor the energy conversion process can be thought of in simple terms. In “steady state”, electric power input to the machine is just the sum of electric power inputs to the different phase terminals:

Mechanical power is torque times speed:

Pe = viii

i

Pm = TΩ

Electro-

Mechanical

Electric Power In Mechanical Power Out

Converter

Losses: Heat, Noise, Windage,...

Figure 3: Energy Conversion Process

And the sum of the losses is the difference: Pd = Pe − Pm

It will sometimes be convenient to employ the fact that, in most machines, dissipation is small enough to approximate mechanical power with electrical power. In fact, there are many situations in which the loss mechanism is known well enough that it can be idealized away. The “thermodynamic” arguments for force density take advantage of this and employ a “conservative” or lossless energy conversion system.

### 3.1 Energy Approach to Electromagnetic Forces:

f

+v Magnetic Field x

- System

Figure 4: Conservative Magnetic Field System

To start, consider some electromechanical system which has two sets of “terminals”, electrical and mechanical, as shown in Figure 4. If the system stores energy in magnetic fields, the energy stored depends on the state of the system, defined by (in this case) two of the identifiable variables: flux (λ), current (i) and mechanical position (x). In fact, with only a little reflection, you should be able to convince yourself that this state is a single-valued function of two variables and that the energy stored is independent of how the system was brought to this state.

Now, all electromechanical converters have loss mechanisms and so are not themselves conservative. However, the magnetic field system that produces force is, in principle, conservative in the

sense that its state and stored energy can be described by only two variables. The “history” of the system is not important.

It is possible to chose the variables in such a way that electrical power into this conservative system is:

dλ

Pe

= vi = i

![image 5](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile5.png>)

dt Similarly, mechanical power out of the system is:

dx dt

Pm = fe

![image 6](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile6.png>)

The difference between these two is the rate of change of energy stored in the system: dWm

= Pe dt − Pm

![image 7](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile7.png>)

It is then possible to compute the change in energy required to take the system from one state to another by:

- a

Wm(a) − Wm(b) = idλ

- b


− fedx where the two states of the system are described by a = (λa,xa) and b = (λb,xb)

If the energy stored in the system is described by two state variables, λ and x, the total differential of stored energy is:

∂Wm ∂Wm dWm = dλ + dx

![image 8](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile8.png>)

![image 9](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile9.png>)

∂λ ∂x and it is also:

dWm = idλ − fedx So that we can make a direct equivalence between the derivatives and:

∂ fe

W

= − ∂xm

![image 10](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile10.png>)

In the case of rotary, as opposed to linear, motion, torque Te takes the place of force fe and angular displacement θ takes the place of linear displacement x. Note that the product of torque and angle has the same units as the product of force and distance (both have units of work, which in the International System of units is Newton-meters or Joules.

In many cases we might consider a system which is electricaly linear, in which case inductance is a function only of the mechanical position x.

λ(x) = L(x)i

In this case, assuming that the energy integral is carried out from λ = 0 (so that the part of the integral carried out over x is zero),

λ 1 1 λ2 λdλ =

Wm =

![image 11](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile11.png>)

![image 12](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile12.png>)

![image 13](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile13.png>)

0 L(x) 2 L(x) This makes

- 1

= − λ2

∂ 1

- 2 ∂x L(x)


fe

![image 14](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile14.png>)

![image 15](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile15.png>)

![image 16](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile16.png>)

Note that this is numerically equivalent to

fe

- 1

= − i2

∂

L(x)

- 2 ∂x


![image 17](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile17.png>)

![image 18](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile18.png>)

This is true only in the case of a linear system. Note that substituting L(x)i = λ too early in the derivation produces erroneous results: in the case of a linear system it produces a sign error, but in the case of a nonlinear system it is just wrong.

- 3.1.1 Example: simple solenoid


Consider the magnetic actuator shown in cartoon form in Figure 5. The actuator consists of a circular rod of ferromagnetic material (very highly permeable) that can move axially (the xdirection) inside of a stationary piece, also made of highly permeable material. A coil of N turns carries a current I. The rod has a radius R and spacing from the flat end of the stator is the variable dimension x. At the other end there is a radial clearance between the rod and the stator g. Assume g ≪ R. If the axial length of the radial gaps is ℓ = R/2, the area of the radial gaps is the same as the area of the gap between the rod and the stator at the variable gap.

R/2

g

x R

CL

µ

µ

N turns

Figure 5: Solenoid Actuator The permeances of the variable width gap is:

πR2 1 =

µ P 0

![image 19](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile19.png>)

x

and the permeance of the radial clearance gap is, if the gap dimension is small compared with the radius:

R2 2 = =

2µ0πRℓ µ π P 0

![image 20](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile20.png>)

![image 21](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile21.png>)

g g The inductance of the coil system is:

N2 1 2 µ0πR2N2 L = = N2 P P =

![image 22](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile22.png>)

![image 23](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile23.png>)

![image 24](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile24.png>)

R1 + R2 P2 + P2 x + g Magnetic energy is:

- 0 1 λ2 λ2 idλ = = 0

x + g

- 0 2 L(x) 2 µ0πR2N2


λ Wm =

![image 25](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile25.png>)

![image 26](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile26.png>)

![image 27](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile27.png>)

![image 28](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile28.png>)

And then, of course, force of electric origin is:

λ2 = 0

∂W

d 1

= − m

fe

∂x − 2 dx L(x) Here that is easy to carry out:

![image 29](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile29.png>)

![image 30](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile30.png>)

![image 31](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile31.png>)

![image 32](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile32.png>)

d 1 1

=

![image 33](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile33.png>)

![image 34](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile34.png>)

![image 35](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile35.png>)

dx L µ0πR2N2 So that the force is:

λ2 (x) = − 0

1 2 µ0πR2N2 Given that the system is to be excited by a current, we may at this point substitute for flux:

fe

![image 36](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile36.png>)

![image 37](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile37.png>)

µ0πR2Ni λ = L(x)i =

![image 38](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile38.png>)

x + g and then total force may be seen to be:

πR2N2 i2 (x + g)2 2

µ

= − 0

fe

![image 39](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile39.png>)

![image 40](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile40.png>)

The force is ‘negative’ in the sense that it tends to reduce x, or to close the gap.

- 3.1.2 Multiply Excited Systems


There may be (and in most electric machine applications there will be) more than one source of electrical excitation (more than one coil). In such systems we may write the conservation of energy expression as:

− fedx

dWm = ikdλk

k

which simply suggests that electrical input to the magnetic field energy storage is the sum (in this case over the index k) of inputs from each of the coils. To find the total energy stored in the system it is necessary to integrate over all of the coils (which may and in general will have mutual inductance).

Wm = i · dλ

![image 41](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile41.png>)

![image 42](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile42.png>)

Of course, if the system is conservative, Wm(λ1,λ2,... ,x) is uniquely specified and so the actual path taken in carrying out this integral will not affect the value of the resulting energy.

- 3.1.3 Coenergy


We often will describe systems in terms of inductance rather than its reciprocal, so that current, rather than flux, appears to be the relevant variable. It is convenient to derive a new energy variable, which we will call co-energy, by:

Wm′ = λiii − Wm

i

and in this case it is quite easy to show that the energy differential is (for a single mechanical variable) simply:

dWm′ = λkdik + fedx

k

so that force produced is:

∂W′ fe = m ∂x

![image 43](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile43.png>)

### 3.2 Example: Synchronous Machine

Stator Gap

A’

θ Rotor

- A

A’

B

- B’

- B

B’

- C


- C’ C


C’ A

F’

F

µ

F

F’

µ

Figure 6: Cartoon of Synchronous Machine

Consider a simple electric machine as pictured in Figure 6 in which there is a single winding on a rotor (call it the field winding and a polyphase armature with three identical coils spaced at uniform locations about the periphery. We can describe the flux linkages as:

- λa = Laia + Labib + Labic + M cos(pθ)if

- 2π

λb = Labia + Laib + Labic + M cos(pθ − )if

- 3




![image 44](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile44.png>)

- 2π

λc = Labia + Labib + Laic + M cos(pθ + )if

- 3


![image 45](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile45.png>)

- 2π 2π

λf = M cos(pθ)ia + M cos(pθ − )ib + M cos(pθ + ) + Lfif

- 3 3


![image 46](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile46.png>)

![image 47](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile47.png>)

It is assumed that the flux linkages are sinusoidal functions of rotor position. As it turns out, many electrical machines work best (by many criteria such as smoothness of torque production)

if this is the case, so that techniques have been developed to make those flux linkages very nearly sinusoidal. We will see some of these techniques in later chapters of these notes. For the moment, we will simply assume these dependencies. In addition, we assume that the rotor is magnetically ’round’, which means the stator self inductances and the stator phase to phase mutual inductances are not functions of rotor position. Note that if the phase windings are identical (except for their angular position), they will have identical self inductances. If there are three uniformly spaced windings the phase-phase mutual inductances will all be the same.

Now, this system can be simply described in terms of coenergy. With multiple excitation it is important to exercise some care in taking the coenergy integral (to ensure that it is taken over a valid path in the multi-dimensional space). In our case there are actually five dimensions, but only four are important since we can position the rotor with all currents at zero so there is no contribution to coenergy from setting rotor position. Suppose the rotor is at some angle θ and that the four currents have values ia0, ib0, ic0 and if0. One of many correct path integrals to take would be:

Wm′ =

+

+

+

ia0

Laiadia 0

ib0

(Labia0 + Laib) dib 0

ic0

(Labia0 + Labib0 + Laic)dic 0

if0 2π 2π

M cos(pθ)ia0 + M cos(pθ − )ib0 + M cos(pθ + )ic0 + Lfif 0 3 3

![image 48](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile48.png>)

![image 49](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile49.png>)

dif

The result is: W′

- 1

m = La i2a0 + i2b0 + ico2 + Lab (iaoib0 + iaoic0 + icoib0)

- 2


![image 50](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile50.png>)

+Mif0

- 2π 2π 1

ia0 cos(pθ) + ib0 cos(pθ − ) + ic0 cos(pθ + ) 2

- 3 3


+ Lfi 2 f0

![image 51](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile51.png>)

![image 52](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile52.png>)

![image 53](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile53.png>)

Since there are no variations of the stator inductances with rotor position θ, torque is easily given by:

∂W′ Te = m

2 π

π 2

ia0 sin(pθ) + ib0 sin(pθ − ) + ico sin(pθ + ) ∂θ 3 3

= −pMif0

![image 54](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile54.png>)

![image 55](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile55.png>)

![image 56](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile56.png>)

- 3.2.1 Current Driven Synchronous Machine Now assume that we can drive this thing with currents:


ia0 = Ia cos ωt ib0 = Ia cos ω

if0 = If

2π t − 3

![image 57](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile57.png>)

- 2π

ic0 = Ia cos ω t +

- 3


![image 58](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile58.png>)

and assume the rotor is turning at synchronous speed: pθ = ωt + δi Noting that cos xsin y = 21 sin(x − y) + 12 sin(x + y), we find the torque expression above to be:

![image 59](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile59.png>)

![image 60](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile60.png>)

- 1 1

Te = −pMIaIf sin δi + sin(2ωt + δi)

- 2 2 π


![image 61](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile61.png>)

![image 62](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile62.png>)

- 1 1 4

+ sinδi + sin

- 2 2


2ωt + δi − 3

![image 63](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile63.png>)

![image 64](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile64.png>)

![image 65](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile65.png>)

- 1 1 4π sinδi + sin 2ωt + δi +
- 2 2 3

The sine functions on the left add and the ones on the right cancel, leaving:

- 3


+

![image 66](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile66.png>)

![image 67](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile67.png>)

![image 68](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile68.png>)

Te = − pMIaIf sinδi 2

![image 69](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile69.png>)

And this is indeed one way of looking at a synchronous machine, which produces steady torque if the rotor speed and currents all agree on frequency. Torque is related to the current torque angle δi. As it turns out such machines are not generally run against current sources, but we will take up actual operation of such machines later.

# 4 Field Descriptions: Continuous Media

While a basic understanding of electromechanical devices is possible using the lumped parameter approach and the principle of virtual work as described in the previous section, many phenomena in electric machines require a more detailed understanding which is afforded by a continuum approach. In this section we consider a fields-based approach to energy flow using Poynting’s Theorem and then a fields based description of forces using the Maxwell Stress Tensor. These techniques will both be useful in further analysis of what happens in electric machines.

### 4.1 Field Description of Energy Flow: Poyting’s Theorem

Start with Faraday’s Law:

∂B ∇ × E = − ∂t

![image 70](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile70.png>)

and Ampere’s Law:

∇ × H = J Multiplying the first of these by H and the second by E and taking the difference: ∂B H · ∇ × E − E · ∇ × H = ∇ · E × H = − H · E J dt − · On the left of this expression is the divergence of electromagnetic energy flow: S = E × H

![image 71](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile71.png>)

Here, S is the celebrated Poynting flow which describes power in an electromagnetic field sysstem. (The units of this quantity is watts per square meter in the International System). On the right hand side are two terms: H · ∂Bdt is rate of change of magnetic stored energy. The second term, E · J looks a lot like power dissipation. We will discuss each of these in more detail. For the moment, however, note that the divergence theorem of vector calculus yields:

![image 72](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile72.png>)

S vo ume ∇ · dv = l

S ·  nda

that is, the volume integral of the divergence of the Poynting energy flow is the same as the Poynting energy flow over the surface of the volume in question. This integral becomes:

∂B S ·  nda = − E · J + H

volume · ∂t

![image 73](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile73.png>)

dv

which is simply a realization that the total energy flow into a region of space is the same as the volume integral over that region of the rate of change of energy stored plus the term that looks like dissipation. Before we close this, note that, if there is motion of any material within the system, we can use the empirical expression for transformation of electric field between observers moving with respect to each other. Here the ’primed’ frame is moving with respeect to the ’unprimed’ frame with the velocity  v

E′ = E +  v × B

This transformation describes, for example, the motion of a charged particle such as an electron under the influence of both electric and magnetic fields. Now, if we assume that there is material motion in the system we are observing and if we assign  v to be the velocity of that material, so that E′ is measured in a frame in which thre is no material motion (that is the frame of the material itself), the product of electric field and current density becomes:

E · J = E′ −  v × B · J = E′ · J −  v × B · J = E′ · J +  v · J × B

In the last step we used the fact that in a scalar triple product the order of the scalar (dot) and vector (cross) products can be interchanged and that reversing the order of terms in a vector (cross) product simply changes the sign of that product. Now we have a ready interpretation for what we have calculated:

If the ’primed’ coordinate system is actually the frame of material motion,

1 · J =

σ| J|2 which is easily seen to be dissipation and is positive definite if material conductivity σ is positive. The last term is obviously conversion of energy from electromagnetic to mechanical form:

E′

![image 74](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile74.png>)

 v · J × B =  v · F where we have now identified force density to be:

F = J × B

This is the Lorentz Force Law, which describes the interaction of current with magnetic field to produce force. It is not, however, the complete story of force production in electromechanical systems. As we learned earlier, changes in geometry which affect magnetic stored energy can also produce force. Fortunately, a complete description of electromechanical force is possible using only magnetic fields and that is the topic of our next section.

### 4.2 Field Description of Forces: Maxwell Stress Tensor

Forces of electromagnetic origin, because they are transferred by electric and magnetic fields, are the result of those fields and may be calculated once the fields are known. In fact, if a surface can be established that fully encases a material body, the force on that body can be shown to be the integral of force density, or traction over that surface.

The traction τ derived by taking the cross product of surface current density and flux density on the air-gap surface of a machine (above) actually makes sense in view of the empirically derived Lorentz Force Law: Given a (vector) current density and a (vector) flux density. This is actually enough to describe the forces we see in many machines, but since electric machines have permeable magnetic material and since magnetic fields produce forces on permeable material even in the absence of macroscopic currents it is necessary to observe how force appears on such material. A suitable empirical expression for force density is:

1 F = J × B − 2

![image 75](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile75.png>)

H · H ∇µ

where H is the magnetic field intensity and µ is the permeability. Now, note that current density is the curl of magnetic field intensity, so that:

- 1

× µH − H H µ

- 2 1


F = ∇ × H

· ∇

![image 76](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile76.png>)

= µ ∇ × H × H − H · H ∇µ

![image 77](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile77.png>)

2 And, since:

1 ∇ × H × H = H · ∇

H · H

H − 2∇ orce den it is:

![image 78](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile78.png>)

f s y

- 1 H ·

- 1

∇ H − µ∇ H

- 2 · H −


- 2


F = µ

![image 79](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile79.png>)

![image 80](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile80.png>)

1

= µ H · ∇ H − ∇

µ 2

H · H

![image 81](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile81.png>)

H · H ∇µ

This expression can be written by components: the component of force in the i’th dimension is:

Fi = µ

∂ ∂ 1

Hk Hi µ H2 k ∂xk − ∂xi 2 k k

![image 82](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile82.png>)

![image 83](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile83.png>)

![image 84](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile84.png>)

The first term can be written as: µ

∂ ∂ ∂

Hk Hi = µHkHi Hi µHk k ∂xk k ∂ xk − k ∂xk

![image 85](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile85.png>)

![image 86](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile86.png>)

![image 87](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile87.png>)

The last term in this expression is easily shown to be divergence of magnetic flux density, which is zero:

∂

∇ · B =

µHk = 0 k ∂xk

![image 88](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile88.png>)

Using this, we can write force density in a more compact form as:

∂ Fk =

µ µHiHk − δik H2

![image 89](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile89.png>)

![image 90](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile90.png>)

∂xi 2 n n

where we have used the Kroneker delta δik = 1 if i = k, 0 otherwise. Note that this force density is in the form of the divergence of a tensor:

∂ Fk = Tik

![image 91](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile91.png>)

∂xi or

F = ∇ · T

![image 92](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile92.png>)

![image 93](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile93.png>)

In this case, force on some object that can be surrounded by a closed surface can be found by using the divergence theorem:

f = Fdv = vol

T vol ∇ · dv = T ·  nda

![image 94](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile94.png>)

![image 95](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile95.png>)

![image 96](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile96.png>)

![image 97](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile97.png>)

or, if we note surface traction to be τi = k Tiknk , where n is the surface normal vector, then the total force in direction i is just:

f = τida =

s

Tiknkda k

The interpretation of all of this is less difficult than the notation suggests. This field description of forces gives us a simple picture of surface traction, the force per unit area on a surface. If we just integrate this traction over the area of some body we get the whole force on the body.

Note one more thing about this notation. Sometimes when subscripts are repeated as they are here the summation symbol is omitted. Thus we would write τi = k Tiknk = Tiknk.

### 4.3 Example: Linear Induction Machine

Figure 7 shows a highly simplified picture of a single sided linear induction motor. This is not how most linear induction machines are actually built, but it is possible to show through symmetry arguments that the analysis we can carry out here is actually valid for other machines of this class.

This machine consists of a stator (the upper surface) which is represented as a surface current on the surface of a highly permeable region. The moving element consists of a thin layer of conducting material on the surface of a highly permeable region. The moving element (or ’shuttle’) has a velocity u with respect to the stator and that motion is in the x direction. The stator surface current density is assumed to be:

Kz = Re Kzej(ωt−kx)

![image 98](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile98.png>)

## K

## g

## z

µ

## y

## u

## x

µ

σ

## K

## s

## s

Figure 7: Simple Model of single sided linear induction machine

Note that we are ignoring some important effects, such as those arising from finite length of the stator and of the shuttle. Such effects can be quite important, but we will leave those until later, as they are what make linear motors interesting.

Viewed from the shuttle for which the dimension in the direction of motion is x′ − x − ut′, the relative frequency is:

ωt − kx = (ω − ku)t − kx′ = ωst − kx′

Now, since the shuttle surface can support a surface current and is excited by magnetic fields which are in turn excited by the stator currents, it is reasonable to assume that the form of rotor current is the same as that of the stator:

Ks = Re Ksej(ωst−kx′) Ampere’s Law is, in this situation:

![image 99](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile99.png>)

∂Hy g = Kz + Ks

![image 100](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile100.png>)

∂x which is, in complex amplitudes:

K Hy = z

+ Ks −jkg

![image 101](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile101.png>)

![image 102](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile102.png>)

![image 103](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile103.png>)

![image 104](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile104.png>)

The y- component of Faraday’s Law is, assuming the problem is uniform in the z- direction:

−jωsBy = jkE′z or

![image 105](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile105.png>)

![image 106](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile106.png>)

ω z = − sµ0H

E′

k y

![image 107](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile107.png>)

![image 108](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile108.png>)

![image 109](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile109.png>)

A bit of algebraic manipulation yields expressions for the complex amplitudes of rotor surface current and gap magnetic field:

σ Ks

−j µ0kω2sg s

![image 110](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile110.png>)

=

Kz k2g

![image 111](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile111.png>)

1 + jmu0ωsσs

![image 112](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile112.png>)

![image 113](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile113.png>)

![image 114](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile114.png>)

j K Hy = z kg 1 + j muk02ωgsσs

![image 115](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile115.png>)

![image 116](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile116.png>)

![image 117](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile117.png>)

![image 118](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile118.png>)

![image 119](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile119.png>)

To find surface traction, the Maxwell Stress Tensor can be evaluated at a surface just below the stator (on this surface the x- directed magnetic field is simply Hx = Kz. Thus the traction is

![image 120](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile120.png>)

![image 121](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile121.png>)

τx = Txy = µ0HxHy and the average of this is:

µ0 < τx >= Re H 2 x

Hy∗ This is: µ

![image 122](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile122.png>)

![image 123](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile123.png>)

![image 124](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile124.png>)

µ0 1 |Kz|2 0kω2sgσs < τx >=

![image 125](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile125.png>)

![image 126](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile126.png>)

![image 127](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile127.png>)

![image 128](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile128.png>)

![image 129](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile129.png>)

2 kg 1 + µ0kω2sgσs 2

![image 130](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile130.png>)

Now, if we consider electromagnetic power flow (Poynting ’s Theorem): in the y- direction: Sy = EzHx And since in the frame of the shuttle E′z = −ωksµ0Hy

![image 131](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile131.png>)

![image 132](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile132.png>)

![image 133](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile133.png>)

- 1 ωs µ0 µ0ωsσs

< Sy′ >= − k2g 2

ωs K = < τ >

- 2 k kg 1 + µ0kω2sσs 2 z


![image 134](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile134.png>)

| | − k x g

![image 135](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile135.png>)

![image 136](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile136.png>)

![image 137](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile137.png>)

![image 138](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile138.png>)

![image 139](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile139.png>)

![image 140](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile140.png>)

![image 141](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile141.png>)

Similarly, evaluated in the frame of the stator: ω

< Sy >= − < τ k − x >

![image 142](<06deccf046b565a8295e5ada36b252df_MIT6_685F13_chapter1_images/imageFile142.png>)

This shows what we already suspected: the electromagnetic power flow from the stator is the force density on the shuttle times the wave velocity. The electromagnetic ower flow into the shuttle is the same force density times the ’slip’ velocity. The difference between these two is the power converted to mechanical form and it is the force density times the shuttle velocity.

### 4.4 Rotating Machines

The use of this formulation in rotating machines is a bit tricky because, at lest formally, directional vectors must have constant identity if an integral of forces is to become a total force. In cylindrical coordinates, of course, the directional vectors are not of constant identity. However, with care and understanding of the direction of traction and how it is integrated we can make use of the MST approach in rotating electric machines.

Now, if we go back to the case of a circular cylinder and are interested in torque, it is pretty clear that we can compute the circumferential force by noting that the normal vector to the cylinder is just the radial unit vector, and then the circumferential traction must simply be:

τθ = µ0HrHθ

Assuming that there are no fluxes inside the surface of the rotor, simply integrating this over the surface gives azimuthal force. In principal this is the same as surrounding the surface of the rotor by a continuum of infinitely small boxes, one surface just outside the rotor and with a normal facing outward, the other surface just inside with normal facing inward. (Of course the MST is zero on this inner surface). Then multiplying by radius (moment arm) gives torque. The last step is to note that, if the rotor is made of highly permeable material, the azimuthal magnetic field just outside the rotor is equal to surface current density.

# 5 Generalization to Continuous Media

Now, consider a system with not just a multiplicity of circuits but a continuum of current-carrying paths. In that case we could identify the co-energy as:

Wm′ = λ( a)dJ area · d a

where that area is chosen to cut all of the current carrying conductors. This area can be picked to be perpedicular to each of the current filaments since the divergence of current is zero. The flux λ is calculated over a path that coincides with each current filament (such paths exist since current has zero divergence). Then the flux is:

λ( a) = B · d n

Now, if we use the vector potential A for which the magnetic flux density is:

B = ∇ × A the flux linked by any one of the current filaments is:

λ( a) = A · dℓ

where dℓ is the path around the current filament. This implies directly that the coenergy is:

Wm′ = A dℓdJ d a area J

· ·

Now: it is possible to make dℓ coincide with d a and be parallel to the current filaments, so that:

Wm′ = A vol · dJdv

### 5.1 Permanent Magnets

Permanent magnets are becoming an even more important element in electric machine systems. Often systems with permanent magnets are approached in a relatively ad-hoc way, made equivalent to a current that produces the same MMF as the magnet itself.

The constitutive relationship for a permanent magnet relates the magnetic flux density B to magnetic field H and the property of the magnet itself, the magnetization M.

B = µ0 H + M

Now, the effect of the magnetization is to act as if there were a current (called an amperian current) with density:

J∗ = ∇ × M

Note that this amperian current “acts” just like ordinary current in making magnetic flux density. Magnetic co-energy is:

Wm′ = A vo · ∇ × dMdv l

Next, note the vector identity ∇ · C × D = D · ∇ × C − C · ∇ × D Now,

Wm′ = −∇ · A × dM dv + ∇ × A

vol vol · dMdv Then, noting that B = ∇ × A:

Wm′ = − A × dMd s + B vol · dMdv

The first of these integrals (closed surface) vanishes if it is taken over a surface just outside the magnet, where M is zero. Thus the magnetic co-energy in a system with only a permanent magnet source is

W m′ = B ol · dMdv

v Adding current carrying coils to such a system is done in the obvious way.

MIT OpenCourseWare http://ocw.mit.edu

- 6.685 Electric Machines Fall 2013


For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

