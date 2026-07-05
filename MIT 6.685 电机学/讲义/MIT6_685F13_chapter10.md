# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machinery

Class Notes 10: Induction Machine Control and Simulation c 2003 James L. Kirtley Jr.

# 1 Introduction

The inherent attributes of induction machines make them very attractive for drive applications. They are rugged, economical to build and have no sliding contacts to wear. The difficulty with using induction machines in servomechanisms and variable speed drives is that they are “hard to control”, since their torque-speed relationship is complex and nonlinear. With, however, modern power electronics to serve as frequency changers and digital electronics to do the required arithmetic, induction machines are seeing increasing use in drive applications.

In this chapter we develop models for control of induction motors. The derivation is quite brief for it relies on what we have already done for synchronous machines. In this chapter, however, we will stay in “ordinary” variables, skipping the per-unit normalization.

# 2 Volts/Hz Control

Remembering that induction machines generally tend to operate at relatively low per unit slip, we might conclude that one way of building an adjustable speed drive would be to supply an induction motor with adjustable stator frequency. And this is, indeed, possible. One thing to remember is that flux is inversely proportional to frequency, so that to maintain constant flux one must make stator voltage proportional to frequency (hence the name “constant volts/Hz”). However, voltage supplies are always limited, so that at some frequency it is necessary to switch to constant voltage control. The analogy to DC machines is fairly direct here: below some “base” speed, the machine is controlled in constant flux (“volts/Hz”) mode, while above the base speed, flux is inversely proportional to speed. It is easy to see that the maximum torque varies inversely to the square of flux, or therefore to the square of frequency.

To get a first-order picture of how an induction machine works at adjustable speed, start with the simplified equivalent network that describes the machine, as shown in Figure 1

In Chapter 8 of these notes it is shown that torque can be calculated by finding the power dissipated in the virtual resistance R2/s and dividing by electrical speed. For a three phase machine, and assuming we are dealing with RMS magnitudes:

p R2 Te = 3 |I2|2

![image 1](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile1.png>)

![image 2](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile2.png>)

ω s

where ω is the electrical frequency and p is the number of pole pairs. It is straightforward to find I2 using network techniques. As an example, Figure 2 shows a series of torque/speed curves for an induction machine operated with a wide range of input frequencies, both below and above its “base” frequency. The parameters of this machine are:

X1

X2

Ra

Ia I2

∩∩∩∩

∩∩∩∩

![image 3](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile3.png>)

![image 4](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile4.png>)

∧ ∧ ∧ ∨ ∨

![image 5](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile5.png>)

![image 6](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile6.png>)

![image 7](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile7.png>)

![image 8](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile8.png>)

![image 9](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile9.png>)

![image 10](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile10.png>)

![image 11](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile11.png>)

![image 12](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile12.png>)

⊃

< < <

⊃

> >

R2 s

Xm

⊃

![image 13](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile13.png>)

⊃

![image 14](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile14.png>)

![image 15](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile15.png>)

![image 16](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile16.png>)

Figure 1: Equivalent Circuit

Number of Phases 3 Number of Pole Pairs 3 RMS Terminal Voltage (line-line) 230 Frequency (Hz) 60 Stator Resistance R1 .06 Ω Rotor Resistance R2 .055 Ω Stator Leakage X1 .34 Ω Rotor Leakage X2 .33 Ω Magnetizing Reactance Xm 10.6 Ω

A strategy for operating the machine is to make terminal voltage magnitude proportional to frequency for input frequencies less than the “Base Frequency”, in this case 60 Hz, and to hold voltage constant for frequencies above the “Base Frequency”.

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

Figure 2: Induction Machine Torque-Speed Curves For high frequencies the torque production falls fairly rapidly with frequency (as it turns out,

it is roughly proportional to the inverse of the square of frequency). It also falls with very low frequency because of the effects of terminal resistance. We will look at this next.

## 2.1 Idealized Model: No Stator Resistance

