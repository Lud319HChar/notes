# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines

Class Notes 4: Elementary Synchronous Machine Models c 2005 James L. Kirtley Jr.

# 1 Introduction

The objective here is to develop a simple but physically meaningful model of the synchronous machine, one of the major classes of electric machine. We can look at this model from several different directions. This will help develop an understanding of analysis of machines, particularly in cases where one or another analytical picture is more appropriate than others. Both operation and sizing will be of interest here.

Along the way we will approach machine windings from two points of view. On the one hand, we will approximate windings as sinusoidal distributions of current and flux linkage. Then we will take a concentrated coil point of view and generalize that into a more realistic and useful winding model.

# 2 Physical Picture: Current Sheet Description

Consider this simple picture. The ‘machine’ consists of a cylindrical rotor and a cylindrical stator which are coaxial and which have sinusoidal current distributions on their surfaces: the outer surface of the rotor and the inner surface of the stator.

Stator

µ → ∞

θ

R

Kzs

µ → ∞

r

Kzr z

g

Rotor

Figure 1: Elementary Machine Model: Axial View

The ‘rotor’ and ‘stator’ bodies are made of highly permeable material (we approximate this as being infinite for the time being, but this is something that needs to be looked at carefully later).

We also assume that the rotor and stator have current distributions that are axially (z) directed and sinusoidal:

KzS = KS cos pθ KzR = KR cos p(θ − φ)

Here, the angle φ is the physical angle of the rotor. The current distribution on the rotor is fixed with respect to the rotor. Now: assume that the air-gap dimension g is much less than the radius: g << R. It is not difficult to show that with this assumption the radial flux density Br is nearly uniform across the gap (i.e. not a function of radius) and obeys:

∂Br KS

+ KzR 0 g

= ∂Rθ −µ z

![image 1](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile1.png>)

![image 2](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile2.png>)

Then the radial magnetic flux density for this case is simply: µ Br = − 0

R

(KS sinpθ + KR sinp(θ pg − φ))

![image 3](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile3.png>)

Now it is possible to compute the traction on rotor and stator surfaces by recognizing that the surface current distributions are the azimuthal magnetic fields: at the surface of the stator, Hθ = −KzS, and at the surface of the rotor, Hθ = KzR. So at the surface of the rotor, traction is:

µ0R τθ = Trθ = − (KS sin pθ + KR sinp(θ φ

pg − ))KR cos p(θ − φ) The average of that is simply:

![image 4](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile4.png>)

µ0R < τθ >= − KSKR sin pφ 2pg

![image 5](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile5.png>)

The same exercise done at the surface of the stator yields the same results (with opposite sign). To find torque, use:

µ0πR3ℓ ℓ < τθ >= KSKR sin pφ

T = 2πR2

![image 6](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile6.png>)

pg We pause here to make a few observations:

- 1. For a given value of surface currents Ks and Kr, torque goes as the third power of linear dimension. That implies that the the achieved shear stres is constant with machine size. And the ratio of machine torque density to machine volume is constant.
- 2. If, on the other hand, gap is held constant, torque goes as the fourth power of machine volume. Since the volume of the machine goes as the third power, this implies that torque capability goes as the 4/3 power of machine volume.
- 3. Actually, this understates the situation since the assumed surface current densities are the products of volume current densities and winding depth, which one would expect to increase with machine size. As machine radius grows one would expect both stator and rotor surface current densities to grow. Thus machine torque (and power) densities tend to increase somewhat faster than linearly with machine volume.


- 4. The current distributions want to align with each other. In actual practice what is done is to generate a stator current distribution which is not static as implied here but which rotates in space:

KzS = KS cos (pθ − ωt) and this pulls the rotor along.

- 5. For a given pair of current distributions there is a maximum torque that can be sustained, but as long as the torque that is applied to the rotor is less than that value the rotor will adjust to the correct angle.


# 3 Continuous Approximation to Winding Patterns:

Now let’s try to produce those surface current distributions with physical windings. In fact we can’t do exactly that yet, but we can approximate a physical winding with a turns distribution that would look like:

