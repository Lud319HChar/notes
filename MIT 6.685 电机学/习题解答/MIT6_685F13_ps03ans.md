Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines

Problem Set 3 Solutions September 26, 2013

- Problem 1: This proof is a good reason to own Electric Power Principles. Figure 9.5, on Page 151, reproduced here as Figure 1 shows graphically that:

LdI sin δi = Λt sin δ then, noting that

ωΛt = V Eaf = ωMIf

Xd = ωLd Direct substitution gives:

3 p V Eaf 3 p ωΛt sin δωMIf sinδ =

![image 1](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile1.png>)

![image 2](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile2.png>)

2 ω Xd 2 ω ωLd 3 p ωLdI sinδiωMIf

=

![image 3](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile3.png>)

- 2 ω ωLd
- 3


= pMIIf sin δi

Ld I

Figure 1: Vector Diagram for Torque Theorem Proof Which was to be proven.

- Problem 2: Note there was a bug in the problem statement, so I suggested assuming that 2g = 1mm. Then, if µ0 = 1/800,000,


![image 4](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile4.png>)

![image 5](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile5.png>)

![image 6](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile6.png>)

![image 7](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile7.png>)

![image 8](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile8.png>)

![image 9](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile9.png>)

![image 10](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile10.png>)

2

# A

δ

# i

# O Λ t

δ

# M If

µ0NaA 1 1002 × 8 × 10−4 8 L = = × = = 10mH 2g 800,000 .001 800

![image 11](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile11.png>)

![image 12](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile12.png>)

![image 13](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile13.png>)

![image 14](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile14.png>)

If the core has permeability of 100µ0 (this is actually quite a small permeability), the inductance could be calculated by:

N2A µ0N2A L = 2g = µ0

![image 15](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile15.png>)

![image 16](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile16.png>)

+ 2ℓc 2g + µ 2ℓc

![image 17](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile17.png>)

![image 18](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile18.png>)

![image 19](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile19.png>)

µ0 µ

Here, I am using ℓc to be the average length of one core, which is just about 0.14 m. For µr = µ = 100, the inductance evaluates to:

![image 20](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile20.png>)

µ0

104 × 8 × 10−4 8 L = = = 2.6mH

![image 21](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile21.png>)

![image 22](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile22.png>)

800 + .28 × 8000 800 + 2240 Magnetic flux density is

NI B = 2g 2ℓ µ + c

![image 23](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile23.png>)

![image 24](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile24.png>)

![image 25](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile25.png>)

0 µ

which leads to:

B 2ℓc .28 NI = 2g + = 2 × 800,000 × .001 + = 6080

( ) ( )

![image 26](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile26.png>)

![image 27](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile27.png>)

![image 28](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile28.png>)

µ0 µr 100 Then current is I = 6080/100 = 60.8A. Note if we let µr go to a very large number,

NI = 2 × 800,000 × .001 = 1600

and I = 16A. The heating limit is fairly simple:

NI = JAc = 3 × 106 × 2 × .02 × .04 = 4,800A T

Or I = 48A. To make these equal,we need to have

2ℓc geff = 2g +

![image 29](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile29.png>)

µr to satisfy:

B

NI = µ0geff For this problem, then:

![image 30](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile30.png>)

B 4,800 geff = NI × = = 3 × 10−3

![image 31](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile31.png>)

![image 32](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile32.png>)

µ0 1,600,000 For µr = 100, this means the physical gap must be pretty small: 2ℓc 2g = geff − mur = .003 − .0028 = .0002m

![image 33](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile33.png>)

To make a 10 mH inductor, use

µ0N2A L =

![image 34](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile34.png>)

geff which means we must make

![image 35](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile35.png>)

![image 36](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile36.png>)

geffL 3 × 10−3 × .01 × 800,000

N = = = 173turns µ0A 8 × 10−4

![image 37](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile37.png>)

