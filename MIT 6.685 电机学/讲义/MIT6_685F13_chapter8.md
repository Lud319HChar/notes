# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machinery

Class Notes 8: Analytic Design Evaluation of Induction Machines c 2005 James L. Kirtley Jr.

# 1 Introduction

Induction machines are perhaps the most widely used of all electric motors. They are generally simple to build and rugged, offer reasonable asynchronous performance: a manageable torque-speed curve, stable operation under load, and generally satisfactory efficiency. Because they are so widely used, they are worth understanding.

In addition to their current economic importance, induction motors and generators may find application in some new applications with designs that are not similar to motors currently in commerce. An example is very high speed motors for gas compressors, perhaps with squirrel cage rotors, perhaps with solid iron (or perhaps with both).

Because it is possible that future, high performance induction machines will be required to have characteristics different from those of existing machines, it is necessary to understand them from first principles, and that is the objective of this document. It starts with a circuit theoretical view of the induction machine. This analysis is strictly appropriate only for wound-rotor machines, but leads to an understanding of more complex machines. This model will be used to explain the basic operation of induction machines. Then we will derive a model for squirrel-cage machines. Finally, we will show how models for solid rotor and mixed solid rotor/squirrel cage machines can be constructed.

The view that we will take in this document is relentlessly classical. All of the elements that we will use are calculated from first principles, and we do not resort to numerical analysis or empirical methods unless we have no choice. While this may seem to be seriously limiting, it serves our basic objective here, which is to achieve an understanding of how these machines work. It is our feeling that once that understanding exists, it will be possible to employ more sophisticated methods of analysis to get more accurate results for those elements of the machines which do not lend themselves to simple analysis.

An elementary picture of the induction machine is shown in Figure 1. The rotor and stator are coaxial. The stator has a polyphase winding in slots. The rotor has either a winding or a cage, also in slots. This picture will be modified slightly when we get to talking of “solid rotor” machines, anon. Generally, this analysis is carried out assuming three phases. As with many systems, this generalizes to different numbers of phases with little difficulty.

# 2 Induction Motor Transformer Model

The induction machine has two electrically active elements: a rotor and a stator. In normal operation, the stator is excited by alternating voltage. (We consider here only polyphase machines). The stator excitation creates a magnetic field in the form of a rotating, or traveling wave, which induces currents in the circuits of the rotor. Those currents, in turn, interact with the traveling

Stator Core Stator Winding in Slots

Rotor Winding or Cage in Slots

Rotor

Air−Gap

Figure 1: Axial View of an Induction Machine

wave to produce torque. To start the analysis of this machine, assume that both the rotor and the stator can be described by balanced, three – phase windings. The two sets are, of course, coupled by mutual inductances which are dependent on rotor position. Stator fluxes are (λa,λb,λc) and rotor fluxes are (λA,λB,λC). The flux vs. current relationship is given by:

ia ⎢ ib ⎤ ⎢

- λa
- λb ⎤ ⎡ LS ⎤


⎡

⎡

⎥ ⎢

⎢

M λ ⎥ R

⎥ ⎥ ⎢ i

⎢ S

![image 1](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile1.png>)

![image 2](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile2.png>)

- λA
- λB ⎥ ⎢ MTSR LR ⎥⎢ c (1)

⎢ ⎥ ⎣ ⎢ ⎣

⎢

⎦

⎥ ⎢ iA ⎦

⎥ ⎢

⎣ iB

- λC iC ⎥


c

=

![image 3](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile3.png>)

![image 4](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile4.png>)

⎦

where the component matrices are:

⎡

⎤

a Lab Lab

L L =

S ⎣ Lab La Lab

⎦ (2)

⎢

Lab Lab La ⎥

![image 5](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile5.png>)

![image 6](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile6.png>)

⎡

⎤

LA LAB LAB LR = LAB LA LAB

(3)

⎢ LAB LAB LA ⎥

⎣

⎦

![image 7](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile7.png>)

![image 8](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile8.png>)

The mutual inductance part of (1) is

a circulant matrix:

M cos(pθ) M cos(pθ + 23π) M cos(pθ − 23π) M =

⎡ ⎢

⎤

![image 9](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile9.png>)

![image 10](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile10.png>)

SR ⎣ M cos(pθ − 23π) M cos(pθ) M cos(pθ + 23π)

(4) M cos(pθ + 23π) M cos(pθ − 23π) M cos(pθ) ⎦

⎥

![image 11](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile11.png>)

![image 12](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile12.png>)

![image 13](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile13.png>)

![image 14](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile14.png>)

![image 15](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile15.png>)

![image 16](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile16.png>)

To carry the analysis further, it is necessary to make some assumptions regarding operation. To start, assume balanced currents in both the stator and rotor:

ia = IS cos(ωt) ib = IS cos(ωt − 23π) (5) ic = IS cos(ωt + 23π)

![image 17](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile17.png>)

![image 18](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile18.png>)

iA = IR cos(ωRt + ξR) iB = IR cos(ωRt + ξR − 23π) (6) iC = IR cos(ωRt + ξR + 23π)

![image 19](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile19.png>)

![image 20](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile20.png>)

The rotor position θ can be described by θ = ωmt + θ0 (7)

Under these assumptions, we may calculate the form of stator fluxes. As it turns out, we need only write out the expressions for λa and λA to see what is going on:

λa = (La − Lab)Is cos(ωt) + MIR(cos(ωRt + ξR)cos p(ωm + θ0) (8)

- 2π 2π 2π 2π

+cos(ωRt + ξR + )cos(p(ωmt + θ0) − ) + cos(ωRt + ξR − )cos(p(ωmt + θ0) + )

- 3 3 3 3


![image 21](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile21.png>)

![image 22](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile22.png>)

![image 23](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile23.png>)

![image 24](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile24.png>)

which, after reducing some of the trig expressions, becomes: 3 λa = (La − Lab)Is cos(ωt) + MIR cos((pωm + ωR)t + ξR + pθ0) (9) 2 Doing the same thing for the rotor phase A yields:

![image 25](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile25.png>)

- 2π 2π

+cos(p(ωmt + θ0) + )cos(ωt + ) + (LA − LAB)IR cos(ωRt + ξR)

- 3 3


![image 26](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile26.png>)

![image 27](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile27.png>)

- 2π 2π

λA = MIs(cos p(ωmt + θ0)cos(ωt)) + cos(p(ωmt + θ0) − )cos(ωt

- 3 − ) (10)


![image 28](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile28.png>)

![image 29](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile29.png>)

3

This last expression is, after manipulating: 3 λA = MIs cos((ω ) 2 − pωm)t − pθ0 + (LA − LAB)IR cos(ωRt + ξR) (11)

![image 30](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile30.png>)

These two expressions, 9 and 11 give expressions for fluxes in the armature and rotor windings in terms of currents in the same two windings, assuming that both current distributions are sinusoidal in time and space and represent balanced distributions. The next step is to make another assumption, that the stator and rotor frequencies match through rotor rotation. That is:

ω − pωm = ωR (12) It is important to keep straight the different frequencies here:

ω is stator electrical frequency ωR is rotor electrical frequency ωm is mechanical rotation speed

so that pωm is electrical rotation speed.

To refer rotor quantities to the stator frame (i.e. non- rotating), and to work in complex amplitudes, the following definitions are made:

λa = Re(Λaejωt) (13) λA = Re(ΛAejωRt) (14) ia = Re(Iaejωt) (15)

![image 31](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile31.png>)

![image 32](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile32.png>)

![image 33](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile33.png>)

iA = Re(IAejωRt) (16) With these definitions, the complex amplitudes embodied in 56 and 64 become:

![image 34](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile34.png>)

3 Λa = LSIa + MI ej(ξR+pθ0)

(17) 3

2 A

![image 35](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile35.png>)

![image 36](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile36.png>)

![image 37](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile37.png>)

![image 38](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile38.png>)

ΛA = MI e−jpθ0 2 a

+ LRIAejξR (18)

![image 39](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile39.png>)

![image 40](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile40.png>)

![image 41](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile41.png>)

![image 42](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile42.png>)

There are two phase angles embedded in these expressions: θ0 which describes the rotor physical phase angle with respect to stator current and ξR which describes phase angle of rotor currents with respect to stator currents. We hereby invent two new rotor variables:

ΛAR = ΛAejpθ) (19) IAR = IAej(pθ0+ξR) (20)

![image 43](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile43.png>)

![image 44](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile44.png>)

![image 45](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile45.png>)

![image 46](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile46.png>)

These are rotor flux and current referred to armature phase angle. Note that ΛAR and IAR have the same phase relationship to each other as do ΛA and IA. Using 19 and 20 in 17 and 18, the basic flux/current relationship for the induction machine becomes:

![image 47](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile47.png>)

![image 48](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile48.png>)

![image 49](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile49.png>)

![image 50](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile50.png>)

Λa L 3

2M ΛAR 32M LR

= S

![image 51](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile51.png>)

![image 52](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile52.png>)

![image 53](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile53.png>)

![image 54](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile54.png>)

Ia

(21) IAR

![image 55](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile55.png>)

![image 56](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile56.png>)

This is an equivalent single- phase statement, describing the flux/current relationship in phase a, assuming balanced operation. The same expression will describe phases b and c.

Voltage at the terminals of the stator and rotor (possibly equivalent) windings is, then:

V a = jωΛa + RaIa (22) V AR = jωRΛAR + RAIAR (23)

![image 57](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile57.png>)

![image 58](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile58.png>)

![image 59](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile59.png>)

![image 60](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile60.png>)

![image 61](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile61.png>)

![image 62](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile62.png>)

or:

3 V a = jωLSIa + jω MIAR + RaIa (24)

![image 63](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile63.png>)

2 3

![image 64](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile64.png>)

![image 65](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile65.png>)

![image 66](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile66.png>)

![image 67](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile67.png>)

V AR = jωR MIa + jωRLRIAR + RAIAR (25) 2

![image 68](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile68.png>)

![image 69](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile69.png>)

![image 70](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile70.png>)

![image 71](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile71.png>)

![image 72](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile72.png>)

To carry this further, it is necessary to go a little deeper into the machine’s parameters. Note that LS and LR are synchronous inductances for the stator and rotor. These may be separated into space fundamental and “leakage” components as follows:

kS2

lN2 L Lab = S

3 4 µ R S = La − 0

+ LSl (26)

![image 73](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile73.png>)

![image 74](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile74.png>)

![image 75](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile75.png>)

- 2 π p2g
- 3 4 µ


kR2 AB = + LRl (27)

RlN2 L R

LR = LA − 0

![image 76](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile76.png>)

![image 77](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile77.png>)

![image 78](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile78.png>)

2 π p2g Where the normal set of machine parameters holds:

- R is rotor radius l is active length g is the effective air- gap p is the number of pole- pairs N represents number of turns k represents the winding factor
- S as a subscript refers to the stator R as a subscript refers to the rotor Ll is “leakage” inductance


The two leakage terms LSl and LRl contain higher order harmonic stator and rotor inductances, slot inducances, end- winding inductances and, if necessary, a provision for rotor skew. Essentially, they are used to represent all flux in the rotor and stator that is not mutually coupled.

In the same terms, the stator- to- rotor mutual inductance, which is taken to comprise only a space fundamental term, is:

4 µ0RlNSNRkSkR M = (28) π p2g

![image 79](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile79.png>)

![image 80](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile80.png>)

Note that there are, of course, space harmonic mutual flux linkages. If they were to be included, they would hair up the analysis substantially. We ignore them here and note that they do have an effect on machine behavior, but that effect is second- order.

Air- gap permeance is defined as:

4 µ0Rl ℘ag = (29)

![image 81](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile81.png>)

![image 82](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile82.png>)

π p2g so that the inductances are:

3 LS = ℘agk2

![image 83](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile83.png>)

- 2 S

NS2 + LSl (30)

- 3


LR = ℘agkR2 NR2 + LRl (31)

![image 84](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile84.png>)

2

M = ℘agNSNRkSkR (32) Here we define “slip” s by:

ωR = sω (33)

so that

pω s = 1 − m (34)

![image 85](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile85.png>)

ω Then the voltage balance equations become:

3 3 ℘agkS2NS2 + LSl Ia + jω ℘agNSNRkSkRI R 2 AR

V a = jω

+ aIa (35)

![image 86](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile86.png>)

![image 87](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile87.png>)

- 2
- 3 3


![image 88](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile88.png>)

![image 89](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile89.png>)

![image 90](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile90.png>)

![image 91](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile91.png>)

V AR = jsω ℘agNSNRkSkRI + jsω ℘agk2 2 2 a 2 R

NR + LRl IAR + RAIAR (36)