NS nS = cos pθ

![image 7](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile7.png>)

2R NR

nR = cos p(θ ) R − φ

![image 8](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile8.png>)

2

Note that this implies that NS and NR are the total number of turns on the rotor and stator. i.e.: π

![image 9](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile9.png>)

p 2 nSRdθ = NS

−π2

![image 10](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile10.png>)

Then the surface current densities are as we assumed above, with:

NSIS NRIR KS = KR =

![image 11](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile11.png>)

![image 12](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile12.png>)

2R 2R

So far nothing is different, but with an assumed number of turns we can proceed to computing inductances. It is important to remember what these assumed winding distributions mean: they are the density of wires along the surface of the rotor and stator. A positive value implies a wire with sense in the +z direction, a negative value implies a wire with sense in the -z direction. That is, if terminal current for a winding is positive, current is in the +z direction if n is positive, in the -z direction if n is negative. In fact, such a winding would be made of elementary coils with one half (the negatively going half) separated from the other half (the positively going half) by a physical angle of π/p. So the flux linked by that elemental coil would be:

θ

Φi(θ) = µ0Hr(θ′)ℓRdθ′

θ−π/p

So, if only the stator winding is excited, radial magnetic field is: N Hr = − S

IS

sinpθ 2gp

![image 13](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile13.png>)

and thus the elementary coil flux is:

µ0NSISℓR Φi(θ) =

cos pθ g

![image 14](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile14.png>)

p2

Now, this is flux linked by an elementary coil. To get flux linked by a whole winding we must ‘add up’ the flux linkages of all of the elementary coils. In our continuous approximation to the real coil this is the same as integrating over the coil distribution:

λS = p

π

![image 15](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile15.png>)

2p Φi(θ)nS(θ)Rdθ −2πp

![image 16](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile16.png>)

This evaluates fairly easily to:

π ℓRN2 λS = µ0 S

Is which implies a self-inductance for the stator winding of:

![image 17](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile17.png>)

![image 18](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile18.png>)

4 gp2

π ℓRN2 LS = µ0 S

![image 19](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile19.png>)

![image 20](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile20.png>)

4 gp2

The same process can be used to find self-inductance of the rotor winding (with appropriate changes of spatial variables), and the answer is:

π ℓRN2 LR = µ0 R

![image 21](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile21.png>)

![image 22](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile22.png>)

4 gp2

To find the mutual inductance between the two windings, excite one and compute flux linked by the other. All of the expressions here can be used, and the answer is:

π ℓRNSNR M(φ) = µ0

cos pφ

![image 23](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile23.png>)

![image 24](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile24.png>)

4 gp2

Now it is fairly easy to compute torque using conventional methods. Assuming both windings are excited, magnetic coenergy is:

- 1

m = LSI2

1

+ LRI2 + M(φ)ISIR

- 2 S 2 R


W′ and then torque is:

![image 25](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile25.png>)

![image 26](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile26.png>)

∂Wm′ π ℓRNSN T = = µ0 I ∂ − R SIR sin pφ

![image 27](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile27.png>)

![image 28](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile28.png>)

![image 29](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile29.png>)

φ 4 gp and then substituting for NSIS and NRIR:

NSIS = 2RKS NRIR = 2RKR

we get the same answer for torque as with the field approach: 2 µ0πR3ℓ T = 2πR ℓ < τθ >= − KSKR sinpφ pg

![image 30](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile30.png>)

# 4 Classical, Lumped-Parameter Synchronous Machine:

Now we are in a position to examine the simplest model of a polyphase synchronous machine. Suppose we have a machine in which the rotor is the same as the one we were considering, but the stator has three separate windings, identical but with spatial orientation separated by an electrical angle of 120◦ = 2π/3. The three stator windings will have the same self- inductance (La).

With a little bit of examination it can be seen that the three stator windings will have mutual inductance, and that inductance will be characterized by the cosine of 120◦. Since the physical angle between any pair of stator windings is the same,

- 1

Lab = Lac = Lbc = − La