![image 38](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile38.png>)

and it is good to check this by substituting it back into the original expression to make sure it does, indeed evaluate to 10 mH.

- Problem 3: This problem, too, had a bug in the description. It was intended to use flux density of 1.25 T, peak. We have no good data for RMS flux density as high as 1.25 T, RMS. The core area is Ac = .006m2, so flux per turn is Φ = .0075Wb. So volts/turn is


V

= 377 × .0075 = 2.8275V, peak ≈ 2.00V, RMS N

![image 39](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile39.png>)

then we require 4,000 turns in the high voltage coil and 120 turns in the low voltage coil. Currents in the two coils will then be:

50,000 IH = = 6.25A, RMS

![image 40](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile40.png>)

8,000 50,000

IL = = 208 1/3A, RMS 240

![image 41](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile41.png>)

Since window area is Aw = .01m2, current density in the window will be: 4000 × 6.25 = 120 × 208 1/3 Jw = = 2.5 × 106A/m2

![image 42](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile42.png>)

.01

to find core reactance, we will actually try two different calculations. The first is to estimate the permeability of the core at the intended operating point. My reading of the data sheet is that at 60 Hz, magnetic field is, at B = 1.2T, H = 137A/M and at B = 1.3A/m it is H = 177A/m. A linear interpolation to B = 1.25T gives H = 157A/m. That means that core permeability is:

1.25 µc = ≈ .008H/m 157

![image 43](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile43.png>)

Note that this is just about 6,400µ0. My estimate of effective core length is illustrated in Figure 2, and amounts to:

ℓc = 2h + 2W + wWc = 400 + 200 + 200 = 800mm = .8m

then core inductance is µAN2 .008 × .006 L = = × 400027 = 6 × 10−5 × 40002 = 960H, High Side ℓc .8

![image 44](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile44.png>)

![image 45](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile45.png>)

= 6 × 10−5 × 1202 = .864H, Low Side

| |
|---|


Figure 2: Core Length Estimate

To get core loss, we look at the material data sheet and do the same sort of interpolation as we did for finding magnetic field H. Here we find that, at 60 Hz, for 1.2 T the loss density is 1.89 W/kg and for 1.3 T it is 2.73 W/kg. Averaging these we surmise that for 1.25 T, the loss density is 2.31 W/kg. Density of the core material is 7650 kg/m3. Core volume is:

Vc = ((2W + 2Wc) (h + Wc) − 2hW)D

= (.4 × .3 − 2 × .2 × .1) × .06

= (.12 − .04) × .06

= .048m3

Multiplied by the density, we find core mass is 36.72 kilograms. Then core power loss is Pc = 36.73 × 2.31 = 85watts

To check on our rough inductance calculation, we look at ’apparent power’ density for the core, which, at 60 Hz is 4.04 VA/kg and 5.66 VA/kg at 1.2 and 1.3 T, respectively, or 4.85 VA/kg at 1.25 T. The reactive part of this is:

![image 46](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile46.png>)

v

4.852 − 2.312 = 4.21VAR/kg

This gives us a reactive power drawn by the core of Qc = 36.73 × 4.26 = 156VARs

We can estimate the VARs that would be drawn by our initially estimated core inductance of 960 H, to find

80002 Qc = = 177VARs 277 × 960

![image 47](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile47.png>)

This gives us some idea of the accuracy we might expect from this sort of estimate.

- 2
- 3


Wc + W

W

Wc+

Secondary (LV)

2

Winding

Primary (HV) Winding

l

Wc W

Figure 3: Winding Length Estimate

Leakage Calculation: Start from the formula we derived in class:

D w1 + w2 Lℓ = µ0 + ws N2 h 3

( )

![image 48](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile48.png>)

![image 49](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile49.png>)

where w1 and w2are the ’width’s of the windings, D is core length, h is window height and N is number of turns. Since we must account for two windows, it is convenient to just multiply D by two. Here, I will be lazy and ignore the insulation and space between windings. The permeance is:

2D w1 + w2 .12 .1 P = µ0 = µ0 ≈ 2.5132 × 10−9 h 3 .2 3

![image 50](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile50.png>)

![image 51](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile51.png>)

![image 52](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile52.png>)

![image 53](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile53.png>)

Then, leakage inductance seen from the high side is Lℓ = P × 40002 ≈ 40.2mH and from the low side it is Lℓ = P × 1202 ≈ 36µH. As a check, these amount to 15.15Ω from the high side and 13.6mΩ from the low side. That is about 1.18% using the rating of the transformer (8 kV/240V and 50 kVA).

To get winding loss, we must first made an estimate of the length of the wires in the windings. Figure 3 shows how we might make an estimate of this length. We assume semicircular end turns. While it makes no substantive difference, we assume the low voltage winding is the ’inner’ winding and the high voltage winding is the ’outer’ winding. The two winding average lengths are:

W ℓs = 2D + π Wc + = .59m

( )

![image 54](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile54.png>)

- 2

( )

- 3W


ℓp = 2D + π Wc + = .90m 2

![image 55](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile55.png>)

Yet another bug in the problem statement was the omission of a ’space factor’ for the winding itself. We will her assume a space factor of λa = 0.5. If the windings occupy half of the window with a .5 mm insulation space around, the area occupied by winding is

Aw = (50 − 1) ((200 − 1) = .49 ∗ .199 = .09751m2

Winding resistance will be R = AℓN2 , so that:

![image 56](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile56.png>)

w λaσ Rp = .09751.×9×.54000×5.812 ×107 = 5.08Ω Rs = .09751 .×59.5××1205.812 ×107 = 3mΩ

![image 57](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile57.png>)

![image 58](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile58.png>)

Referred to the primary side, the secondary resistance is:

4000

)2 = 3.33Ω 120