![image 92](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile92.png>)

![image 93](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile93.png>)

![image 94](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile94.png>)

![image 95](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile95.png>)

![image 96](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile96.png>)

![image 97](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile97.png>)

At this point, we are ready to define rotor current referred to the stator. This is done by assuming an effective turns ratio which, in turn, defines an equivalent stator current to produce the same fundamental MMF as a given rotor current:

NRkR I2 = I N k AR

![image 98](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile98.png>)

![image 99](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile99.png>)

![image 100](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile100.png>)

S S

(37)

Now, if we assume that the rotor of the machine is shorted so that V AR = 0 and do some manipulation we obtain:

![image 101](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile101.png>)

V a = j(XM + X1)Ia + jXMI2 + RaIa (38)

![image 102](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile102.png>)

![image 103](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile103.png>)

![image 104](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile104.png>)

![image 105](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile105.png>)

R2 0 = jXMIa + j(XM + X2)I2 + I2 (39)

![image 106](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile106.png>)

s where the following definitions have been made:

![image 107](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile107.png>)

![image 108](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile108.png>)

![image 109](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile109.png>)

3 XM = ω℘agN2 2 2 S

kS (40)

![image 110](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile110.png>)

X1 = ωLSl (41)

NSkS 2 X2 = ωLRl

![image 111](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile111.png>)

NRkR

(42)

NSkS 2 R2 = RA

![image 112](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile112.png>)

NRkR

(43)

These expressions describe a simple equivalent circuit for the induction motor shown in Figure 2. We will amplify on this equivalent circuit anon.

X1

X2

Ra

Ia I2

∩∩∩∩

∩∩∩∩

∧ ∧ ∧ ∨ ∨

![image 113](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile113.png>)

![image 114](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile114.png>)

![image 115](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile115.png>)

![image 116](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile116.png>)

![image 117](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile117.png>)

![image 118](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile118.png>)

![image 119](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile119.png>)

![image 120](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile120.png>)

![image 121](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile121.png>)

![image 122](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile122.png>)

⊃Xm

< < <

> >

R2 s

![image 123](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile123.png>)

![image 124](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile124.png>)

![image 125](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile125.png>)

![image 126](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile126.png>)

Figure 2: Equivalent Circuit

# 3 Operation: Energy Balance

Now we are ready to see how the induction machine actually works. Assume for the moment that Figure 2 represents one phase of a polyphase system and that the machine is operated under balanced conditions and that speed is constant or varying only slowly. “Balanced conditions” means that each phase has the same terminal voltage magnitude and that the phase difference between phases is a uniform. Under those conditions, we may analyze each phase separately (as if it were a single phase system). Assume an RMS voltage magnitude of Vt across each phase.

The “gap impedance”, or the impedance looking to the right from the right-most terminal of X1 is:

R2 Zg = jXm||(jX2 + ) (44)

![image 127](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile127.png>)

s A total, or terminal impedance is then

Zt = jX1 + Ra + Zg (45) and terminal current is

Vt It = (46)

![image 128](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile128.png>)

Zt Rotor current is found by using a current divider:

jXm I2 = It (47)

![image 129](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile129.png>)

jX2 + Rs2 + jXm “Air-gap” power is then calculated (assuming a three-phase machine):

![image 130](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile130.png>)

Pag = 3|I2|2

R2

(48) s

![image 131](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile131.png>)

This is real (time-average) power crossing the air-gap of the machine. Positive slip implies rotor speed less than synchronous and positive air-gap power (motor operation). Negative slip means rotor speed is higher than synchronous, negative air-gap power (from the rotor to the stator) and generator operation.

Now, note that this equivalent circuit represents a real physical structure, so it should be possible to calculate power dissipated in the physical rotor resistance, and that is:

Ps = Pags (49)

(Note that, since both Pag and s will always have the same sign, dissipated power is positive.) The rest of this discussion is framed in terms of motor operation, but the conversion to generator operation is simple. The difference between power crossing the air-gap and power dissipated in the rotor resistance must be converted from mechanical form:

Pm = Pag − Ps (50) and electrical input power is:

Pin = Pag + Pa (51) where armature dissipation is:

Pa = 3|It|2Ra (52) Output (mechanical) power is

Pout = Pag − Pw (53) Where Pw describes friction, windage and certain stray losses which we will discuss later.

And, finally, efficiency and power factor are:

η = Pout (54) Pin

![image 132](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile132.png>)

cos ψ = Pin (55) 3VtIt

![image 133](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile133.png>)

### 3.1 Example of Operation

The following MATLAB script generates a torque-speed and power-speed curve for the simple induction motor model described above. Note that, while the analysis does not require that any of the parameters, such as rotor resistance, be independent of rotor speed, this simple script does assume that all parameters are constant.

### 3.2 Example

That MATLAB script has been run for a standard motor with parameters given in Table 1.

Torque vs. speed and power vs. speed are plotted for this motor in Figure 3. These curves were generated by the MATLAB script shown above.

# 4 Squirrel Cage Machine Model

Now we derive a circuit model for the squirrel-cage motor using field analytical techniques. The model consists of two major parts. The first of these is a description of stator flux in terms of stator and rotor currents. The second is a description of rotor current in terms of air- gap flux. The result of all of this is a set of expressions for the elements of the circuit model for the induction machine.

To start, assume that the rotor is symmetrical enough to carry a surface current, the fundamental of which is:

Kr = ızRe Krej(sωt−pφ′)

![image 134](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile134.png>)

![image 135](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile135.png>)

![image 136](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile136.png>)

###### = ızRe Krej(ωt−pφ) (56)

![image 137](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile137.png>)

![image 138](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile138.png>)

% -----------------------------------------------------% Torque-Speed Curve for an Induction Motor % Assumes the classical model % This is a single-circuit model % Required parameters are R1, X1, X2, R2, Xm, Vt, Ns % Assumed is a three-phase motor % This thing does a motoring, full speed range curve % Copyright 1994 James L. Kirtley Jr. % ------------------------------------------------------s = .002:.002:1; % vector of slip N = Ns .* (1 - s); % Speed, in RPM oms = 2*pi*Ns/60; % Synchronous speed Rr = R2 ./ s; % Rotor resistance Zr = j*X2 + Rr; % Total rotor impedance Za = par(j*Xm, Zr); % Air-gap impedance Zt = R1 + j*X1 +Za; % Terminal impedance Ia = Vt ./ Zt; % Terminal Current I2 = Ia .* cdiv (Zr, j*Xm); % Rotor Current Pag = 3 .* abs(I2) .^2 .* Rr; % Air-Gap Power Pm = Pag .* (1 - s); % Converted Power Trq = Pag ./ oms; % Developed Torque

- subplot(2,1,1) plot(N, Trq) title(’Induction Motor’); ylabel(’N-m’);
- subplot(2,1,2) plot(N, Pm); ylabel(’Watts’); xlabel(’RPM’);


Table 1: Example, Standard Motor

![image 139](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile139.png>)

Rating 300 kw Voltage 440 VRMS, l-l

254 VRMS, l-n Stator Resistance R1 .73 Ω Rotor Resistance R2 .64 Ω Stator Reactance X1 .06 Ω Rotor Reactance X2 .06 Ω Magnetizing Reactance Xm 2.5 Ω Synchronous Speed Ns 1200 RPM

Induction Motor

300

250

200

N−m

150

100

50

0

0 200 400 600 800 1000 1200

Watts

x 104

- 0

- 0.5

- 1

1.5

2

- 2.5

- 3




0 200 400 600 800 1000 1200

RPM

Figure 3: Torque and Power vs. Speed for Example Motor

Note that in 56 we have made use of the simple transformation between rotor and stator coordinates:

φ′ = φ − ωmt (57) and that

pωm = ω − ωr = ω(1 − s) (58) Here, we have used the following symbols:

Kr is complex amplitude of rotor surface current s is per- unit “slip” ω is stator electrical frequency ωr is rotor electrical frequency ωm is rotational speed

![image 140](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile140.png>)

The rotor current will produce an air- gap flux density of the form:

Br = Re Brej(ωt−pφ) (59) where

![image 141](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile141.png>)

R Br = −jµ0 K pg r

(60)

![image 142](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile142.png>)

![image 143](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile143.png>)

![image 144](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile144.png>)

Note that this describes only radial magnetic flux density produced by the space fundamental of rotor current. Flux linked by the armature winding due to this flux density is:

λAR = lNSkS

This yields a complex amplitude for λAR:

0

Br(φ)Rdφ (61) −πp

![image 145](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile145.png>)

λAR = Re ΛARejωt (62) where

![image 146](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile146.png>)

2lµ0R2NSkS ΛAR = K p2g r

(63) Adding this to flux produced by the stator currents, we have an expression for total stator flux:

![image 147](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile147.png>)

![image 148](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile148.png>)

![image 149](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile149.png>)

3 4 µ0NS2RlkS2 2lµ0R2NSkS Λa = + LSl I +

2 K 4

(6 ) p

2 π p2g a

g r

![image 150](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile150.png>)

![image 151](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile151.png>)

![image 152](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile152.png>)

![image 153](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile153.png>)

![image 154](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile154.png>)

![image 155](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile155.png>)

![image 156](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile156.png>)

Expression 64 motivates a definiton of an equivalent rotor current I2 in terms of the space fundamental of rotor surface current density:

π R I2 = K 3 NSk z

![image 157](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile157.png>)

![image 158](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile158.png>)

![image 159](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile159.png>)

![image 160](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile160.png>)

S

Then we have the simple expression for stator flux:

(65)

Λa = (Lad + LSl)Ia + LadI2 (66) where Lad is the fundamental space harmonic component of stator inductance:

![image 161](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile161.png>)

![image 162](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile162.png>)

![image 163](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile163.png>)

3 4 µ0N2 L S

kS2Rl ad = (67) 2 π p2g

![image 164](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile164.png>)

![image 165](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile165.png>)

![image 166](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile166.png>)

### 4.1 Effective Air-Gap: Carter’s Coefficient

In induction motors, where the air-gap is usually quite small, it is necessary to correct the air-gap permeance for the effect of slot openings. These make the permeance of the air-gap slightly smaller than calculated from the physical gap, effectively making the gap a bit bigger. The ratio of effective to physical gap is:

t + s

geff = gt + s − gf(α) (68) where

![image 167](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile167.png>)

s f(α) = f

= αtan(α) − log secα (69)

![image 168](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile168.png>)

2g

### 4.2 Squirrel Cage Currents

The second part of this derivation is the equivalent of finding a relationship between rotor flux and I2. However, since this machine has no discrete windings, we must focus on the individual rotor bars.

Assume that there are NR slots in the rotor. Each of these slots is carrying some current. If the machine is symmetrical and operating with balanced currents, we may write an expression for current in the kth slot as:

ik = Re Ikejsωt (70) where

![image 169](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile169.png>)

Ik = Ie−j2NπpR (71)

![image 170](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile170.png>)

![image 171](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile171.png>)

![image 172](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile172.png>)

and I is the complex amplitude of current in slot number zero. Expression 71 shows a uniform progression of rotor current phase about the rotor. All rotor slots carry the same current, but that current is phase retarded (delayed) from slot to slot because of relative rotation of the current wave at slip frequency.

![image 173](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile173.png>)

The rotor current density can then be expressed as a sum of impulses:

Kz = Re⎛

⎞ (72)

NR−1

⎝ 1 j(ω − 2πp) ′ 2π

k e R δ(φ

I rt kN

![image 174](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile174.png>)

k=0 R − )

![image 175](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile175.png>)

![image 176](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile176.png>)

⎠

NR

![image 177](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile177.png>)

rotor current as a series of impulsive currents around the rotor.

The unit impulse function δ() is our way of approximating the

This rotor surface current may be expressed as a fourier series of traveling waves:

∞

Kz = Re Knej(ωrt−npφ′)

![image 178](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile178.png>)

n=−∞

(73)

Note that in 73, we are allowing for negative values of the space harmonic index n to allow for reverse- rotating waves. This is really part of an expansion in both time and space, although we are considering only the time fundamental part. We may recover the nth space harmonic component of 73 by employing the following formula:

1 2π Kn =< Kr(φ,t)e−j(ωrt−npφ)dφ > (74) π 0

![image 179](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile179.png>)

![image 180](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile180.png>)

Here the brackets <> denote time average and are here beause of the two- dimensional nature of the expansion. To carry out 74 on 72, first expand 72 into its complex conjugate parts:

- 1 NR−1 Kr =
- 2 k =0


![image 181](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile181.png>)

I j(ωrt−k2πp) I∗ −j(ω 2πp

e NR + e rt−kNR ) R R

![image 182](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile182.png>)