- 2


![image 31](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile31.png>)

There will also be a mutual inductance between the rotor and each phase of the stator. Using M to denote the magnitude of that inductance:

π ℓRNaNf M = µ0

![image 32](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile32.png>)

![image 33](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile33.png>)

4 gp2 Maf = M cos (pφ)

2π Mbf = M cos pφ − 3

![image 34](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile34.png>)

- 2π

Mcf = M cos pφ +

- 3


![image 35](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile35.png>)

We show in Chapter 1 of these notes that torque for this system is:

- 2π 2π

T = −pMiaif sin (pφ) − pMibif sin pφ − pMicif sin pφ +

- 3 − 3


![image 36](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile36.png>)

![image 37](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile37.png>)

# 5 Balanced Operation:

Now, suppose the machine is operated in this fashion: the rotor turns at a constant velocity, the field current is held constant, and the three stator currents are sinusoids in time, with the same amplitude and with phases that differ by 120 degrees.

pφ = ωt + δi if = If ia = I cos (ωt)

2π ωt − 3

ib = I cos

![image 38](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile38.png>)

- 2π

ic = I cos ωt +

- 3


![image 39](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile39.png>)

Straightforward (but tedious) manipulation yields an expression for torque: 3 T = − pMIIf sinδi 2

![image 40](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile40.png>)

Operated in this way, with balanced currents and with the mechanical speed consistent with the electrical frequency (pΩ = ω), the machine exhibits a constant torque. The phase angle δi is called the torque angle, but it is important to use some caution, as there is more than one torque angle.

Now, look at the machine from the electrical terminals. Flux linked by Phase A will be: λa = Laia + Labib + Lacic + MIf cos pφ

Noting that the sum of phase currents is, under balanced conditions, zero and that the mutual phase-phase inductances are equal, this simplifies to:

λa = (La − Lab) ia + MIf cos pφ = Ldia + MIf cos pφ where we use the notation Ld to denote synchronous inductance.

Now, if the machine is turning at a speed consistent with the electrical frequency we say it is operating synchronously, and it is possible to employ complex notation in the sinusoidal steady state. Then, note:

ia = I cos (ωt + θi) = Re Iejωt+θi If , we can write an expression for the complex ampl itude of fl ux as:

λa = Re Λaejωt where we have used this complex notation:

![image 41](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile41.png>)

I = Iejθi If = Ifejθm

![image 42](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile42.png>)

![image 43](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile43.png>)

Now, if we look for terminal voltage of this system, it is:

dλa va = = Re dt

jωΛaejωt This system is described by the equivalent circuit shown in Figure 2.

![image 44](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile44.png>)

![image 45](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile45.png>)

jXd I

+ +

### Eaf V

-

-

Figure 2: Round Rotor Synchronous Machine Equivalent Circuit where the internal voltage is:

Eaf = jωMIfejθm

![image 46](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile46.png>)

Now, if that is connected to a voltage source (i.e. if V is fixed), terminal current is: V I = − Eafejδ

![image 47](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile47.png>)

![image 48](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile48.png>)

jXd where Xd = ωLd is the synchronous reactance.

![image 49](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile49.png>)

Then real and reactive power (in phase A) are:

This makes real and reactive power:

- 1

P + jQ = V I∗

- 2 V − Eafejδ


![image 50](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile50.png>)

![image 51](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile51.png>)

![image 52](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile52.png>)

∗

- 1

= V

- 2


![image 53](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile53.png>)

![image 54](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile54.png>)

![image 55](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile55.png>)

jXd

![image 56](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile56.png>)

- 1 |V |2 1 V Eafejδ

=

- 2 −jXd − 2 −jXd


![image 57](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile57.png>)

![image 58](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile58.png>)

![image 59](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile59.png>)

![image 60](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile60.png>)

![image 61](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile61.png>)

1 V E Pa = − af sin δ 2 Xd

![image 62](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile62.png>)

![image 63](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile63.png>)

- 1 V 2 1 V Eaf

Qa = cos δ