X1

X2

Ia I2

∩∩∩∩

∩∩∩∩

![image 17](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile17.png>)

![image 18](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile18.png>)

![image 19](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile19.png>)

![image 20](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile20.png>)

![image 21](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile21.png>)

![image 22](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile22.png>)

![image 23](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile23.png>)

![image 24](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile24.png>)

![image 25](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile25.png>)

⊃

< < <

⊃

+ − V

> >

R2 s

Xm

⊃

![image 26](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile26.png>)

⊃

![image 27](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile27.png>)

![image 28](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile28.png>)

![image 29](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile29.png>)

![image 30](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile30.png>)

Figure 3: Idealized Circuit: Ignore Armature Resistance

Ignore, for the moment, R1. An equivalent circuit is shown in Figure 3. It is fairly easy to show that, from the rotor, the combination of source, armature leakage and magnetizing branch can be replaced by its equivalent circuit, as shown in in Figure 4.

X 1

X2

Ia I2

∩∩∩∩

∩∩∩∩

![image 31](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile31.png>)

![image 32](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile32.png>)

![image 33](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile33.png>)

![image 34](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile34.png>)

![image 35](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile35.png>)

![image 36](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile36.png>)

![image 37](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile37.png>)

![image 38](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile38.png>)

< < <

> >

+ − V

R2 s

![image 39](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile39.png>)

![image 40](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile40.png>)

![image 41](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile41.png>)

![image 42](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile42.png>)

Figure 4: Idealized Equivalent In the circuit of Figure 4, the parameters are:

Xm

V

= V

![image 43](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile43.png>)

Xm + X1 X = Xm||X1

If the machine is operated at variable frequency ω, but the reactance is established at frequency ωB, current is:

V I =

![image 44](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile44.png>)

+ Rs2 and then torque is

j(X 1 + X2)ωω

![image 45](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile45.png>)

![image 46](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile46.png>)

![image 47](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile47.png>)

B

2R2 3p |V |2R2 Te = 3|I2| = s

![image 48](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile48.png>)

![image 49](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile49.png>)

![image 50](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile50.png>)

![image 51](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile51.png>)

s ω (X 1 + X2)2 + (Rs2)2

![image 52](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile52.png>)

Now, if we note that what counts is the absolute slip of the rotor, we might define a slip with respect to base frequency:

ωr ωr ωB ωB s = = = sB

![image 53](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile53.png>)

![image 54](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile54.png>)

![image 55](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile55.png>)

![image 56](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile56.png>)

ω ωB ω ω Then, if we assume that voltage is applied proportional to frequency:

ω

V = V

![image 57](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile57.png>)

0 ωB and with a little manipulation, we get:

3p |V0|2Rs 2 Te = B

![image 58](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile58.png>)

![image 59](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile59.png>)

![image 60](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile60.png>)

ωB (X1 + X2)2 + (RsB2)2

![image 61](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile61.png>)

This would imply that torque is, if voltage is proportional to frequency, meaning constant applied flux, dependent only on absolute slip. The torque-speed curve is a constant, dependent only on the difference between synchronous and actual rotor speed.

This is fine, but eventually, the notion of “volts per Hz” runs out because at some number of Hz, there are no more volts to be had. This is generally taken to be the “base” speed for the drive. Above that speed, voltage is held constant, and torque is given by:

3p |V |2Rs 2 Te = B

![image 62](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile62.png>)

![image 63](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile63.png>)

![image 64](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile64.png>)

ωB (X 1 + X2)2 + (Rs 2

)2 The peak of this torque has a square-inverse dependence on frequency, as can be seen from Figure 5.

![image 65](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile65.png>)

B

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

Figure 5: Idealized Torque-Speed Curves: Zero Stator Resistance

- 2.2 Peak Torque Capability