![image 183](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile183.png>)

![image 184](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile184.png>)

![image 185](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile185.png>)

![image 186](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile186.png>)

![image 187](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile187.png>)

2πk − ) (75) NR

δ(φ′

![image 188](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile188.png>)

If 75 is used in 74, the second half of 75 results in a sum of terms which time average to zero. The first half of the expression results in:

π R −1 2πpk

I 2 N Kn =

−j npφ 2πk

e NR ej δ(φ 2πR 0 k=0 − )dφ (76) NR

![image 189](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile189.png>)

![image 190](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile190.png>)

![image 191](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile191.png>)

![image 192](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile192.png>)

![image 193](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile193.png>)

The impulse function turns the integral into an evaluation of the rest of the integrand at the impulse. What remains is the sum:

I NR−1 j(n−1)2πkp Kn = e NR (77)

![image 194](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile194.png>)

![image 195](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile195.png>)

![image 196](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile196.png>)

2πR k =0 The sum in 77 is easily evaluated. It is:

![image 197](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile197.png>)

NR−1 2πkp(n−1)

j NR i P e N

f (n R = − 1)N = integer

![image 198](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile198.png>)

![image 199](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile199.png>)

R (78) k=0 0 otherwise

The integer in 78 may be positive, negative or zero. As it turns out, only the first three of these (zero, plus and minus one) are important, because these produce the largest magnetic fields and therefore fluxes. These are:

p (n − 1) = −1 or n = R

N −N p−p

![image 200](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile200.png>)

![image 201](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile201.png>)

R

- = 0 or n = 1
- = 1 or n = NRp+p (79)


![image 202](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile202.png>)

Note that 79 appears to produce space harmonic orders that may be of non- integer order. This is not really true: is is necessary that np be an integer, and 79 will always satisfy that condition.

So, the harmonic orders of interest to us are one and NR n+ = + 1 (80)

![image 203](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile203.png>)

p n− = −

NR p − 1 (81)

![image 204](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile204.png>)

Each of the space harmonics of the squirrel- cage current will produce radial flux density. A surface current of the form:

NRI Kn = Re ej(ωrt−npφ′) 2πR

(82) produces radial magnetic flux density:

![image 205](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile205.png>)

![image 206](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile206.png>)

Brn = Re Brnej(ωrt−npφ′) (83) where

![image 207](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile207.png>)

µ0NRI Brn = −j (84) 2πnpg

![image 208](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile208.png>)

![image 209](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile209.png>)

![image 210](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile210.png>)

In turn, each of the components of radial flux density will produce a component of induced voltage. To calculate that, we must invoke Faraday’s law:

![image 211](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile211.png>)

∂B ∇ × E = − (85) ∂t

![image 212](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile212.png>)

![image 213](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile213.png>)

The radial component of 85, assuming that the fields do not vary with z, is: 1 ∂ ∂Br Ez = R ∂φ − (86) ∂t Or, assuming an electric field component of the form: Ezn = Re Enej(ωrt−npφ) (87)

![image 214](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile214.png>)

![image 215](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile215.png>)

![image 216](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile216.png>)

![image 217](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile217.png>)

Using 84 and 87 in 86, we obtain an expres sion for electri c field induced by components of airgap flux:

ωrR En = B np n

(88)

![image 218](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile218.png>)

![image 219](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile219.png>)

![image 220](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile220.png>)

µ0NRωrR En = −j I (89) 2πg(np)2

![image 221](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile221.png>)

![image 222](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile222.png>)

![image 223](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile223.png>)

Now, the total voltage induced in a slot pushes current through the conductors in that slot. We may express this by:

E1 + En− + En+ = ZslotI (90)

![image 224](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile224.png>)

![image 225](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile225.png>)

![image 226](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile226.png>)

![image 227](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile227.png>)

![image 228](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile228.png>)

Now: in 90, there are three components of air- gap field. E1 is the space fundamental field, produced by the space fundamental of rotor current as well as by the space fundamental of stator current. The other two components on the left of 90 are produced only by rotor currents and actually represent additional reactive impedance to the rotor. This is often called zigzag leakage inductance. The parameter Zslot represents impedance of the slot itself: resistance and reactance associated with cross- slot magnetic fields. Then 90 can be re-written as:

µ0NRωrR 1 1 E1 = ZslotI + j +

I (91) (n+p)2 (n−p)2

![image 229](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile229.png>)

![image 230](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile230.png>)

![image 231](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile231.png>)

2πg

![image 232](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile232.png>)

![image 233](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile233.png>)

![image 234](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile234.png>)

![image 235](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile235.png>)

To finish this model, it is necessary to translate 91 back to the stator. See that 65 and 77 make the link between I and I2:

![image 236](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile236.png>)

![image 237](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile237.png>)

NR I2 = I (92) 6NSkS

![image 238](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile238.png>)

![image 239](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile239.png>)

![image 240](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile240.png>)

Then the electric field at the surface of the rotor is:

6NSkS 3 µ0NSkSR 1 1 E1 = Zs ot + jωr +

I (93) R π g (n+p)2 (n−p)2 2

N l

![image 241](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile241.png>)

![image 242](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile242.png>)

![image 243](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile243.png>)

![image 244](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile244.png>)

![image 245](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile245.png>)

![image 246](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile246.png>)

![image 247](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile247.png>)

![image 248](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile248.png>)

This must be translated into an equivalent stator voltage. To do so, we use 88 to translate 93 into a statement of radial magnetic field, then find the flux liked and hence stator voltage from that. Magnetic flux density is:

pE

Br = 1 ωrR

![image 249](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile249.png>)

![image 250](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile250.png>)

![image 251](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile251.png>)

6NSkSp Rslot 3 µ0NSkSp 1 1

)

I2 (94 where the slot impedance has been expressed by its real and imaginary parts:

= + jLslot + j NRR ωr π g

+ (n+p)2 (n−p)2

![image 252](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile252.png>)

![image 253](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile253.png>)

![image 254](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile254.png>)

![image 255](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile255.png>)

![image 256](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile256.png>)

![image 257](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile257.png>)

![image 258](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile258.png>)

)