- 2 Xd − 2 Xd


![image 64](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile64.png>)

![image 65](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile65.png>)

![image 66](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile66.png>)

![image 67](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile67.png>)

If we consider all three phases, real power is

3 V E P = − af sinδ 2 Xd

![image 68](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile68.png>)

![image 69](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile69.png>)

Now, at last we need to look at actual operation of these machines, which can serve either as motors or as generators.

Vector diagrams that describe operation as a motor and as a generator are shown in Figures 3 and 4, respectively.

Ia

V V

δ δ

Ia

jXdIa jXdIa

Eaf Eaf

Figure 3: Motor Operation, Over- and Under- Excited

Operation as a generator is not much different from operation as a motor, but it is common to make notations with the terminal current given the opposite (“generator”) sign.

Eaf Eaf

jXdIg jXdIg

Ig

V V

Ig

Figure 4: Generator Operation, Over- and Under- Excited

# 6 Reconciliation of Models

We have determined that we can predict its power and/or torque characteristics from two points of view : first, by knowing currents in the rotor and stator we could derive an expression for torque vs. a power angle:

3 T = − pMIIf sinδi

![image 70](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile70.png>)

- 2

From a circuit point of view, it is possible to derive an expression for power:

- 3 V E


P = − af sinδ 2 Xd

![image 71](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile71.png>)

![image 72](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile72.png>)

and of course since power is torque times speed, this implies that:

3 V E − af

3 pV Eaf

T = sin δ = sin δ 2 ΩXd −2 ωXd

![image 73](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile73.png>)

![image 74](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile74.png>)

![image 75](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile75.png>)

![image 76](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile76.png>)

In this section of the notes we will, first of all, reconcile these notions, look a bit more at what they mean, and then generalize our simple theory to salient pole machines as an introduction to two-axis theory of electric machines.

#### 6.1 Torque Angles:

Figure 5 shows a vector diagram that shows operation of a synchronous motor. It represents the MMF’s and fluxes from the rotor and stator in their respective positions in space during normal operation. Terminal flux is chosen to be ‘real’, or occupy the horizontal position. In motor operation the rotor lags by angle δ, so the rotor flux MIf is shown in that position. Stator current is also shown, and the torque angle between it and the rotor, δi is also shown. Now, note that the dotted line OA, drawn perpendicular to a line drawn between the stator flux LdI and terminal flux Λt, has length:

|OA| = LdI sinδi = Λt sin δ

Then, noting that terminal voltage V = ωΛt, Ea = ωMIf and Xd = ωLd , straightforward substitution yields:

3 pV Eaf 3

sinδ = pMIIf sin δi 2 ωXd 2

![image 77](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile77.png>)

![image 78](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile78.png>)

![image 79](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile79.png>)

LdI

A

i

t

O

M I f

Figure 5: Synchronous Machine Phasor Addition

So the current- and voltage- based pictures do give the same result for torque.

# 7 Per-Unit Systems:

Before going on, we should take a short detour to look into per-unit systems, a notational devic that, in addition to being convenient, will sometimes be conceptually helpful. The basic notion i quite simple: for most variables we will note a base quantity and then, by dividing the variable b the base we have a per-unit version of that variable. Generally we will want to tie the base quantit to some aspect of normal operation. So, for example, we might make the base voltage and curren correspond with machine rating. If that is the case, then power base becomes:

- e

- s y y
- t


![image 80](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile80.png>)

t l

d

![image 81](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile81.png>)

![image 82](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile82.png>)

![image 83](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile83.png>)

- f


PB = 3VBIB and we can define, in similar fashion, an impedance base:

VB ZB =

IB

Now, a little caution is required here. We have defined voltage base as line-neutral and curren base as line current (both RMS). That is not necessary. In a three phase system we could very wel have defined base voltage to have been line-line and base current to be current in a delta connecte element:

√ IB

3VB IB∆ = √3 In that case the base power would be unchanged but base impedance would differ by a factor o three:

VB∆ =

PB = VB∆IB∆ ZB∆ = 3ZB