Assuming we have a smart controller, we are interested in the actual capability of the machine. At some voltage and frequency, torque is given by:

Te = 3|I2|2

R2 3 p = ω

|V |2Rs2 s ((X 1 + X2)(ωω

B

))2 + (R 1 + Rs2)2

Now, we are interested in finding the peak value of that, which is given by the value of R2s which maximizes power transfer to the virtual resistance. This is given by the matching condition:

R2 ω

= R1 2 + ((X 1 + X2)( ))2 s ωB

Then maximum (breakdown) torque is given by:

3p ω |V |2 R1 2 + ((X 1 + X2)(ωω ))2

Tmax = B ((X 1 + X2)(ωω

B

))2 + (R1 + R1 2 + ((X1 + X2)(ωω 2

B

)) )2

This is plotted in Figure 6. Just as a check, this was calculated assuming R1 = 0, and the results are plotted in figure 7. This plot shows, as one would expect, a constant torque limit region to zero speed.

![image 66](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile66.png>)

![image 67](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile67.png>)

![image 68](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile68.png>)

![image 69](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile69.png>)

![image 70](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile70.png>)

![image 71](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile71.png>)

![image 72](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile72.png>)

![image 73](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile73.png>)

![image 74](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile74.png>)

![image 75](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile75.png>)

![image 76](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile76.png>)

![image 77](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile77.png>)

![image 78](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile78.png>)

![image 79](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile79.png>)

![image 80](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile80.png>)

![image 81](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile81.png>)

0 20 40 60 80 100 120

0

50

100

150

200

250

300

Breakdown Torque

Newton−Meters

Drive Frequency, Hz

Figure 6: Torque-Capability Curve For An Induction Motor

- 3 Field Oriented Control


One of the more useful impacts of modern power electronics and control technology has enabled us to turn induction machines into high performance servomotors. In this note we will develop a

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

Figure 7: Idealized Torque Capability Curve: Zero Stator Resistance

picture of how this is done. Quite obviously there are many details which we will not touch here. The objective is to emulate the performance of a DC machine, in which (as you will recall), torque is a simple function of applied current. For a machine with one field winding, this is simply:

T = GIfIa

This makes control of such a machine quite easy, for once the desired torque is known it is easy to translate that torque command into a current and the motor does the rest.

Of course DC (commutator) machines are, at least in large sizes, expensive, not particularly efficient, have relatively high maintenance requirements because of the sliding brush/commutator interface, provide environmental problems because of sparking and carbon dust and are environmentally sensitive. The induction motor is simpler and more rugged. Until fairly recently the induction motor has not been widely used in servo applications because it was thought to be ”hard to control”. As we will show, it does take a little effort and even some computation to do the controls right, but this is becoming increasingly affordable.

## 3.1 Elementary Model:

We return to the elementary model of the induction motor. In ordinary variables, referred to the stator, the machine is described by flux-current relationships (in the d-q reference frame):

λdS L

M idS λdR M LR idR

= S

λqS λqR

L

M M LR

= S

iqS iqR

Note the machine is symmetric (there is no saliency), and since we are referred to the stator, the stator and rotor self-inductances include leakage terms:

The voltage equations are:

LS = M + LS  LR = M + LR 

dλdS vdS = − ωλqS + rSidS

![image 82](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile82.png>)

dt dλqS

vqS = + ωλdS + rSiqS

![image 83](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile83.png>)

dt dλdR

0 = − ωsλqR + rRidR

![image 84](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile84.png>)

dt dλqR

0 = + ωsλdR + rRiqR dt

![image 85](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile85.png>)

Note that both rotor and stator have “speed” voltage terms since they are both rotating with respect to the rotating coordinate system. The speed of the rotating coordinate system is w with respect to the stator. With respect to the rotor that speed is ωs = ω − ωm , where ωm is the rotor mechanical speed. Note that this analysis does not require that the reference frame coordinate system speed w be constant.

Torque is given by:

3

Te

= p(λdSiqS − λqSidS) 2

![image 86](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile86.png>)

## 3.2 Simulation Model

As a first step in developing a simulation model, see that the inversion of the flux-current relationship is (we use the d- axis since the q- axis is identical):

LR M idS = λ

− S LSLR − M2

λdR M LS

L LR − M2 dS

![image 87](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile87.png>)

![image 88](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile88.png>)

idR = λ LR − M2 dS

− λ LS LSLR − M2 dR

![image 89](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile89.png>)

![image 90](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile90.png>)

Now, if we make the following definitions (the motivation for this should by now be obvious):

Xd = ω0LS Xkd = ω0LR Xad = ω0M

M2 LS −

X d = ω0

![image 91](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile91.png>)

LR the currents become:

ω0 Xad ω0 idS =

λdS − λdR d Xk d Xd

![image 92](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile92.png>)

![image 93](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile93.png>)

![image 94](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile94.png>)

X

Xad ω0 Xd ω0 idR =

λdS − Xk d X

λdR d d Xkd

![image 95](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile95.png>)

![image 96](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile96.png>)

![image 97](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile97.png>)

![image 98](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile98.png>)

X

The q- axis is the same. Torque may be, with these calculations for current, written as:

3 3 ω0Xad Te = p(λdSiqS − λqSidS) = − p (λdSλqR − λqSλdR) 2 2 XkdXd

![image 99](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile99.png>)

![image 100](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile100.png>)

![image 101](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile101.png>)

Note that the usual problems with ordinary variables hold here: the foregoing expression was written assuming the variables are expressed as peak quantities. If RMS is used we must replace 3/2 by 3!

With these, the simulation model is quite straightforward. The state equations are: dλdS

= VdS + ωλqS − RSidS dt

![image 102](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile102.png>)

dλqS

= VqS − ωλdS − RSiqS dt

![image 103](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile103.png>)

dλdR

= ωsλqR − RRidR dt

![image 104](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile104.png>)

dλqR

= −ωsλdR − RSiqR dt

![image 105](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile105.png>)

dΩm 1

= (Te + Tm) dt J

![image 106](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile106.png>)

![image 107](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile107.png>)

where the rotor frequency (slip frequency) is: ωs = ω − pΩm

For simple simulations and constant excitaion frequency, the choice of coordinate systems is arbitrary, so we can choose something convenient. For example, we might choose to fix the coordinate system to a synchronously rotating frame, so that stator frequency ω = ω0. In this case, we could pick the stator voltage to lie on one axis or another. A common choice is Vd = 0 and Vq = V .

## 3.3 Control Model

If we are going to turn the machine into a servomotor, we will want to be a bit more sophisticated about our coordinate system. In general, the principle of field-oriented control is much like emulating the function of a DC (commutator) machine. We figure out where the flux is, then inject current to interact most directly with the flux.

As a first step, note that because the two stator flux linkages are the sum of air-gap and leakage flux,

λdS = λagd + LS idS λqS = λagq + LS iqS

This means that we can re-write torque as:

3

Te

= p(λagdiqS − λagqidS) 2

![image 108](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile108.png>)

Next, note that the rotor flux is, similarly, related to air-gap flux:

λagd = λdR − LR idR λagq = λqR − LR iqR

Torque now becomes: e 3 3 T = p(λdRiqS − λqRidS) − pLR  (idRiqS − iqRidS)

![image 109](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile109.png>)

![image 110](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile110.png>)

2 2 Now, since the rotor currents could be written as:

λdR M

idR = − idS LR LR λqR M

![image 111](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile111.png>)

![image 112](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile112.png>)

iqR = − iqS

![image 113](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile113.png>)

![image 114](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile114.png>)

LR LR That second term can be written as:

1 idRiqS − iqRidS = (λdRiqS − λqRidS) LR So that torque is now:

![image 115](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile115.png>)

3

LR  1 −

3 M

Te

= p

(λdRiqS − λqRidS) = p (λdRiqS − λqRidS) 2 LR 2 LR

![image 116](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile116.png>)

![image 117](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile117.png>)

![image 118](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile118.png>)

![image 119](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile119.png>)

## 3.4 Field-Oriented Strategy:

What is done in field-oriented control is to establish a rotor flux in a known position (usually this position is the d- axis of the transformation) and then put a current on the orthogonal axis (where it will be most effective in producing torque). That is, we will attempt to set

λdR = Λ0 λqR = 0

Then torque is produced by applying quadrature-axis current:

3 M

Te

= p Λ0iqS 2 LR

![image 120](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile120.png>)

![image 121](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile121.png>)

The process is almost that simple. There are a few details involved in figuring out where the quadrature axis is and how hard to drive the direct axis (magnetizing) current.

Now, suppose we can succeed in putting flux on the right axis, so that λqR = 0, then the two rotor voltage equations are:

dλdR 0 = − ωsλqR + rRIdR

![image 122](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile122.png>)

dt dλqR

0 = + ωsλdR + rRIqR dt

![image 123](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile123.png>)

Now, since the rotor currents are:

λdR M

idR = − idS LR LR λqR M

![image 124](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile124.png>)

![image 125](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile125.png>)

iqR = − iqS LR LR

![image 126](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile126.png>)

![image 127](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile127.png>)

The voltage expressions become, accounting for the fact that there is no rotor quadrature axis flux:

dλdR λdR M 0 = + rR − idS dt LR LR

![image 128](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile128.png>)

![image 129](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile129.png>)

![image 130](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile130.png>)

M 0 = ωsλdR − rR iqS

![image 131](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile131.png>)

LR Noting that the rotor time constant is

LR TR =

![image 132](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile132.png>)

rR we find:

dλdR TR + λdR = MidS dt

![image 133](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile133.png>)

M iqS ωs =

![image 134](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile134.png>)

![image 135](<d834469bd6c3f56c6bec451d76176156_MIT6_685F13_chapter10_images/imageFile135.png>)

TR λdR

The first of these two expressions describes the behavior of the direct-axis flux: as one would think, it has a simple first-order relationship with direct-axis stator current. The second expression, which describes slip as a function of quadrature axis current and direct axis flux, actually describes how fast to turn the rotating coordinate system to hold flux on the direct axis.

Now, a real machine application involves phase currents ia, ib and ic, and these must be derived from the model currents idS and iqs. This is done with, of course, a mathematical operation which uses a transformation angle θ. And that angle is derived from the rotor mechanical speed and computed slip:

θ = (pωm + ωs) dt

A generally good strategy to make this sort of system work is to measure the three phase currents and derive the direct- and quadrature-axis currents from them. A good estimate of direct-axis flux is made by running direct-axis flux through a first-order filter. The tricky operation involves dividing quadrature axis current by direct axis flux to get slip, but this is now easily done numerically (as are the trigonometric operations required for the rotating coordinate system transformation). An elmentary block diagram of a (possbly) plausible scheme for this is shown in Figure 8.

In this picture we start with commanded values of direct- and quadrature- axis currents, corresponding to flux and torque, respectively. These are translated by a rotating coordinate transformation into commanded phase currents. That transformation (simply the inverse Park’s transform) uses the angle q derived as part of the scheme. In some (cheap) implementations of this scheme the commanded currents are used rather than the measured currents to establish the flux and slip.

We have shown the commanded currents i∗a, etc. as inputs to an “Amplifier”. This might be implemented as a PWM current-source, for example, and a tight loop here results in a rather high performance servo system.

dR

|M 1 STa|
|---|


D

| |T|
|---|---|
| | |
| | |


S

### N D

|M TR|
|---|


N

### ia Amp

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

m

#### Figure 8: Field Oriented Controller

MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