Zslot = Rslot + jωrLslot (95 Flux linking the armature winding is:

![image 259](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile259.png>)

0

λag = NSkSlR Re Brej(ωt−pφ) dφ (96

)

![image 260](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile260.png>)

−2πp

![image 261](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile261.png>)

Which becomes:

λag = Re Λagejωt (97 where:

)

![image 262](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile262.png>)

2NSkSlR Λag = j B p r

(98 Then “air- gap” voltage is:

)

![image 263](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile263.png>)

![image 264](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile264.png>)

![image 265](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile265.png>)

2ωNSkSlR V ag = jωΛag = − B p r

![image 266](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile266.png>)

![image 267](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile267.png>)

![image 268](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile268.png>)

![image 269](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile269.png>)

12lNS2kS2 R2 6 µ0RlN 2

2

kS 1 1 2 slot +

= I jωL S

+ jω + (99 π g (n+p)2 (n−p)2

−

)

![image 270](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile270.png>)

![image 271](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile271.png>)

![image 272](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile272.png>)

![image 273](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile273.png>)

![image 274](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile274.png>)

![image 275](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile275.png>)

NR s

![image 276](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile276.png>)

Expression 99 describes the relationship between the space fundamental air- gap voltage V a and rotor current I2. This expression fits the equivalent circuit of Figure 4 if the definitions mad below hold:

g

![image 277](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile277.png>)

e

![image 278](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile278.png>)

X2 I ∩∩∩∩ 2

![image 279](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile279.png>)

![image 280](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile280.png>)

![image 281](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile281.png>)

![image 282](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile282.png>)

<<<>> Rs2

![image 283](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile283.png>)

![image 284](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile284.png>)

![image 285](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile285.png>)

Figure 4: Rotor Equivalent Circuit

12lN2k2 6 µ0RlN2k2 1 1 X2 = ω NRS S Lslot + ωπ g S S (NR + p)2 + (NR − p)2 (100

)

![image 286](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile286.png>)

![image 287](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile287.png>)

![image 288](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile288.png>)

![image 289](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile289.png>)

![image 290](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile290.png>)

12lN2 R2 = S

kS2

Rslot (101 NR

)

![image 291](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile291.png>)

The first term in 100 expresses slot leakage inductance for the rotor. Similarly, 101 expresses rotor resistance in terms of slot resistance. Note that Lslot and Rslot are both expressed per unit length. The second term in 100 expresses the “zigzag” leakage inductance resulting from harmonics on the order of rotor slot pitch.

Next, see that armature flux is just equal to air- gap flux plus armature leakage inductance. That is, 66 could be written as:

Λa = Λag + LalIa (102)

![image 292](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile292.png>)

![image 293](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile293.png>)

![image 294](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile294.png>)

### 4.3 Stator Leakage

There are a number of components of stator leakage Lal, each representing flux paths that do not directly involve the rotor. Each of the components adds to the leakage inductance. The most prominent components of stator leakage are referred to as slot, belt, zigzag, end winding, and skew. Each of these will be discussed in the following paragraphs.

- 4.3.1 Belt Leakage


Belt and zigzag leakage components are due to air- gap space harmonics. As it turns out, these are relatively complicated to estimate, but we may get some notion from our first- order view of the machine. The trouble with estimating these leakage components is that they are not really independent of the rotor, even though we call them “leakage”. Belt harmonics are of order n = 5 and n = 7. If there were no rotor coupling, the belt harmonic leakage terms would be:

3 4 µ0NS2k52Rl Xag5 = ω (103)

![image 295](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile295.png>)

![image 296](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile296.png>)

![image 297](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile297.png>)

- 2 π 52p2g
- 3 4 µ0N2 2


k7Rl

Xag7 = ω S

(104) 2 π 72p2g

![image 298](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile298.png>)

![image 299](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile299.png>)

![image 300](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile300.png>)

The belt harmonics link to the rotor, however, and actually appear to be in parallel with components of rotor impedance appropriate to 5p and 7p pole- pair machines. At these harmonic orders we can usually ignore rotor resistance so that rotor impedance is purely inductive. Those components are:

12lN2 2 2 2 X = ω S

k5 1 1 2 NR slot π g (NR + 5p)2 + (NR − 5p)2 (105)

k5 6 µ0RlN ,5 L + ω S

![image 301](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile301.png>)

![image 302](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile302.png>)

![image 303](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile303.png>)

![image 304](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile304.png>)

![image 305](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile305.png>)

12lN2 2 2 2 X = ω S

k7 1 1 2 NR slot π g (NR + 7p)2 + (NR − 7p)2 (106)

k7 6 µ0RlN ,7 L + ω S

![image 306](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile306.png>)

![image 307](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile307.png>)

![image 308](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile308.png>)

![image 309](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile309.png>)

![image 310](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile310.png>)

In the simple model of the squirrel cage machine, because the rotor resistances are relatively small and slip high, the effect of rotor resistance is usually ignored. Then the fifth and seventh harmonic components of belt leakage are:

X5 = Xag5 X2,5 (107)

X7 = Xag7 X2,7 (108)

- 4.3.2 Zigzag Leakage Stator zigzag leakage is from those harmonics of the orders pns = Nslots ± p where Nslots.

3 4 µ0NS2Rl kn + Xz = ω s

kn −

+ s (109) 2 π g (Nslots + p)2 (Nslots − p)2

Note that these harmonic orders do not tend to be shorted out by the rotor cage and so no direct interaction with the cage is ordinarily accounted for.

- 4.3.3 Skew Effect


![image 311](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile311.png>)

![image 312](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile312.png>)

![image 313](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile313.png>)

![image 314](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile314.png>)

![image 315](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile315.png>)

In order to reduce saliency effects that occur because the rotor teeth will tend to try to align with the stator teeth, induction motor designers always use a different number of slots in the rotor and stator. There still may be some tendency to align, and this produces “cogging” torques which in turn produce vibration and noise and, in severe cases, can retard or even prevent starting. To reduce this tendency to “cog”, rotors are often built with a little “skew”, or twist of the slots from one end to the other. Thus, when one tooth is aligned at one end of the machine, it is un-aligned at the other end. A side effect of this is to reduce the stator and rotor coupling by just a little for the space fundamental but possibly by a lot for the space harmonics. This produces leakage reactance and affects coupling to the rotor. We estimate this coupling effect here. Consider a flux density Br = B1 cos pθ, linking a (possibly) skewed full-pitch current path:

2 l 2 πp+pς xl

![image 316](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile316.png>)

![image 317](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile317.png>)

![image 318](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile318.png>)

![image 319](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile319.png>)

λ = B1 cos pθRdθdx

−2l −2πp+pς xl

![image 320](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile320.png>)

![image 321](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile321.png>)

![image 322](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile322.png>)

![image 323](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile323.png>)

Here, the skew in the rotor is ς electrical radians from one end of the machine to the other. Evaluation of this yields:

2B1Rl sin ς λ = 2

![image 324](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile324.png>)

![image 325](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile325.png>)

![image 326](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile326.png>)

p 2ς

![image 327](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile327.png>)

The air-gap mutual reactance is modified by skew for each space harmonic. Noting the electrical skew angle for harmonic number n is ςn = nς, the air-gap mutual reactance is:

Xm,n = Xagnkσ,n where the skew factor is:

sin nς kσ,n = nς2

![image 328](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile328.png>)

![image 329](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile329.png>)

![image 330](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile330.png>)

2

jX’l

jXl jXl

Z’ ag

Z r j X r

j Xm

Figure 5: Effect of Skew on Equivalent Circuit

Figure 5 shows the equivalent circuit that results from the skew leakage. (This circuit fragment muste be replicated for each of the space harmonics). The mutual branch has reactance

Xm = Xagkσ The two leakage branches have reactance:

Xℓ = Xag (1 − kσ)

The impedance Zr represents the rest of the rotor leakage and resistance. The ’T’ circuit connected to the rotor impedance can be transformed to the circuit on the right and will have the same driving point impedance if:

1 1 +

1

x′l = xl

kσ2 kσ kσ2 − 1 Z′

= Xag

![image 331](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile331.png>)

![image 332](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile332.png>)

![image 333](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile333.png>)

1 r = Zr

![image 334](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile334.png>)

kσ2

- 4.3.4 Stator Slot Leakage


Currents in the stator slots produce fluxes that link the stator conductors but not the rotor. To estimate these fluxes, refer to the slot geometry shown in Figure 4.3.4. This shows a possibly unrealistic straight-sided stator slot. Typical in induction machines is for such slots to be trapezoidal in shape. A more careful field analysis than we will do here shows that this analysis will be no more than a few percent in error if the slot width used in the calculation is the slot top (the end of the slot closest to the air-gap).

There are five important dimensions here: the slot height h, width w and the slot depression height d and width u, and (not shown) length ℓ. To estimate slot leakage inductance we assume some current in the slot, calculate the magnetic energy that results and then use the expression:

- 1

wm = LℓI2

- 2


![image 335](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile335.png>)

If there are N conductors in the slot, each carrying current I, the current density in the slot is:

NI J =

![image 336](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile336.png>)

hw

Using Ampere’s Law around a loop (shown dotted in the figure), magnetic field in the x direction at height y from the bottom of the slot is:

NI y

Hx = − w h In the slot depression that field is:

![image 337](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile337.png>)

![image 338](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile338.png>)

NI Hxd = − u Magnetic energy stored in the slot and slot depression are then conveniently calculated as:

![image 339](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile339.png>)

1 h w = L 2

1 2 1 2 1 h d 2 2 m ℓI = wℓ µ0Hxdy + udℓ Hxd = ℓµ0

N I 2 2

+ 0 3 w u

![image 340](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile340.png>)

![image 341](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile341.png>)

![image 342](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile342.png>)

![image 343](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile343.png>)

![image 344](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile344.png>)

![image 345](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile345.png>)

2

Noting the slot permeance as:

1 h d

P = ℓµ0

+

![image 346](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile346.png>)

![image 347](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile347.png>)

![image 348](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile348.png>)

3 w u We have the total inductance of the slot to be:

Lℓ = PN2

For the purpose of this estimate we will assume an ordinary winding consisting of coils of Nc turns each. For such a winding if there are m slots per pole per phase and p pole pairs and if the winding is short-pitched by Nsp slots, there will be 2p(m−Nsp) slots per phase with two coils from the same phase and 2pNsp slots per phase sharing another phase. (We assume here a three phase machine). Then the ’self’ slot leakage inductance must be:

Lsℓ = P 4Nc22p(m − Nsp) + Nc22pNsp

Since there are a total of pNsp ’mutual’ slots between each pair of phases, and the sense of the windings is opposite, the mutual component of slot leakage is:

Lmℓ = −PpNspNc2 Total slot leakage is then:

Lℓ = Lsℓ − Lmℓ = PpNc2 (8m − 5Nsp) Expressed in terms of the total number of stator turns, Na = 2pmNc,

N2 L = a

2 5 Nsp ℓ P p m − 4 m2

![image 349](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile349.png>)

![image 350](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile350.png>)

![image 351](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile351.png>)

![image 352](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile352.png>)

#### u

#### d

#### J

#### y

#### w

#### h

#### x

Figure 6: Stator Slot Geometry for Leakage Calculation

- 4.3.5 End Winding Leakage


The final component of leakage reactance is due to the end windings. This is perhaps the most difficult of the machine parameters to estimate, being essentially three-dimensional in nature. There are a number of ways of estimating this parameter, but for our purposes we will use a simplified parameter from Alger[1]:

14 q µ0RN2 Xe = a (p 4π2 2 p2 − 0.3)

![image 353](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile353.png>)

![image 354](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile354.png>)

![image 355](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile355.png>)

As with all such formulae, extreme care is required here, since we can give little guidance as to when this expression is correct or even close. And we will admit that a more complete treatment of this element of machine parameter construction would be an improvement.

### 4.4 Stator Winding Resistance

Estimating stator winding resistance is fairly straightforward once end winding geometry is known. Total length of the armature winding is, per phase:

ℓw = Na2(ℓ + ℓe)

Estimating ℓe, the length of one end winding, requires knowing how the winding is laid out and is beyond our scope here. (But once you see it you will know that length.)

The area of the winding may be estimated by knowing wire diameter and how many strands are in parallel:

π

Aw = d2 4 w

Ninh The area of the winding is related to slot area by a winding factor:

![image 356](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile356.png>)

2NcAw λa =

![image 357](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile357.png>)

Aslot Winding resistance, per phase, is simply

ℓw Ra =

![image 358](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile358.png>)

σAw

where σ is wire conductivity. Note that conductivity of the materials used in induction machines is a function of temperature and so will be winding resistance (and rotor resistance for that matter).

The Fitzgerald, Kingsley and Umans textbook[2] gives the following correction for resistance of copper:

T0 + T RT = Rt

![image 359](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile359.png>)

T0 + t

where RT and Rt are resistances at temperatures T and t. T0 = 234.5 for copper with basic conductivity of IACS (5.8 × 107S/m)[3]. For aluminum with conductivity of 63% of IACS, T0 ≈ 212.9 Temperatures are given in Celcius.

### 4.5 Harmonic Order Rotor Resistance and Stray Load Losses

It is important to recognize that the machine rotor “sees” each of the stator harmonics in essentially the same way, and it is quite straightforward to estimate rotor parameters for the harmonic orders,

- as we have done just above. Now, particularly for the “belt” harmonic orders, there are rotor currents flowing in response to stator mmf’s at fifth and seventh space harmonic order. The resistances attributable to these harmonic orders are:


12lN2k2 R2,5 = NRs 5 Rslot,5 (110)

![image 360](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile360.png>)

12lN2 R s

k72

2,7 = NR Rslot,7 (111) The higher-order slot harmonics will have relative frequencies (slips) that are:

![image 361](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile361.png>)

n sn = 1 ∓ (1 − s)n

= 6k + 1

k an integer (112) n = 6k − 1

The induction motor electromagnetic interaction can now be described by an augmented magnetic circuit as shown in Figure 21. Note that the terminal flux of the machine is the sum of all of the harmonic fluxes, and each space harmonic is excited by the same current so the individual harmonic components are in series.

Each of the space harmonics will have an electromagnetic interaction similar to the fundamental: power transferred across the air-gap is:

R2,n 2,n sn

Pem,n = 3I2

![image 362](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile362.png>)

Of course dissipation in each circuit is:

Pd,n = 3I22,nR2,n leaving

R2,n m,n = 3I2,n (1 )

P 2

− sn s

![image 363](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile363.png>)

n

Note that this equivalent circuit has provision for two sets of circuits which look like “cages”. In fact one of these sets is for the solid rotor body if that exists. We will discuss that anon. There is also a provision (rc) for loss in the stator core iron.

Power deposited in the rotor harmonic resistance elements is characterized as “stray load” loss because it is not easily computed from the simple machine equivalent circuit.

### 4.6 Slot Models

Some of the more interesting things that can be done with induction motors have to do with the shaping of rotor slots to achieve particular frequency-dependent effects. We will consider here three cases, but there are many other possibilities.

First, suppose the rotor slots are representable as being rectangular, as shown in Figure 7, and assume that the slot dimensions are such that diffusion effects are not important so that current in

the slot conductor is approximately uniform. In that case, the slot resistance and inductance per unit length are:

1 Rslot = wshsσ (113) hs Lslot = µ0 (114) 3ws

![image 364](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile364.png>)

![image 365](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile365.png>)

The slot resistance is obvious, the slot inductance may be estimated by recognizing that if the current in the slot is uniform, magnetic field crossing the slot must be:

I x Hy =

![image 366](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile366.png>)

![image 367](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile367.png>)

ws hs Then energy stored in the field in the slot is simply:

- 1 hs Ix 2

L I2

µ0 1 µ0hs

- 2 slot = ws 0 2 wshs dx = 6 ws I2


![image 368](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile368.png>)

![image 369](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile369.png>)

![image 370](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile370.png>)

![image 371](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile371.png>)

![image 372](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile372.png>)

## wd

## hd

## x hs

## y

## ws

Figure 7: Single Slot

### 4.7 Deep Slots

Now, suppose the slot is not small enough that diffusion effects can be ignored. The slot becomes “deep” to the extent that its depth is less than (or even comparable to) the skin depth for conduction

- at slip frequency. Conduction in this case may be represented by using the Diffusion Equation:


![image 373](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile373.png>)

∂H H = µ0σ

∇2

![image 374](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile374.png>)

![image 375](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile375.png>)

∂t In the steady state, and assuming that only cross-slot flux (in the y direction) is important, and the only variation that is important is in the radial (x) direction:

∂2Hy

= jωsµ0σHy ∂x2

![image 376](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile376.png>)

This is solved by solutions of the form:

Hy = H±e±(1+j)xδ where the skin depth is

![image 377](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile377.png>)

![image 378](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile378.png>)

2 ωsµ0σ

δ =

![image 379](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile379.png>)

Since Hy must vanish at the bottom of the slot, it must take the form:

sinh(1 + j)x Hy = Htop δ

![image 380](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile380.png>)

![image 381](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile381.png>)

sinh(1 + j)hδs Since current is the curl of magnetic field,

![image 382](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile382.png>)

∂Hy 1 + j cosh(1 + j)hs Jz = σEz = ∂x = Htop δ sinh(1 + j)hδδs

![image 383](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile383.png>)

![image 384](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile384.png>)

![image 385](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile385.png>)

![image 386](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile386.png>)

![image 387](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile387.png>)

Then slot impedance, per unit length, is:

1 1 + j hs Zslot = ws σδ coth(1 + j) δ

![image 388](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile388.png>)

![image 389](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile389.png>)

![image 390](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile390.png>)

Of course the impedance (purely reactive) due to the slot depression must be added to this. It is possible to extract the real and imaginary parts of this impedance (the process is algebraically a bit messy) to yield:

1 sinh 2hs + sin 2hs Rslot = wsσδ cosh 2hδδs − cos 2hδδs

![image 391](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile391.png>)

![image 392](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile392.png>)

![image 393](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile393.png>)

![image 394](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile394.png>)

![image 395](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile395.png>)

![image 396](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile396.png>)

hd 1 1 sinh2hs L = µ + δ

sin 2hδs slot 0

− wd ωs wsσδ cosh 2hδs − cos 2hδs

![image 397](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile397.png>)

![image 398](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile398.png>)

![image 399](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile399.png>)

![image 400](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile400.png>)

![image 401](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile401.png>)

![image 402](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile402.png>)

![image 403](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile403.png>)

![image 404](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile404.png>)

### 4.8 Arbitrary Slot Shape Model

It is possible to obtain a better model of the behavior of rotor conductor slots by using simple numerical methods. In many cases rotor slots are shaped with the following objectives in mind:

- 1. A substantial part of the periphery of the rotor should be devoted to active conductor, for good running performance.
- 2. The magnetic iron of the rotor must occupy a certain fraction of the periphery, to avoid saturation.
- 3. For good starting performance, some means of forcing current to flow only in the top part of the rotor bar should be devised.


Generally the rotor teeth, which make up part of the machine’s magnetic circuit, are of roughly constant width to avoid flux concentration. The rotor conductor bars are therefore tapered, with their narrow ends towards the center of the rotor. To provide for current concentration on starting they often have a ’starting bar’ at the outer periphery of the rotor with a much narrower region which has high inductance just below. The bulk of the rotor bar occupies the tapered region allowed between the teeth.

This geometry is quite a bit more complicated than that described in the previous section. Note that, if we can describe the slot impedance per unit length as a function of frequency: Zs(ω) = Rs(ω) + jXs(ω), we can carry out the analysis of the machine as described previously. Thus our analysis is directed toward frequency response modeling of the rotor slot. Focusing then on a single slot, use the notation as described in Figure 8.

Ez[n]

###### w[n]

∆ x

x = n Ez[n−1]

∆ x

x

y z

Figure 8: Slot Geometry Notation The impedance per unit length is the ratio between slot current and axial electric field: E Zs = z I

![image 405](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile405.png>)

![image 406](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile406.png>)

![image 407](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile407.png>)

For the purpose of this analysis we will use the symbol x as the radial distance from the bottom of the slot. Assume the slot can be divided radially into a number of regions or ’slices’, each with radial height ∆x. We further assume that currents are axially (z) directed and that magnetic field crosses the slot in the y direction. Under these assumptions the electric field at the top of one of the slices is related to the electric field at the bottom of the slice by magnetic field crossing through the slice. Using the trapezoidal rule for integration:

∆x Ez(x) − Ez(x − ∆x) = jωµ0 + 2

Hy(x) Hy(x − ∆x) The magnetic field is simply:

![image 408](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile408.png>)

![image 409](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile409.png>)

![image 410](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile410.png>)

![image 411](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile411.png>)

![image 412](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile412.png>)

1 x 1 Hy(x) = σw(x)Ez(x)dx =

nIn i=1

![image 413](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile413.png>)

![image 414](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile414.png>)

w(x) 0 wn

![image 415](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile415.png>)

![image 416](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile416.png>)

where In is the total current flowing in one slice. Note that this can be reformulated into a ladder network by again using the trapezoidal rule for integration: current flowing in slice number n would

be:

∆x In = σ (wnEn + wn−1En−1) 2

![image 417](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile417.png>)

![image 418](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile418.png>)

![image 419](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile419.png>)

![image 420](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile420.png>)

Now the slot may be described as is shown in the ladder network of Figure 9. The incremental reactance of one slice is:

2 Xn = ωµ0∆x

![image 421](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile421.png>)

(wn + wn−1) and the resistance of a slice is:

1 2 Rn =

![image 422](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile422.png>)

![image 423](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile423.png>)

σ∆x wn + wn−1

L[n] L[n] L[n−1] L[n−1] 2 2 2 2

R[n] R[n−1]

Figure 9: Slot Impedance Ladder Network

The procedure is to start at the bottom of the slot, corresponding to the right-hand end of the ladder (the inductance at the bottom of the slot is infinite so the first slice has only the resistance), and building toward the top of the slot.

### 4.9 Multiple Cages

In some larger induction motors the rotor cage is built in such a way as to separate the functions of ’starting’ and ’running’. The purpose of a “deep” slot is to improve starting performance of a motor. When the rotor is stationary, the frequency seen by rotor conductors is relatively high, and current crowding due to the skin effect makes rotor resistance appear to be high. As the rotor accelerates the frequency seen from the rotor drops, lessening the skin effect and making more use of the rotor conductor. This, then, gives the machine higher starting torque (requiring high resistance) without compromising running efficiency.

This effect can be carried even further by making use of multiple cages, such as is shown in Figure 10. Here there are two conductors in a fairly complex slot. Estimating the impedance of this slot is done in stages to build up an equivalent circuit.

Assume for the purposes of this derivation that each section of the multiple cage is small enough that currents can be considered to be uniform in each conductor. Then the bottom section may be represented as a resistance in series with an inductance:

1 Ra =

![image 424](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile424.png>)

σw1h1 µ0 h1

La =

![image 425](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile425.png>)

![image 426](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile426.png>)

3 w1 The narrow slot section with no conductor between the top and bottom conductors will contribute an inductive impedance:

hs Ls = µ0

![image 427](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile427.png>)

ws

wd

hd

h2

hs

w2

ws

h1

w1

Figure 10: Double Slot

The top conductor will have a resistance:

1 Rb =

![image 428](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile428.png>)

σw2h2 Now, in the equivalent circuit, current flowing in the lower conductor will produce a magnetic field across this section, yielding a series inductance of

h2 Lb = µ0

![image 429](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile429.png>)

w2

By analogy with the bottom conductor, current in the top conductor flows through only one third of the inductance of the top section, leading to the equivalent circuit of Figure 11, once the inductance of the slot depression is added on:

hd Lt = µ0

![image 430](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile430.png>)

wd

Lt 13Lb 23Lb Ls La ∩∩∩∩ ∩∩∩∩

![image 431](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile431.png>)

![image 432](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile432.png>)

∩∩∩∩ ∩∩∩∩ ∩∩∩∩

![image 433](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile433.png>)

![image 434](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile434.png>)

![image 435](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile435.png>)

![image 436](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile436.png>)

![image 437](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile437.png>)

![image 438](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile438.png>)

![image 439](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile439.png>)

![image 440](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile440.png>)

![image 441](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile441.png>)

![image 442](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile442.png>)

![image 443](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile443.png>)

![image 444](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile444.png>)

<

> <>

<>Rb <>Ra < <

![image 445](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile445.png>)

![image 446](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile446.png>)

![image 447](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile447.png>)

Figure 11: Equivalent Circuit: Double Bar

Now, this rotor bar circuit fits right into the framework of the induction motor equivalent circuit, shown for the double cage case in Figure 12, with

12lN2 R S

kS2 2a = Ra NR

![image 448](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile448.png>)

12lN2 R2b = S

kS2

Rb NR

![image 449](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile449.png>)

12lN2 X2a = ω S

kS2 2

( Lb + Ls + La) NR 3

![image 450](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile450.png>)

![image 451](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile451.png>)

12lN2 X2a = ω S

kS2 1

(Lt + Lb) NR 3

![image 452](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile452.png>)

![image 453](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile453.png>)

X2b

X1

X2a

Ra

Ia I2

∩∩∩∩

∩∩∩∩

∩∩∩∩

∧ ∧ ∧ ∨ ∨

![image 454](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile454.png>)

![image 455](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile455.png>)

![image 456](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile456.png>)

![image 457](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile457.png>)

![image 458](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile458.png>)

![image 459](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile459.png>)

![image 460](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile460.png>)

![image 461](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile461.png>)

![image 462](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile462.png>)

![image 463](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile463.png>)

![image 464](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile464.png>)

![image 465](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile465.png>)

![image 466](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile466.png>)

⊃Xm

< < <

< < <

> >

> >

R2b s

R2a s

![image 467](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile467.png>)

![image 468](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile468.png>)

![image 469](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile469.png>)

![image 470](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile470.png>)

![image 471](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile471.png>)

![image 472](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile472.png>)

Figure 12: Equivalent Circuit: Double Cage Rotor

### 4.10 Rotor End Ring Effects

It is necessary to correct for “end ring” resistance in the rotor. To do this, we note that the magnitude of surface current density in the rotor is related to the magnitude of individual bar current by:

2πR Iz = Kz (115)

![image 473](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile473.png>)

NR Current in the end ring is:

R IR = Kz (116) p

![image 474](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile474.png>)

Then it is straightforward to calculate the ratio between power dissipated in the end rings to power dissipated in the conductor bars themselves, considering the ratio of current densities and volumes. Assuming that the bars and end rings have the same radial extent, the ratio of current densities is:

JR NR wr

= (117) Jz 2πp lr

![image 475](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile475.png>)

![image 476](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile476.png>)

![image 477](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile477.png>)

where wr is the average width of a conductor bar and lr is the axial end ring length.

Now, the ratio of losses (and hence the ratio of resistances) is found by multiplying the square of current density ratio by the ratio of volumes. This is approximately:

Rend NR wr 2 2πR lr NRRwr

= 2 = (118) Rslot 2πp lr NRl wr πllrp2

![image 478](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile478.png>)

![image 479](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile479.png>)

![image 480](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile480.png>)

![image 481](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile481.png>)

![image 482](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile482.png>)

![image 483](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile483.png>)

### 4.11 Windage

Bearing friction, windage loss and fan input power are often regarded as elements of a “black art”. We approach them with some level of trepidation, for motor manufacturers seem to take a highly empirical view of these elements. What follows is an attempt to build reasonable but simple models for two effects: loss in the air gap due to windage and input power to the fan for cooling. Some caution is required here, for these elements of calculation have not been properly tested, although they seem to give reasonable numbers

The first element is gap windage loss. This is produced by shearing of the air in the relative rotation gap. It is likely to be a signifigant element only in machines with very narrow air gaps or very high surface speeds. But these include, of course, the high performance machines with which

we are most interested. We approach this with a simple “couette flow” model. Air-gap shear loss is approximately:

Pw = 2πR4Ω3lρaf (119)

where ρa is the density of the air-gap medium (possibly air) and f is the friction factor, estimated by:

.0076 f = 1 (120)

![image 484](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile484.png>)

![image 485](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile485.png>)

Rn4 and the Reynold’s Number Rn is

ΩRg Rn = (121) νair

![image 486](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile486.png>)

and νair is the kinematic viscosity of the air-gap medium.

The second element is fan input power. We base an estimate of this on two hypotheses. The first of these is that the mass flow of air circulated by the fan can be calculated by the loss in the motor and an average temperature rise in the cooling air. The second hypothesis is the the pressure rise of the fan is established by the centrifugal pressure rise associated with the surface speed at the outside of the rotor. Taking these one at a time: If there is to be a temperature rise ∆T in the cooling air, then the mass flow volume is:

Pd m˙ =

![image 487](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile487.png>)

Cp∆T and then volume flow is just

m˙ v˙ =

![image 488](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile488.png>)

ρair Pressure rise is estimated by centrifugal force:

∆P = ρair

ω p rfan

![image 489](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile489.png>)

2

then power is given by:

Pfan = ∆Pv˙ For reference, the properties of air are:

![image 490](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile490.png>)

Density ρair 1.18 kg/m2 Kinematic Viscosity νair 1.56 × 10−5 m2/sec Heat Capacity Cp 1005.7 J/kg

### 4.12 Magnetic Circuit Loss and Excitation

There will be some loss in the stator magnetic circuit due to eddy current and hysteresis effects in the core iron. In addition, particularly if the rotor and stator teeth are saturated there will be MMF expended to push flux through those regions. These effects are very difficult to estimate from first principles, so we resort to a simple model.

Assume that the loss in saturated steel follows a law such as:

ωe ǫf Pd = PB

![image 491](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile491.png>)

ωB

ǫb

B

( 22)

1 B

![image 492](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile492.png>)

B

This is not too bad an estimate for the behavior of core iron. Typically, ǫf is a bit less than two (between about 1.3 and 1.6) and ǫb is a bit more than two (between about 2.1 and 2.4). Of course this model is good only for a fairly restricted range of flux density. Base dissipation is usually expressed in “watts per kilogram”, so we first compute flux density and then mass of the two principal components of the stator iron, the teeth and the back iron.

In a similar way we can model the exciting volt-amperes consumed by core iron by something like:

Qc =

B ǫv2 ω

ǫv1

B V a1

(123) BB BB ωB

+ V a2

![image 493](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile493.png>)

![image 494](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile494.png>)

![image 495](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile495.png>)

This, too, is a form that appears to be valid for some steels. Quite obviously it may be necessary to develop different forms of curve ’fits’ for different materials.

Flux density (RMS) in the air-gap is:

pVa Br = (124)

![image 496](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile496.png>)

2RlNak1ωs Then flux density in the stator teeth is:

wt + w1 Bt = Br (125) wt

![image 497](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile497.png>)

where wt is tooth width and w1 is slot top width. Flux in the back-iron of the core is R Bc = Br (126)

![image 498](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile498.png>)

pdc where dc is the radial depth of the core.

One way of handling this loss is to assume that the core handles flux corresponding to terminal voltage, add up the losses and then compute an equivalent resistance and reactance:

3 rc = |Va|2 Pcore 3|Va 2

![image 499](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile499.png>)

xc = |

![image 500](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile500.png>)

Qcore then put this equivalent resistance in parallel with the air-gap reactance element in the equivalent circuit.

# 5 Solid Iron Rotor Bodies

Solid steel rotor electric machines (SSRM) can be made to operate with very high surface speeds and are thus suitable for use in high RPM situations. They resemble, in form and function, hysteresis machines. However, asynchronous operation will produce higher power output because it takes advantage of higher flux density. We consider here the interactions to be expected from solid iron rotor bodies. The equivalent circuits can be placed in parallel (harmonic-by-harmonic) with the equivalent circuits for the squirrel cage, if there is also a cage in the machine.

To estimate the rotor parameters R2s and X2s, we assume that important field quantities in the machine are sinusoidally distributed in time and space, so that radial flux density is:

Br = Re Brej(ωt−pφ) (127) and, similarly, axially directed rotor surface current is:

![image 501](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile501.png>)

Kz = Re Kzej(ωt−pφ) (128) Now, since by Faraday’s law:

![image 502](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile502.png>)

![image 503](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile503.png>)

∂B ∇ × E = − (129)

![image 504](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile504.png>)

![image 505](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile505.png>)

∂t we have, in this machine geometry:

1 ∂ ∂B Ez =

R ∂φ − r (130)

![image 506](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile506.png>)

![image 507](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile507.png>)

![image 508](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile508.png>)

∂t The transformation between rotor and stator coordinates is:

φ′ = φ − ωmt (131) where ωm is rotor speed. Then:

pωm = ω − ωr = ω(1 − s) (132) and

Now, axial electric field is, in the frame of the rotor, just:

Ez = Re Ezej(ωt−pφ) (133)

![image 509](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile509.png>)

= Re Ezej(ωrt−pφ ′) (134) and

![image 510](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile510.png>)

ωrR Ez = B p r

(135) Of course electric field in the rotor frame is related to rotor surface current by:

![image 511](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile511.png>)

![image 512](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile512.png>)

![image 513](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile513.png>)

Ez = ZsKz (136)

![image 514](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile514.png>)

![image 515](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile515.png>)

![image 516](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile516.png>)

Now these quantities can be related to the stator by noting that air-gap voltage is related to radial flux density by:

p Br = V 2lNak1Rω ag

(137) The stator-equivalent rotor current is:

![image 517](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile517.png>)

![image 518](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile518.png>)

![image 519](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile519.png>)

π R I2 = K 3 Nak z

![image 520](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile520.png>)

![image 521](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile521.png>)

![image 522](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile522.png>)

![image 523](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile523.png>)

a

Then we can find stator referred, rotor equivalent impedance to be:

(138)

V ag 3 4 l ω Z 2 2

Ez 2 = = N

(139) I π ωr Kz

k 2 a

![image 524](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile524.png>)

![image 525](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile525.png>)

2 R a

![image 526](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile526.png>)

![image 527](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile527.png>)

![image 528](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile528.png>)

![image 529](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile529.png>)

![image 530](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile530.png>)

![image 531](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile531.png>)

![image 532](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile532.png>)

![image 533](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile533.png>)

![image 534](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile534.png>)

Now, if rotor surface impedance can be expressed as:

Zs = Rs + jωrLs (140) then

![image 535](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile535.png>)

R2 Z2 = + jX2 (141)

![image 536](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile536.png>)

s where

![image 537](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile537.png>)

3 4 l R2 = N2 s X2 = N2k2Xs (143)

- 2 R a

k12R (142)

π

- 3 4 l


![image 538](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile538.png>)

![image 539](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile539.png>)

![image 540](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile540.png>)

2 π R a 1

![image 541](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile541.png>)

![image 542](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile542.png>)

![image 543](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile543.png>)

Now, to find the rotor surface impedance, we make use of a nonlinear eddy-current model proposed by Agarwal. First we define an equivalent penetration depth (similar to a skin depth):

![image 544](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile544.png>)

2Hm δ = (144)

![image 545](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile545.png>)

ωrσB0

where σ is rotor surface material volume conductivity, B0, ”saturation flux density” is taken to be 75 % of actual saturation flux density and

3 N Hm = |Kz| a

ka

= |I2| (145)

![image 546](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile546.png>)

![image 547](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile547.png>)

π R Then rotor surface resistivity and surface reactance are:

![image 548](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile548.png>)

![image 549](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile549.png>)

16 1 Rs = (146) 3π σδ

![image 550](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile550.png>)

![image 551](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile551.png>)

Xs = .5Rs (147)

Note that the rotor elements X2 and R2 depend on rotor current I2, so the problem is nonlinear. We find, however, that a simple iterative solution can be used. First we make a guess for R2 and find currents. Then we use those currents to calculate R2 and solve again for current. This procedure is repeated until convergence, and the problem seems to converge within just a few steps.

Aside from the necessity to iterate to find rotor elements, standard network techniques can be used to find currents, power input to the motor and power output from the motor, torque, etc.

### 5.1 Solution

Not all of the equivalent circuit elements are known as we start the solution. To start, we assume a value for R2, possibly some fraction of Xm, but the value chosen doesn not seem to matter much. The rotor reactance X2 is just a fraction of R2. Then, we proceed to compute an “air-gap” impedance, just the impedance looking into the parallel combination of magnetizing and rotor branches:

R2 Zg = jXm||(jX2 + ) (148)

![image 552](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile552.png>)

s (Note that, for a generator, slip s is negative).

A total impedance is then

Zt = jX1 + R1 + Zg (149) and terminal current is

Vt It = (150)

![image 553](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile553.png>)

Zt Rotor current is just:

jXm I2 = It (151)

![image 554](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile554.png>)

jX2 + Rs2

![image 555](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile555.png>)

Now it is necessary to iteratively correct rotor impedance. This is done by estimating flux density at the surface of the rotor using (145), then getting a rotor surface impedance using (146) and using that and (143 to estimate a new value for R2. Then we start again with (148). The process “drops through” this point when the new and old estimates for R2 agree to some criterion.

### 5.2 Harmonic Losses in Solid Steel

If the rotor of the machine is constructed of solid steel, there will be eddy currents induced on the rotor surface by the higher-order space harmonics of stator current. These will produce magnetic fields and losses. This calculation assumes the rotor surface is linear and smooth and can be characterized by a conductivity and relative permeability. In this discussion we include two space harmonics (positive and negative going). In practice it may be necessary to carry four (or even more) harmonics, including both ‘belt’ and ‘zigzag’ order harmonics.

Terminal current produces magnetic field in the air-gap for each of the space harmonic orders, and each of these magnetic fields induces rotor currents of the same harmonic order.

The “magnetizing” reactances for the two harmonic orders, really the two components of the zigzag leakage, are:

kp2 Xzp = Xm (152)

![image 556](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile556.png>)

Np2k12 k2

Xzn = Xm n (153) Nn2k12

![image 557](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile557.png>)

where Np and Nn are the positive and negative going harmonic orders: For ‘belt’ harmonics these orders are 7 and 5. For ‘zigzag’ they are:

Ns + p Np = (154)

![image 558](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile558.png>)

p Ns

Nn = − p

(155) p

![image 559](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile559.png>)

Now, there will be a current on the surface of the rotor at each harmonic order, and following 65, the equivalent rotor element current is:

π R I2p = K 5 3 Nak p

(1 6)

![image 560](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile560.png>)

![image 561](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile561.png>)

![image 562](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile562.png>)

![image 563](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile563.png>)

p

π R I2n = K 1 3 N n

( 57) akn

![image 564](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile564.png>)

![image 565](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile565.png>)

![image 566](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile566.png>)

![image 567](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile567.png>)

These currents flow in response to the magnetic field in the air-gap which in turn produces an axial electric field. Viewed from the rotor this electric field is:

Ep = spωRBp (158) En = snωRBn (159)

![image 568](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile568.png>)

![image 569](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile569.png>)

![image 570](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile570.png>)

![image 571](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile571.png>)

where the slip for each of the harmonic orders is:

sp = 1 − Np(1 − s) (160) sn = 1 + Np(1 − s) (161)

and then the surface currents that flow in the surface of the rotor are: Ep

Kp = (162) Zsp E

![image 572](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile572.png>)

![image 573](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile573.png>)

![image 574](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile574.png>)

Kn = n (163) Zsn

![image 575](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile575.png>)

![image 576](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile576.png>)

![image 577](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile577.png>)

where Zsp and Zsn are the surface impedances at positive and negative harmonic slip frequencies, respectively. Assuming a linear surface, these are, approximately:

1 + j Zs = (164)

![image 578](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile578.png>)

σδ where σ is material restivity and the skin depth is

δ =

![image 579](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile579.png>)

2

(165) ωsµσ

![image 580](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile580.png>)

and ωs is the frequency of the given harmonic from the rotor surface. We can postulate that the appropriate value of µ to use is the same as that estimated in the nonlinear calculation of the space fundamental, but this requires empirical confirmation.

The voltage induced in the stator by each of these space harmonic magnetic fluxes is: 2NakplRω Vp = B N p

(166) pp

![image 581](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile581.png>)

![image 582](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile582.png>)

2NaknlRω Vn = B Nnp n

(167) Then the equivalent circuit impedance of the rotor is just:

![image 583](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile583.png>)

![image 584](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile584.png>)

Vp 3 4 Na2kp2l Zsp

Z2p = = (168) Ip 2 π NpR sp Vn 3 4 N2

![image 585](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile585.png>)

![image 586](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile586.png>)

![image 587](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile587.png>)

![image 588](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile588.png>)

![image 589](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile589.png>)

kn2l Zsn

Z2n = = a

(169) In 2 π NnR sn

![image 590](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile590.png>)

![image 591](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile591.png>)

![image 592](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile592.png>)

![image 593](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile593.png>)

![image 594](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile594.png>)

The equivalent rotor circuit elements are now:

3 4 Na2kp2l 1 R2p = (170)

![image 595](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile595.png>)

![image 596](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile596.png>)

![image 597](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile597.png>)

![image 598](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile598.png>)

- 2 π NpR σδp
- 3 4 N2 l 1


kn2

R2n = a

(171) 2 π NnR σδn

![image 599](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile599.png>)

![image 600](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile600.png>)

![image 601](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile601.png>)

![image 602](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile602.png>)

- 1

X2p = R2p (172)

- 2


![image 603](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile603.png>)

- 1

X2n = R2n (173)

- 2


![image 604](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile604.png>)

### 5.3 Stray Losses

So far in this document, we have outlined the major elements of torque production and consequently of machine performance. We have also discussed, in some cases, briefly, the major sources of loss in induction machines. Using what has been outlined in this document will give a reasonable impression of how an induction machine works. We have also discussed some of the stray load losses: those which can be (relatively) easily accounted for in an equivalent circuit description of the machine. But there are other losses which will occur and which are harder to estimate. We do not claim to do a particularly accurate job of estimating these losses, and fortunately they do not normally turn out to be very large. To be accounted for here are:

- 1. No-load losses in rotor teeth because of stator slot opening modulation of fundamental flux density,
- 2. Load losses in the rotor teeth because of stator zigzag mmf, and
- 3. No-load losses in the solid rotor body (if it exists) due to stator slot opening modulation of fundamental flux density.


Note that these losses have a somewhat different character from the other miscellaneous losses we compute. They show up as drag on the rotor, so we subtract their power from the mechanical output of the machine. The first and third of these are, of course, very closely related so we take them first.

The stator slot openings ‘modulate’ the space fundamental magnetic flux density. We may estimate a slot opening angle (relative to the slot pitch):

2πwdNs wdNs θD = =

![image 605](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile605.png>)

![image 606](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile606.png>)

2πr r Then the amplitude of the magnetic field disturbance is:

2 θD BH = Br1 sin

![image 607](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile607.png>)

![image 608](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile608.png>)

π 2

In fact, this flux disturbance is really in the form of two traveling waves, one going forward and one backward with respect to the stator at a velocity of ω/Ns. Since operating slip is relatively small,

the two variations will have just about the same frequency as viewed from the rotor, so it seems reasonable to lump them together. The frequency is:

Ns ωH = ω

![image 609](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile609.png>)

p

Now, for laminated rotors this magnetic field modulation will affect the tips of rotor teeth. We assume (perhaps arbitrarily) that the loss due to this magnetic field modulation can be estimated from ordinary steel data (as we estimated core loss above) and that only the rotor teeth, not any of the rotor body, are affected. The method to be used is straightforward and follows almost exactly what was done for core loss, with modification only of the frequency and field amplitude.

For solid steel rotors the story is only a little different. The magnetic field will produce an axial electric field:

ω Ez = R BH

![image 610](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile610.png>)

p and that, in turn, will drive a surface current

![image 611](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile611.png>)

E

Kz = z Zs

![image 612](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile612.png>)

![image 613](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile613.png>)

![image 614](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile614.png>)

![image 615](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile615.png>)

Now, what is important is the magnitude of the surface current, and since √

![image 616](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile616.png>)

|Zs| = 1 + .52Rs ≈ 1.118Rs, we can simply use rotor resistance. The nonlinear surface penetration depth is:

![image 617](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile617.png>)

![image 618](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile618.png>)

2B0 ωHσ|Kz|

δ =

![image 619](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile619.png>)

![image 620](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile620.png>)

A brief iterative substitution, re-calculating δ and then |Kz| quickly yields consistent values for δ and Rs. Then the full-voltage dissipation is:

![image 621](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile621.png>)

2 Prs = 2 Rl|K

π z|

![image 622](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile622.png>)

![image 623](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile623.png>)

σδ and an equivalent resistance is:

3 Rrs = |Va|2 Prs

![image 624](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile624.png>)

Finally, the zigzag order current harmonics in the stator will produce magnetic fields in the air gap which will drive magnetic losses in the teeth of the rotor. Note that this is a bit different from the modulation of the space fundamental produced by the stator slot openings (although the harmonic order will be the same, the spatial orientation will be different and will vary with load current). The magnetic flux in the air-gap is most easily related to the equivalent circuit voltage on the nth harmonic:

npvn Bn =

![image 625](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile625.png>)

2lRNaknω

This magnetic field variation will be substantial only for the zigzag order harmonics: the belt harmonics will be essentially shorted out by the rotor cage and those losses calculated within the equivalent circuit. The frequency seen by the rotor is that of the space harmonics, already calculated, and the loss can be estimated in the same way as core loss, although as we have pointed out it appears as a ‘drag’ on the rotor.

# 6 Induction Motor Speed Control

### 6.1 Introduction

The inherent attributes of induction machines make them very attractive for drive applications. They are rugged, economical to build and have no sliding contacts to wear. The difficulty with using induction machines in servomechanisms and variable speed drives is that they are “hard to control”, since their torque-speed relationship is complex and nonlinear. With, however, modern power electronics to serve as frequency changers and digital electronics to do the required arithmetic, induction machines are seeing increasing use in drive applications.

In this chapter we develop models for control of induction motors. The derivation is quite brief for it relies on what we have already done for synchronous machines. In this chapter, however, we will stay in “ordinary” variables, skipping the per-unit normalization.

### 6.2 Volts/Hz Control

Remembering that induction machines generally tend to operate at relatively low per unit slip, we might conclude that one way of building an adjustable speed drive would be to supply an induction motor with adjustable stator frequency. And this is, indeed, possible. One thing to remember is that flux is inversely proportional to frequency, so that to maintain constant flux one must make stator voltage proportional to frequency (hence the name “constant volts/Hz”). However, voltage supplies are always limited, so that at some frequency it is necessary to switch to constant voltage control. The analogy to DC machines is fairly direct here: below some “base” speed, the machine is controlled in constant flux (“volts/Hz”) mode, while above the base speed, flux is inversely proportional to speed. It is easy to see that the maximum torque is then inversely to the square of flux, or therefore to the square of frequency.

To get a first-order picture of how an induction machine works at adjustable speed, start with the simplified equivalent network that describes the machine, as shown in Figure 13

Ia Ra X1 X2 I2

∨ ∨ ∩∩∩∩ ∩∩∩∩

∧ ∧ ∧

![image 626](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile626.png>)

![image 627](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile627.png>)

![image 628](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile628.png>)

![image 629](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile629.png>)

![image 630](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile630.png>)

![image 631](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile631.png>)

![image 632](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile632.png>)

![image 633](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile633.png>)

![image 634](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile634.png>)

![image 635](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile635.png>)

<

X <> R2 ⊃ m <> s

![image 636](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile636.png>)

![image 637](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile637.png>)

![image 638](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile638.png>)

![image 639](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile639.png>)

Figure 13: Equivalent Circuit

Earlier in this chapter, it was shown that torque can be calculated by finding the power dissipated in the virtual resistance R2/s and dividing by electrical speed. For a three phase machine, and assuming we are dealing with RMS magnitudes:

p Te = 3

R2 s

ω|I2|2

![image 640](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile640.png>)

![image 641](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile641.png>)

where ω is the electrical frequency and p is the number of pole pairs. It is straightforward to find I2 using network techniques. As an example, Figure 14 shows a series of torque/speed curves for an induction machine operated with a wide range of input frequencies, both below and above its “base” frequency. The parameters of this machine are:

Number of Phases 3 Number of Pole Pairs 3 RMS Terminal Voltage (line-line) 230 Frequency (Hz) 60 Stator Resistance R1 .06 Ω Rotor Resistance R2 .055 Ω Stator Leakage X1 .34 Ω Rotor Leakage X2 .33 Ω Magnetizing Reactance Xm 10.6 Ω

Strategy for operating the machine is to make terminal voltage magnitude proportional to frequency for input frequencies less than the “Base Frequency”, in this case 60 Hz, and to hold voltage constant for frequencies above the “Base Frequency”.

Induction Motor Torque

250

200

150

N−m

100

50

0

0 50 100 150 200 250

Speed, RPM

Figure 14: Induction Machine Torque-Speed Curves

For high frequencies the torque production falls fairly rapidly with frequency (as it turns out, it is roughly proportional to the inverse of the square of frequency). It also falls with very low frequency because of the effects of terminal resistance. We will look at this next.

### 6.3 Idealized Model: No Stator Resistance

Ignore, for the moment, R1. An equivalent circuit is shown in Figure 15. It is fairly easy to show that, from the rotor, the combination of source, armature leakage and magnetizing branch can be replaced by its equivalent circuit, as shown in in Figure 16.

X1

X2

Ia I2

∩∩∩∩

∩∩∩∩

![image 642](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile642.png>)

![image 643](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile643.png>)

![image 644](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile644.png>)

![image 645](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile645.png>)

![image 646](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile646.png>)

![image 647](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile647.png>)

![image 648](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile648.png>)

![image 649](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile649.png>)

![image 650](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile650.png>)

⊃Xm

< < <

+ − V

> >

R2 s

![image 651](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile651.png>)

![image 652](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile652.png>)

![image 653](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile653.png>)

![image 654](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile654.png>)

![image 655](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile655.png>)

Figure 15: Idealized Circuit: Ignore Armature Resistance

X1′

X2

Ia I2

∩∩∩∩

∩∩∩∩

![image 656](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile656.png>)

![image 657](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile657.png>)

![image 658](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile658.png>)

![image 659](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile659.png>)

![image 660](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile660.png>)

![image 661](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile661.png>)

![image 662](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile662.png>)

![image 663](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile663.png>)

< < <

+ − V ′

> >

R2 s

![image 664](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile664.png>)

![image 665](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile665.png>)

![image 666](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile666.png>)

![image 667](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile667.png>)

Figure 16: Idealized Equivalent

In the circuit of Figure 16, the parameters are:

Xm

V ′

= V

![image 668](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile668.png>)

Xm + X1 X′ = Xm||X1

If the machine is operated at variable frequency ω, but the reactance is established at frequency ωB, current is:

V ′ I =

![image 669](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile669.png>)

j(X1′ + X2)ωω + R2

![image 670](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile670.png>)

![image 671](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile671.png>)

![image 672](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile672.png>)

B s

and then torque is

R 3p Te = 3 |V ′|2R2 |I2|2 2 = s s ω (X1′ + X2)2 + (Rs2)2

![image 673](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile673.png>)

![image 674](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile674.png>)

![image 675](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile675.png>)

![image 676](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile676.png>)

![image 677](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile677.png>)

Now, if we note that what counts is the absolute slip of the rotor, we might define a slip with respect to base frequency:

ωr ωr ωB ωB s = = = sB

![image 678](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile678.png>)

![image 679](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile679.png>)

![image 680](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile680.png>)

![image 681](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile681.png>)

ω ωB ω ω Then, if we assume that voltage is applied proportional to frequency:

ω 0 ωB

V ′ = V ′

![image 682](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile682.png>)

and with a little manipulation, we get:

3p |V0′|2Rs 2 Te = B

![image 683](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile683.png>)

![image 684](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile684.png>)

![image 685](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile685.png>)

ωB (X1′ + X2)2 + (Rs 2)2

![image 686](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile686.png>)

B

This would imply that torque is, if voltage is proportional to frequency, meaning constant applied flux, dependent only on absolute slip. The torque-speed curve is a constant, dependent only on the difference between synchronous and actual rotor speed.

This is fine, but eventually, the notion of “volts per Hz” runs out because at some number of Hz, there are no more volts to be had. This is generally taken to be the “base” speed for the drive. Above that speed, voltage is held constant, and torque is given by:

3p |V ′|2Rs 2 Te = B

![image 687](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile687.png>)

![image 688](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile688.png>)

![image 689](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile689.png>)

ωB (X1′ + X2)2 + (Rs 2)2

![image 690](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile690.png>)

B

The peak of this torque has a square-inverse dependence on frequency, as can be seen from Figure 17.

Induction Motor Torque

250

200

N−m

150

100

50

0

0 500 1000 1500 2000

Speed, RPM

Figure 17: Idealized Torque-Speed Curves: Zero Stator Resistance

### 6.4 Peak Torque Capability

Assuming we have a smart controller, we are interested in the actual capability of the machine. At some voltage and frequency, torque is given by:

R2 3 p |V ′ 2R2 Te = 3|I2|2 = ω s

| 1 2 ω ))2 + (R′ B 1 + Rs2)2