However, if we were consistent with actual impedances (note that a delta connection of elements o impedance 3Z is equivalent to a wye connection of Z), the per-unit impedances of a given syste are not dependent on the particular connection. In fact one of the major advantages of using

f m

a

per-unit system is that per-unit values are uniquely determined, while ordinary variables can be line-line, line-neutral, RMS, peak, etc., for a large number of variations.

Perhaps unfortunate is the fact that base quantities are usually given as line-line voltage and base power. So that:

PB VB 1 V 2 IB = √ B∆

V

ZB = = = B∆ 3VB∆ IB 3 IB∆ PB

![image 84](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile84.png>)

![image 85](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile85.png>)

![image 86](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile86.png>)

![image 87](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile87.png>)

![image 88](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile88.png>)

![image 89](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile89.png>)

Now, we will usually write per-unit variables as lower-case versions of the ordinary variables: V P v = p = etc. VB PB

![image 90](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile90.png>)

![image 91](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile91.png>)

Thus, written in per-unit notation, real and reactive power for a synchronous machine operating in steady state are:

ve 2 − af

v ve f p = sin δ q

xd = xd − a cosδ

![image 92](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile92.png>)

![image 93](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile93.png>)

![image 94](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile94.png>)

xd

These are, of course, in motor reference coordinates, and represent real and reactive power into the terminals of the machine.

# 8 Normal Operation:

The synchronous machine is used, essentially interchangeably, as a motor and as a generator. Note that, as a motor, this type of machine produces torque only when it is running at synchronous speed. This is not, of course, a problem for a turbogenerator which is started by its prime mover (e.g. a steam turbine). Many synchronous motors are started as induction machines on their damper cages (sometimes called starting cages). And of course with power electronic drives the machine can often be considered to be “in synchronism” even down to zero speed.

As either a motor or as a generator, the synchronous machine can either produce or consume reactive power. In normal operation real power is dictated by the load (if a motor) or the prime mover (if a generator), and reactive power is determined by the real power and by field current.

Figure 6 shows one way of representing the capability of a synchronous machine. This picture represents operation as a generator, so the signs of p and q are reversed, but all of the other elements of operation are as we ordinarily would expect. If we plot p and q (calculated in the normal way) against each other, we see the construction at the right. If we start at a location q = −v2/xd, (and remember that normally v = 1 per-unit) , then the locus of p and q is what would be obtained by swinging a vector of length veaf/xd over an angle δ. This is called a capability chart because it is an easy way of visualizing what the synchronous machine (in this case generator) can do. There are three easily noted limits to capability. The upper limit is a circle (the one traced out by that vector) which is referred to as field capability. The second limit is a circle that describes constant |p + jq|. This is, of course, related to the magnitude of armature current and so this limit is called armature capability. The final limit is related to machine stability, since the torque angle cannot go beyond 90 degrees. In actuality there are often other limits that can be represented on this type of a chart. For example, large synchronous generators typically have a problem with heating of the stator iron when they attempt to operate in highly underexcited conditions (q strongly negative), so that one will often see another limit that prevents the operation of the machine near its stability

Q

Field Limit

Stator Limit

1

X

Stability Limit

d

P

Figure 6: Synchronous Generator Capability Diagram

limit. In very large machines with more than one cooling state (e.g. different values of cooling hydrogen pressure) there may be multiple curves for some or all of the limits.

Another way of describing the limitations of a synchronous machine is embodied in the Vee Curve. An example is shown in Figure 7 . This is a cross-plot of magnitude of armature current with field current. Note that the field and armature current limits are straightforward (and are the right-hand and upper boundaries, respectively, of the chart). The machine stability limit is what terminates each of the curves at the upper left-hand edge. Note that each curve has a minimum at unity power factor. In fact, there is yet another cross-plot possible, called a compounding curve, in which field current is plotted against real power for fixed power factor.

# 9 Salient Pole Machines: Two-Reaction Theory