Rsp = .003 × (

![image 59](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile59.png>)

Then winding dissipation at rated operation is Pd = 6.252 × (5.08 + 3.33) = 329watts Nominal efficiency at rated conditions would then be: 50,000 η = ≈ .992 50,000 + 329 + 85

![image 60](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile60.png>)

- Problem 4: The situation is shown in Figure 4. Magnetic flux density is in the zˆ direction and currents are confined to the xˆ direction. The sheet has thickness h.


## h

## y

## x B

|0| |
|---|---|
| | |


Figure 4: Loss Model and Coordinate System

Magnetic flux density is √ √ jωt

![image 61](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile61.png>)

![image 62](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile62.png>)

Bz = 2B0 cos ωt = ℜ 2B0e Electric field is found using Faraday’s Law:

∂Ex

= −jωBz ∂y

![image 63](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile63.png>)

and if that is uniform:

Ex == jωBzy Loss density is

- 1

Pd = σ|Ex|2 = ω2B02 y2σ

- 2


![image 64](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile64.png>)

Average loss density is:

2 h2 ω2B02h2σ < Pd >= ω2B2σy2dy =

![image 65](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile65.png>)

![image 66](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile66.png>)

![image 67](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile67.png>)

h 0 0 12 This is, for half millimeter this material:

3772 × 12 × .00052 × 3 × 106

≈ 8883W/m3 12

![image 68](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile68.png>)

and if material density is 7,200 kg/m3, < Pd >= 1.2337W/kg Now, if the 1/2 mm steel is stacked with 1/20 mm separators, the stacking density is

.5 1 λs = =

![image 69](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile69.png>)

![image 70](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile70.png>)

.55 1.1 Flux density in the material is 1.1 T, and power density is:

< Pd >= 1.12 × 1.2337 ≈ 1.4928W/kg

To investigate loss vs. sheet thickness, note that flux density is: h + hf B = B0 h And our simple model is, if hysteresis loss is also proportional to flux density squared:

![image 71](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile71.png>)

( )2 ( )2 h h + hf Pd = Pe0 + Ph0

![image 72](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile72.png>)

![image 73](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile73.png>)

hB h

To find the minimum of this, we need to set the partial derivative of it with respect to h to zero:

∂Pd h + hf h + hf (h + ff)2 0 = = 2Pe0 + 2Ph0 − 2Ph0

![image 74](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile74.png>)

![image 75](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile75.png>)

![image 76](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile76.png>)

![image 77](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile77.png>)

∂h h2 B h2 h3 Clearing the common factor 2(h + hf),

1 1 h + hf 0 = Pe0 + Ph0 − Ph0

![image 78](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile78.png>)

![image 79](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile79.png>)

![image 80](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile80.png>)

h B2 h2 h3 Then, removing a common term, we are left with:

1 hf Pe0 = Ph0

![image 81](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile81.png>)

![image 82](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile82.png>)

h2 B h3 which leaves us with:

Ph0 h3 = hfh2

Pe0 B This evaluates to h ≈ 3.03 × 10−4m = .303mm The actual losses have been evaluated for this situation and the results are shown in Figure 5

![image 83](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile83.png>)

Problem Set 3, Problem 2 4.9

4.8

4.7

4.6

W/kg

4.5

4.4

4.3

4.2

0.2 0.25 0.3 0.35 0.4 0.45 0.5 Thickness, mm

Figure 5: Loss as a function of sheet thickness

- Problem 5 Armature current rating is:


V A 109 Ia = = ≈ 22,205A, RMS

![image 84](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile84.png>)

![image 85](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile85.png>)

3Vph 3 × 15,011 Since, in RMS,

ωMIfnl √2 Mutual inductance is: √ √

Eaf =

![image 86](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile86.png>)

![image 87](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile87.png>)

![image 88](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile88.png>)

![image 89](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile89.png>)

2Eaf

2 × 15011

M =

≈ 22.5mH ωIfnl 377 × 2501

=

![image 90](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile90.png>)

![image 91](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile91.png>)

To find synchronous inductance, note that:

ωMIfsi ωLdIa = √2

![image 92](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile92.png>)

![image 93](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile93.png>)

So that:

M Ifsi 22.5 5003 Ld = √ = √ ≈ 2.585mH

![image 94](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile94.png>)

![image 95](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile95.png>)

![image 96](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile96.png>)

![image 97](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile97.png>)

![image 98](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile98.png>)

![image 99](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile99.png>)

2 Ia 2 22,205 Idiot Check: Since ’base impedance is:

15,011 ZB = = .676Ω

![image 100](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile100.png>)

22,205 Per-Unit impedance should be:

Xd 377 × .003585 AFSI xd = = = 2.0 =

![image 101](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile101.png>)

![image 102](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile102.png>)

![image 103](<ea3f819d15ad9cf3dd35fa60f4bda00b_MIT6_685F13_ps03ans_images/imageFile103.png>)

ZB .676 AFNL as expected.

% 6.685 2011 Problem Set 3, Problem 2

% base case om = 2*pi*60; sig = 3e6; rho = 7200; h_b = .0005; h_f = .00005;

P_eb = om^2*h_b^2*sig/(12*rho); P_hb = 2.75;

h_opt = ((P_hb/P_eb)*h_f*h_b^2)^(1/3);

fprintf(’Base eddy current dissipation = %g W/kg\n’, P_eb) fprintf(’Base hysteresis dissipation = %g W/kg\n’, P_hb) fprintf(’Optimal Thickness = %g mm\n’, 1000*h_opt)

% now look at dissipation vs. thickness

h = 4*h_f:.1*h_f:h_b;

B = (h+h_f) ./ h;

P = (P_eb .* (h ./ h_b) .^2 + P_hb) .* B .^2;

figure(1) plot(1000.*h, P) title(’Problem Set 3, Problem 4’) ylabel(’W/kg’) xlabel(’Thickness, mm’)

MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