![image 691](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile691.png>)

![image 692](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile692.png>)

![image 693](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile693.png>)

![image 694](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile694.png>)

s ((X′ + X )( ω

![image 695](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile695.png>)

![image 696](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile696.png>)

Now, we are interested in finding the peak value of that, which is given by the value of R2s which maximizes power transfer to the virtual resistance. This is given by the matching condition:

R2

= s

![image 697](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile697.png>)

ω 1 + X2)( ))2 ωB

![image 698](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile698.png>)

R1′2 + ((X′

![image 699](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile699.png>)

Then maximum (breakdown) torque is given by:

![image 700](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile700.png>)

3ωp|V ′|2 R1′2 + ((X1′ + X2)(ωω ))2 Tmax = B

![image 701](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile701.png>)

![image 702](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile702.png>)

![image 703](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile703.png>)

![image 704](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile704.png>)

((X1′ + X2)( ω ))2 + (R1′ + R1′2 + ((X′ + ω

ωB 1 X2)(ω ))2)2

![image 705](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile705.png>)

![image 706](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile706.png>)

B

This is plotted in Figure 18. Just as a check, th is was calculated assuming R1 = 0, and the results are plotted in figure 19. This plot shows, as one would expect, a constant torque limit region to zero speed.

Breakdown Torque

300

250

200

Newton−Meters

150

100

50

0

0 20 40 60 80 100 120

Drive Frequency, Hz

Figure 18: Torque-Capability Curve For An Induction Motor

### 6.5 Field Oriented Control

One of the more useful impacts of modern power electronics and control technology has enabled us to turn induction machines into high performance servomotors. In this note we will develop a picture of how this is done. Quite obviously there are many details which we will not touch here. The objective is to emulate the performance of a DC machine, in which (as you will recall), torque is a simple function of applied current. For a machine with one field winding, this is simply:

T = GIfIa This makes control of such a machine quite easy, for once the desired torque is known it is easy to translate that torque command into a current and the motor does the rest.

Of course DC (commutator) machines are, at least in large sizes, expensive, not particularly efficient, have relatively high maintenance requirements because of the sliding brush/commutator interface, provide environmental problems because of sparking and carbon dust and are environmentally sensitive. The induction motor is simpler and more rugged. Until fairly recently the induction motor has not been widely used in servo applications because it was thought to be ”hard to control”. As we will show, it does take a little effort and even some computation to do the controls right, but this is becoming increasingly affordable.

Breakdown Torque

300

250

Newton−Meters

200

150

100

50

0 20 40 60 80 100 120

Drive Frequency, Hz

Figure 19: Idealized Torque Capability Curve: Zero Stator Resistance

### 6.6 Elementary Model:

We return to the elementary model of the induction motor. In ordinary variables, referred to the stator, the machine is described by flux-current relationships (in the d-q reference frame):

λdS λdR

λqS λqR

=

LS M idS M LR idR

M M LR

L

= S

iqS iqR

Note the machine is symmetric (there is no saliency), and since we are referred to the stator, the stator and rotor self-inductances include leakage terms:

The voltage equations are:

LS = M + LSℓ LR = M + LRℓ

dλdS vdS = − ωλqS + rSidS

![image 707](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile707.png>)

dt dλqS

vqS = + ωλdS + rSiqS

![image 708](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile708.png>)

dt dλdR

0 = − ωsλqR + rRidR

![image 709](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile709.png>)

dt dλqR

0 = + ωsλdR + rRiqR dt

![image 710](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile710.png>)

Note that both rotor and stator have “speed” voltage terms since they are both rotating with respect to the rotating coordinate system. The speed of the rotating coordinate system is w with respect to the stator. With respect to the rotor that speed is , where wm is the rotor mechanical speed. Note that this analysis does not require that the reference frame coordinate system speed w be constant.

Torque is given by:

3

Te

= p(λdSiqS − λqSidS) 2

![image 711](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile711.png>)

### 6.7 Simulation Model

As a first step in developing a simulation model, see that the inversion of the flux-current relationship is (we use the d- axis since the q- axis is identical):

LR M idS = λ

LSLR − M2 dS − λ

LSLR − M2 dR M L

![image 712](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile712.png>)

![image 713](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile713.png>)

idR = λ LSLR − M2 dS − S λdR LSLR − M2

![image 714](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile714.png>)

![image 715](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile715.png>)

Now, if we make the following definitions (the motivation for this should by now be obvious):

Xd = ω0LS Xkd = ω0LR Xad = ω0M

M2 d = ω0 LS − LR

X′

![image 716](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile716.png>)

the currents become:

ω0 Xad ω0 idS =

− Xkd Xd Xad ω0 Xd ω0 idR = ′ λdS λ

λdS ′ λdR d

![image 717](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile717.png>)

![image 718](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile718.png>)

![image 719](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile719.png>)

X′

Xkd Xd − Xd′ Xkd dR The q- axis is the same.

![image 720](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile720.png>)

![image 721](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile721.png>)

![image 722](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile722.png>)

![image 723](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile723.png>)

Torque may be, with these calculations for current, written as: 3 3 ω Te = p(λdSiqS − 0

Xad λqSidS) = − p ′ (λdSλqR 2 2 XkdXd − λqSλdR)

![image 724](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile724.png>)

![image 725](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile725.png>)

![image 726](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile726.png>)

Note that the usual problems with ordinary variables hold here: the foregoing expression was written assuming the variables are expressed as peak quantities. If RMS is used we must replace 3/2 by 3!

With these, the simulation model is quite straightforward. The state equations are: dλdS

dt − RSidS dλqS

= VdS + ωλqS

![image 727](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile727.png>)

= VqS − ωλdS dt − RSiqS

![image 728](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile728.png>)

dλdR

dt − RRidR dλqR

= ωsλqR

![image 729](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile729.png>)

= −ωsλdR − RSiqR dt

![image 730](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile730.png>)

dΩm 1

= (Te + Tm) dt J

![image 731](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile731.png>)

![image 732](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile732.png>)

where the rotor frequency (slip frequency) is: ωs = ω − pΩm

For simple simulations and constant excitaion frequency, the choice of coordinate systems is arbitrary, so we can choose something convenient. For example, we might choose to fix the coordinate system to a synchronously rotating frame, so that stator frequency ω = ω0. In this case, we could pick the stator voltage to lie on one axis or another. A common choice is Vd = 0 and Vq = V .

### 6.8 Control Model

If we are going to turn the machine into a servomotor, we will want to be a bit more sophisticated about our coordinate system. In general, the principle of field-oriented control is much like emulating the function of a DC (commutator) machine. We figure out where the flux is, then inject current to interact most directly with the flux.

As a first step, note that because the two stator flux linkages are the sum of air-gap and leakage flux,

λdS = λagd + LSℓidS λqS = λagq + LSℓiqS

This means that we can re-write torque as: Te

3

= p(λagdiqS 2 − λagqidS)

![image 733](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile733.png>)

Next, note that the rotor flux is, similarly, related to air-gap flux:

λagd = λdR − LRℓidR λagq = λqR − LRℓiqR

Torque now becomes:

3 3 Te = p(λdRiqS − λqRidS) − pLRℓ (idRiqS i

2 2 − qRidS) Now, since the rotor currents could be written as:

![image 734](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile734.png>)

![image 735](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile735.png>)

λdR M idR =

LR − idS

![image 736](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile736.png>)

![image 737](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile737.png>)

LR λqR M

iqR =

LR − iqS

![image 738](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile738.png>)

![image 739](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile739.png>)

LR

That second term can be written as:

1 idRiqS − iqRidS = (λdRiqS

LR − λqRidS) So that torque is now:

![image 740](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile740.png>)

e 3 LRℓ 3 M T = p 1 − (λdRiqS λqRidS) = p (λdRiqS λqRidS) 2 LR − 2 LR −

![image 741](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile741.png>)

![image 742](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile742.png>)

![image 743](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile743.png>)

![image 744](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile744.png>)

### 6.9 Field-Oriented Strategy:

What is done in field-oriented control is to establish a rotor flux in a known position (usually this position is the d- axis of the transformation) and then put a current on the orthogonal axis (where it will be most effective in producing torque). That is, we will attempt to set

λdR = Λ0 λqR = 0

Then torque is produced by applying quadrature-axis current: e 3 M

T = p Λ0iqS 2 LR

![image 745](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile745.png>)

![image 746](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile746.png>)

The process is almost that simple. There are a few details involved in figuring out where the quadrature axis is and how hard to drive the direct axis (magnetizing) current.

Now, suppose we can succeed in putting flux on the right axis, so that λqR = 0, then the two rotor voltage equations are:

dλdR 0 =

dt − ωsλqR + rRIdR dλqR

![image 747](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile747.png>)

0 = + ωsλdR + rRIqR

![image 748](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile748.png>)

dt Now, since the rotor currents are:

λdR M

idR = − idS LR LR λqR M

![image 749](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile749.png>)

![image 750](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile750.png>)

iqR =

LR − iqS

![image 751](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile751.png>)

![image 752](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile752.png>)

LR

The voltage expressions become, accounting for the fact that there is no rotor quadrature axis flux:

dλdR λdR M 0 = + rR idS dt LR − LR

![image 753](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile753.png>)

![image 754](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile754.png>)

![image 755](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile755.png>)

M 0 = ωsλdR − rR iqS

![image 756](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile756.png>)

LR Noting that the rotor time constant is

LR TR =

![image 757](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile757.png>)

rR

we find:

dλdR TR + λdR = MidS dt

![image 758](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile758.png>)

M iqS ωs =

![image 759](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile759.png>)

![image 760](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile760.png>)

TR λdR

The first of these two expressions describes the behavior of the direct-axis flux: as one would think, it has a simple first-order relationship with direct-axis stator current. The second expression, which describes slip as a function of quadrature axis current and direct axis flux, actually describes how fast to turn the rotating coordinate system to hold flux on the direct axis.

Now, a real machine application involves phase currents ia, ib and ic, and these must be derived from the model currents idS and iqs. This is done with, of course, a mathematical operation which uses a transformation angle θ. And that angle is derived from the rotor mechanical speed and computed slip:

θ = (pωm + ωs) dt

A generally good strategy to make this sort of system work is to measure the three phase currents and derive the direct- and quadrature-axis currents from them. A good estimate of direct-axis flux is made by running direct-axis flux through a first-order filter. The tricky operation involves dividing quadrature axis current by direct axis flux to get slip, but this is now easily done numerically (as are the trigonometric operations required for the rotating coordinate system transformation). An elmentary block diagram of a (possbly) plausible scheme for this is shown in Figure 20.

In this picture we start with commanded values of direct- and quadrature- axis currents, corresponding to flux and torque, respectively. These are translated by a rotating coordinate transformation into commanded phase currents. That transformation (simply the inverse Park’s transform) uses the angle q derived as part of the scheme. In some (cheap) implementations of this scheme the commanded currents are used rather than the measured currents to establish the flux and slip.

We have shown the commanded currents i∗a, etc. as inputs to an “Amplifier”. This might be implemented as a PWM current-source, for example, and a tight loop here results in a rather high performance servo system.

# References

- [1] P.L. Alger, “Induction Machines”, Gordon and Breach, 1969
- [2] A.E. Fitzgerals, C. Kingsley Jr., S.D. Umans, ”Electric Machinery”, Sixth Edition, McGraw Hill, 2003
- [3] D. Fink, H. W. Beaty, ”Standard Handbook for Electrical Engineers, Thirteenth Edition, McGraw-Hill, 1993


θ

λdR

|M 1+ STa|
|---|


D

| |T|
|---|---|
| | |
| | |


ωS

N÷÷D

|M TR|
|---|


N

##### ia Amp

i*

|T-1|ib*<br><br>a|
|---|---|
| | |
| |*|


o o

id*

ib

Motor Load

ic

iq*

o

ic

ωm

∫

θ

Σ

Figure 20: Field Oriented Controller

r1 x1 ∧ ∧ ∧

∨ ∨ ∩∩∩∩

![image 761](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile761.png>)

![image 762](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile762.png>)

![image 763](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile763.png>)

![image 764](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile764.png>)

![image 765](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile765.png>)

![image 766](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile766.png>)

![image 767](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile767.png>)

![image 768](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile768.png>)

![image 769](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile769.png>)

![image 770](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile770.png>)

⊃jx2c ⊃jxag < rc ⊃

⊃jx2s <>

![image 771](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile771.png>)

![image 772](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile772.png>)

![image 773](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile773.png>)

> ⊃xc ⊃ ⊃ < ⊃ <> r <

![image 774](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile774.png>)

![image 775](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile775.png>)

![image 776](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile776.png>)

![image 777](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile777.png>)

![image 778](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile778.png>)

2s > r2

![image 779](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile779.png>)

![image 780](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile780.png>)

< < c > s > s < <

![image 781](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile781.png>)

![image 782](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile782.png>)

![image 783](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile783.png>)

![image 784](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile784.png>)

![image 785](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile785.png>)

![image 786](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile786.png>)

![image 787](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile787.png>)

![image 788](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile788.png>)

![image 789](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile789.png>)

![image 790](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile790.png>)

⊃jx ⊃ ⊃ ⊃ ⊃ 2s5 ⊃jx2c5

![image 791](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile791.png>)

⊃ ⊃ ⊃ jxa5

![image 792](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile792.png>)

![image 793](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile793.png>)

![image 794](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile794.png>)

![image 795](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile795.png>)

⊃ <> r <

2s5 > r2c5

![image 796](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile796.png>)

<> s5 <> s5 < <

![image 797](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile797.png>)

![image 798](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile798.png>)

![image 799](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile799.png>)

![image 800](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile800.png>)

![image 801](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile801.png>)

![image 802](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile802.png>)

![image 803](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile803.png>)

![image 804](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile804.png>)

⊃jx2s7 ⊃ ⊃ ⊃ ⊃ ⊃jx2c7

![image 805](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile805.png>)

⊃ ⊃ ⊃jxa7

⊃ ⊃ <> r <

![image 806](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile806.png>)

![image 807](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile807.png>)

![image 808](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile808.png>)

![image 809](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile809.png>)

2s7 > r2c7 < <

![image 810](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile810.png>)

![image 811](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile811.png>)

![image 812](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile812.png>)

> s7 > s7 < <

![image 813](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile813.png>)

![image 814](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile814.png>)

![image 815](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile815.png>)

![image 816](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile816.png>)

![image 817](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile817.png>)

![image 818](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile818.png>)

⊃

⊃ ⊃ ⊃ ⊃jx2s ⊃jx2cm

m

![image 819](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile819.png>)

⊃ ⊃ ⊃ <> r <

![image 820](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile820.png>)

![image 821](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile821.png>)

⊃jxam

![image 822](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile822.png>)

![image 823](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile823.png>)

2sm > r2cm

![image 824](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile824.png>)

<> sm <> sm < <

![image 825](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile825.png>)

![image 826](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile826.png>)

![image 827](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile827.png>)

![image 828](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile828.png>)

![image 829](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile829.png>)

![image 830](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile830.png>)

![image 831](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile831.png>)

![image 832](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile832.png>)

⊃jx2sp ⊃jx2cp ⊃ xap

![image 833](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile833.png>)

⊃ ⊃ j

![image 834](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile834.png>)

![image 835](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile835.png>)

![image 836](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile836.png>)

![image 837](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile837.png>)

⊃ <<>> rs2spp <<>> rs2pcp

![image 838](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile838.png>)

![image 839](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile839.png>)

![image 840](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile840.png>)

![image 841](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile841.png>)

< <

![image 842](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile842.png>)

![image 843](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile843.png>)

![image 844](<0de9b020130c619030b631311d920070_MIT6_685F13_chapter8_images/imageFile844.png>)

Figure 21: Extended Equivalent Circuit

MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