So far, we have been describing what are referred to as “round rotor” machines, in which stator reactance is not dependent on rotor position. This is a pretty good approximation for large turbine generators and many smaller two-pole machines, but it is not a good approximation for many synchronous motors nor for slower speed generators. For many such applications it is more cost effective to wind the field conductors around steel bodies (called poles) which are then fastened onto the rotor body, with bolts or dovetail joints. These produce magnetic anisotropies into the machine which affect its operation. The theory which follows is an introduction to two-reaction theory and consequently for the rotating field transformations that form the basis for most modern dynamic analyses.

Figure 8 shows a very schematic picture of the salient pole machine, intended primarily to show how to frame this analysis. As with the round rotor machine the stator winding is located in slots in the surface of a highly permeable stator core annulus. The field winding is wound around steel pole pieces. We separate the stator current sheet into two components: one aligned with and one in quadrature to the field. Remember that these two current components are themselves (linear) combinations of the stator phase currents. The transformation between phase currents and the d-

## Vee Curves

Per-UnitIa

1.2

- 0.8
- 1


0.6

0.4

0.2

0

0 0.5 1 1.5 2 2.5 3 Per-Unit Field Current

Per-Unit Real Power:

|0.00 0.32 0.64 0.96<br><br>|
|---|


Figure 7: Synchronous Machine Vee Curve

and q- axis components is straightforward and will appear in Chapter 8 of these notes.

The key here is to separate MMF and flux into two orthogonal components and to pretend that each can be treated as sinusoidal. The two components are aligned with the direct axis and with the quadrature axis of the machine. The direct axis is aligned with the field winding, while the quadrature axis leads the direct by 90 degrees. Then, if φ is the angle between the direct axis and the axis of phase a, we can write for flux linking phase a:

λs = λd cos φ − λq sinφ Then, in steady state operation, if Va = dλdta and φ = ωt + δ ,

![image 95](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile95.png>)

Va = −ωλs sin φ − ωλq cos φ which allows us to define:

Vd = −ωλq Vq = ωλd

one might think of the ‘voltage’ vector as leading the ‘flux’ vector by 90 degrees. Now, if the machine is linear, those fluxes are given by:

λd = LdId + MIf λq = LqIq

Note that, in general, Ld = Lq. In wound-field synchronous machines, usually Ld > Lq. The reverse is true for most salient (buried magnet) permanent magnet machines.

q axis

d axis

Iq

I

Id

f

Figure 8: Cartoon of a Salient Pole Synchronous Machine

V

Vq

V d

Figure 9: Resolution of Terminal Voltage

Referring to Figure 9, one can resolve terminal voltage into these components:

or:

Vd = V sinδ Vq = V cos δ

Vd = −ωλq = −ωLqIq = V sin δ Vq = ωλd = ωLdId + ωMIf = V cos δ

which is easily inverted to produce:

V cos δ Id = − Eaf Xd

![image 96](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile96.png>)

V sinδ Iq = − Xq

![image 97](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile97.png>)

where

Xd = ωLd Xq = ωLq Eaf = ωMIf

Now, we are working in ordinary variables (this discussion should help motivate the use of perunit!), and each of these variables is peak amplitude. Then, if we take up a complex frame of reference:

V = Vd + jVq I = Id + jIq complex power is:

![image 98](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile98.png>)

![image 99](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile99.png>)

3 P + jQ = V I∗

3

2 2 − VdIq)} or:

= {(VdId + VqIq) + j (VqId

![image 100](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile100.png>)

![image 101](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile101.png>)

![image 102](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile102.png>)

![image 103](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile103.png>)

3 E V

- P =

V 2 − af

1 1 sin δ +

- 2 Xd 2 Xq − Xd

sin 2δ

- 3


- Q = 2


![image 104](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile104.png>)

![image 105](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile105.png>)

![image 106](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile106.png>)

![image 107](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile107.png>)

![image 108](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile108.png>)

V 2 2

1 1 V 2 1 1 V Eaf

+ cos 2δ cos δ Xd Xq − 2 Xq − Xd − Xd

![image 109](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile109.png>)

![image 110](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile110.png>)

![image 111](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile111.png>)

![image 112](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile112.png>)

![image 113](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile113.png>)

![image 114](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile114.png>)

![image 115](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile115.png>)

![image 116](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile116.png>)

I

d

ψ

I

V

δ

I

q d axix

j X I

d d

j X I

q

q axis

E

1

j X I q q

E

af

Figure 10: Phasor Diagram: Salient Pole Machine

A phasor diagram for a salient pole machine is shown in Figure 10. This is a little different from the equivalent picture for a round-rotor machine, in that stator current has been separated into its d- and q- axis components, and the voltage drops associated with those components have been drawn separately. It is interesting and helpful to recognize that the internal voltage Eaf can be expressed as:

Eaf = E1 + (Xd − Xq)Id

where the voltage E1 is on the quadrature axis. In fact, E1 would be the internal voltage of a round rotor machine with reactance Xq and the same stator current and terminal voltage. Then the operating point is found fairly easily:

δ = −tan−1

XqI cos ψ V + XqI sinψ

![image 117](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile117.png>)

![image 118](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile118.png>)

E1 = (V + XqI sinψ)2 + (XqI cos ψ)2

Power-Angle Curves

Per-Unit

- 0

- 0.5

- 1


- 1.5


-4 -3 -2 -1 0 1 2 3 4

- -1.5

- -1

- -0.5


Torque Angle

xd=2.2

xq = 1.6

|Round Rotor Salient Rotor<br><br>|
|---|


Figure 11: Torque-Angle Curves: Round Rotor and Salient Pole Machines

A comparison of torque-angle curves for a pair of machines, one with a round, one with a salient rotor is shown in Figure 11 . It is not too difficult to see why power systems analysts often neglect saliency in doing things like transient stability calculations.

# 10 Relating Rating to Size

It is possible, even with the simple model we have developed so far, to establish a quantitative relationship between machine size and rating, depending (of course) on elements such as useful flux and surface current density. To start, note that the rating of a machine (motor or generator) is:

|P + jQ| = qV I

where q is the number of phases, V is the RMS voltage in each phase and I is the RMS current. To establish machine rating we must establish voltage and current, and we do these separately.

- 10.1 Voltage Assume that our sinusoidal approximation for turns density is valid:

Na na(θ) = cos pθ

2R And suppose that working flux density is:

Br(θ) = B0 sinp(θ − φ)

Now, to compute flux linked by the winding (and consequently to compute voltage), we first compute flux linked by an incremental coil:

+ i(θ) =

θ πp

λ ℓBr(θ′)Rdθ′

θ

Then flux linked by the whole coil is:

λa = p

π

2p π 2ℓRNa

λi(θ)na(θ)Rdθ = B0 cos pφ −2π 4 p

p

This is instantaneous flux linked when the rotor is at angle φ. If the machine is operating at some electrical frequency ω with a phase angle so that pφ = ωt + δ, the RMS magnitude of terminal voltage is:

ω π B0 Va = 2ℓRNa

p 4 √2

Finally, note that the useful peak current density that can be used is limited by the fraction of machine periphery used for slots:

B0 = Bs (1 − λs) where Bs is the flux density in the teeth, limited by saturation of the magnetic material.

- 10.2 Current The (RMS) magnitude of the current sheet produced by a current of (RMS) magnitude I is:


![image 119](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile119.png>)

![image 120](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile120.png>)

![image 121](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile121.png>)

![image 122](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile122.png>)

![image 123](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile123.png>)

![image 124](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile124.png>)

![image 125](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile125.png>)

![image 126](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile126.png>)

![image 127](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile127.png>)

![image 128](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile128.png>)

q NaI Kz =

![image 129](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile129.png>)

![image 130](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile130.png>)

2 2R And then the current is, in terms of the current sheet magnitude:

2 I = 2RKz

![image 131](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile131.png>)

qNa

Note that the surface current density is, in terms of area current density Js, slot space factor λs and slot depth hs:

Kz = λsJshs This gives terminal current in terms of dimensions and useful current density: 4R I = λshsJs qNa

![image 132](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile132.png>)

- 10.3 Rating Assembling these expressions, machine rating becomes:

ω B |P + jQ| = qV I = 2πR2ℓ√s λs (1 s) p 2 − λ hsJs

This expression is actually fairly easily interpreted. The product of slot factor times one minus slot factor optimizes rather quickly to 1/4 (when λs = 1). We could interpret this as:

|P = jQ| = Asusτ∗ where the interaction area is:

As = 2πRℓ The surface velocity of interaction is:

ω us = R = ΩR p

and the fragment of expression which “looks like” traction is: B τ∗ = hsJs√s λs (1 λs) 2 −

Note that this is not quite traction since the current and magnetic flux may not be ideally aligned, and this is why the expression incorporates reactive as well as real power.

This is not quite yet the whole story. The limit on Bs is easily understood to be caused by saturation of magnetic material. The other important element on shear stress density, hsJs is a little more involved.

- 10.4 Role of Reactance The per-unit, or normalized synchronous reactance is:


![image 133](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile133.png>)

![image 134](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile134.png>)

![image 135](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile135.png>)

![image 136](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile136.png>)

![image 137](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile137.png>)

![image 138](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile138.png>)

√

I µ0R λs hsJs xd = Xd =

![image 139](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile139.png>)

2 V pg 1 − λs Bs

![image 140](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile140.png>)

![image 141](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile141.png>)

![image 142](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile142.png>)

![image 143](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile143.png>)

While this may be somewhat interesting by itself, it becomes useful if we solve it for hsJa:

p(1 − λs)Bs hsJa = xdg

µ0Rλs√2

![image 144](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile144.png>)

![image 145](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile145.png>)

That is, if xd is fixed, hsJa (and so power) are directly related to air-gap g. Now, to get a limit on g, we must answer the question of how far the field winding can “throw” effective air-gap flux? To understand this question, we must calculate the field current to produce rated voltage, no-load, and then the excess of field current required to accommodate load current.

Under rated operation, per- unit field voltage is: e2af = v2 + (xdi)2 + 2xdisin ψ Or, if at rated conditions v and i are both unity (one per- unit), then eaf = 1 + x2 d + 2xd sinψ

![image 146](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile146.png>)

#### 10.5 Field Winding

Thus, given a value for xd and ψ, per- unit internal voltage eaf is also fixed. Then field current required can be calculated by first estimating field winding current for “no-load operation”.

µ0NfIfnl Br =

![image 147](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile147.png>)

2gp and rated field current is:

If = Ifnleaf or, required rated field current is:

2gp(1 NfIf = − λs)Bs

eaf µ0

![image 148](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile148.png>)

Next, If can be related to a field current density: NRS NfIf = ARSJf 2 where NRS is the number of rotor slots and the rotor slot area ARS is ARS = wRhR where hR is rotor slot height and wR is rotor slot width: 2πR wR = λR

![image 149](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile149.png>)

![image 150](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile150.png>)

NRS Then:

NfIf = πRλRhRJf Now we have a value for air- gap g:

π µ0RλRhRJf g =

![image 151](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile151.png>)

![image 152](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile152.png>)

2 p(1 − λs)Bseaf This then gives us useful armature surface current density:

π x λ hsJs =

2√ d RhRJf

![image 153](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile153.png>)

![image 154](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile154.png>)

![image 155](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile155.png>)

![image 156](<a10eb941769a0f5fa6a7460a8a7bb201_MIT6_685F13_chapter4_images/imageFile156.png>)

2 eaf λs

We will not have a lot more to say about this. Note that the ratio of xd/eaf can be quite small (if the per-unit reactance is small), will never be a very large number for any practical machine, and is generally less than one. As a practical matter it is unusual for the per-unit synchronous reatance of a machine to be larger than about 2 or 2.25 per-unit. What this tells us should be obvious: either the rotor or the stator of a machine can produce the dominant limitation on shear stress density (and so on rating). The best designs are “balanced”, with both limits being reached at the same time.

MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

