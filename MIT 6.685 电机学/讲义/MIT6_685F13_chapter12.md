# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines Single Phase Induction Motors, Modeling of Inductances and Resistances c 2011 James L. Kirtley Jr.

# 1 Introduction

This short note is a description of the analysis of single phase induction motors. It is intended to be read along with a description of the analysis of polyphase motors1.This will be called the ’reference document’. The style of analysis used here is described in more detail in that note and many of the elements of this analysis appear only in that other note.

The single phase machine contemplated here actually has two windings, usually referred to as the ”main” or ”run” winding and the ”auxiliary” or ”start” winding. We assume here that the two windings are geometrically in quadrature but they need not have the same number of turns or the same distribution. A cartoon view of an axial section of such a machine is shown in Figure 1. We assume the direction of rotation is counter-clockwise (in the θ direction). The two windings are labeled as A (run) and B(start). The usual strategy for making one of these motors start is to arrange the impedances of the two windings so that current flows in the start winding with a phase advance with respect to the current in the run winding.

θ

Phase A (Run)

Phase B (Aux)

Figure 1: Single Phase Motor: Geometric Cartoon

# 2 Derivation of Fields and Inductances

To get started, we find the fields produced by the stator windings and their flux linkages so as to find their self inductances. In fact we will find only the air-gap inductances as these are all that

![image 1](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile1.png>)

1For example, see ”Analytic Design Evaluation of Induction Machines”, Notes for MIT subject 6.685, Chapter 8. Available through MIT Open Courseware

are required for this explication. Of course analytical evaluation of machine operation will require evaluation of leakage inductances too.

With the geometry shown in Figure 1, radial magnetic flux density in the air-gap is: 4 Naia Nbib π Br = µ0 kwna sin npθ + kwnb sin n cos npθ

![image 2](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile2.png>)

![image 3](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile3.png>)

![image 4](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile4.png>)

![image 5](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile5.png>)

nπ 2pg 2pg 2 n odd

where Na is the number of turns in the main winding, Nb is the number of turns in the auxiliary winding, p is the number of pole pairs, g is the effective air-gap and kwna and kwnb are the winding factors for the nth harmonic fields of the two windings, respectively. Winding factors will be dealt with later.

To estimate inductance we need to compute flux linkages of the two windings. The flux linkages for the nth harmonic fields are:

0

λan = ℓ NakwnaBrn(θ)Rdθ

−πp π

![image 6](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile6.png>)

![image 7](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile7.png>)

λbn = ℓ 2p NbkwnbBrn(θ)Rdθ

−2πp

![image 8](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile8.png>)

Here, we have used the symbol ℓ to describe the axial length of the machine. To estimate winding self inductance, in which we ignore any currents that might be flowing in

the rotor, we find the nth space harmonic flux linkages to be (no surprise here):

4 N2k2 an = a wna

Rℓ

λ µ0 ia π n2p2g 4 N2

![image 9](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile9.png>)

![image 10](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile10.png>)

kwnb2 Rℓ 0 ib π n2p2g

λbn = µ b

![image 11](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile11.png>)

![image 12](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile12.png>)

Where R is radius of the air-gap. At this point we define the effective turns ratio

π Nbkwnb αn = sinn

![image 13](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile13.png>)

![image 14](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile14.png>)

2 Nakwna so that the nth harmonic inductances of the windings are: 4 N2 2

kwnaRℓ Lan µ0

= a

![image 15](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile15.png>)

![image 16](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile16.png>)

π n2p2g 4 N2

kwnb2 Rℓ

bn 0 = α2 π n2p2 n

L = µ b

Lan g

![image 17](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile17.png>)

![image 18](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile18.png>)

Note the sign of the effective turns ratio, which does not affect the self inductances but does affect the direction of rotation of the various magnetic field components. Harmonics number 3 and 7 (and one of the zigzag components) rotate in the reverse direction than would be indicated by the sequence order of currents in the stator windings.

# 3 Squirrel-Cage Model

In the single phase motor we must deal with a number of space harmonics with positive and negative phase velocities. This analytical description will deal with one such component. The squirrel cage is made up of a number (NR) of discrete conductors (’bars’), each carrying a current that will be of the form (in bar k):

ik = Re Ikejωrt Depending on the direction of the current wa ve the b ar current will be of the form:

![image 19](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile19.png>)

Ik = I0e∓j2πnpkNR

![image 20](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile20.png>)

![image 21](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile21.png>)

![image 22](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile22.png>)

As is shown in the reference document, this set of discrete currents is equivalent to a number of space harmonics of surface current:

Kz I0ej(ωrt∓npθ′) n 2πR The values of n for which Kz is non-zero are

NR

= Re

![image 23](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile23.png>)

NR n = 1 + integer ×

![image 24](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile24.png>)

p and they will produce magnetic flux across the air-gap:

NRI0 Brn = ∓jµ0

![image 25](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile25.png>)

2πnpg Electric field induced by these fields is:

![image 26](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile26.png>)

ωrR µ0NRωrR En = ± Bn = −j I np 2πgn2p2 0

![image 27](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile27.png>)

![image 28](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile28.png>)

![image 29](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile29.png>)

![image 30](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile30.png>)

![image 31](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile31.png>)

If we assume, as in the reference document, that only the smallest order terms (n = 1, n = 1 ± NpR) contribute substantially to the electric field driving current through the rotor conductor,

![image 32](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile32.png>)

E1 + En+ + En− = ZslotI0

![image 33](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile33.png>)

![image 34](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile34.png>)

![image 35](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile35.png>)

![image 36](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile36.png>)

Now we need to put this back into the form of an equivalent circuit. Note that the space fundamental field is caused by currents in the stator as well as the rotor but that the higher order space harmonic voltage components are produced only by rotor currents. To refer the rotor current back to the stator, note that, if a current IF were in the stator it would make a magnetic field:

4 NaI

kwna Br µ0

= − F

![image 37](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile37.png>)

![image 38](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile38.png>)

![image 39](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile39.png>)

π 2pg then the correct turns ratio to refer rotor current to the stator is: 4Nakwna I0 = IF NR

![image 40](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile40.png>)

![image 41](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile41.png>)

![image 42](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile42.png>)

![image 43](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile43.png>)

So now the space fundamental component of electric field seen from the rotor is: 4Nakw1a 2 µ0NakwnaR E1 = + jωr I N π g

1 1 +

R (NR + p)2 (NR − p)2 F

![image 44](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile44.png>)

![image 45](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile45.png>)

![image 46](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile46.png>)

![image 47](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile47.png>)

![image 48](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile48.png>)

![image 49](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile49.png>)

![image 50](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile50.png>)

Finally, to relate stator air-gap voltage to rotor electric field, we must do two things: first, translate electric field according to relative frequencies between rotor and stator and integrate over the length of the winding. The result is:

ω V ag = −2ℓNakw1a E1 ωr

![image 51](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile51.png>)

![image 52](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile52.png>)

![image 53](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile53.png>)

The equivalent circuit elements for the rotor are then just:

8ℓN2 R2 = a

kw21a NR Rslot

![image 54](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile54.png>)

8ℓNa2kw21a 4 µ0Na2kw21aRℓ 1 1 X2 = N ωLslot + ωπ g

+ R (NR + p)2 (NR − p)2

![image 55](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile55.png>)

![image 56](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile56.png>)

![image 57](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile57.png>)

![image 58](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile58.png>)

![image 59](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile59.png>)

Note that the slot resistance and reactance parameters may be frequency dependent and some care must be taken to compute those parameters at the right frequency. Note also that the same extension to space harmonics used for polyphase machines in the reference document will be useful here. Note, however, that the triplen harmonics will, in general, be present and important in the single phase machine, unlike three phase motors. Thus the magnetizing inductance, slot leakage and rotor resistance for the higher order harmonic terms will be of the form:

4 µ0Na2kwan2 Rℓ Lagn =

![image 60](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile60.png>)

![image 61](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile61.png>)

π n2p2g 8ℓN2 2

kwna2 4 µ0N2

1 1 +

kwnaRℓ X2,n NR ωLxlot ωπ g

= a

+ a

![image 62](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile62.png>)

![image 63](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile63.png>)

![image 64](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile64.png>)

![image 65](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile65.png>)

![image 66](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile66.png>)

(NR + np)2 (NR − np)2 8ℓN2

kwna2 NR Rslot

R2,n = a

![image 67](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile67.png>)

Note that rotor resistance must be corrected for end ring effects as described in the reference document.

# 4 Winding Factor

In the single phase machines the windings can be described as ’concentric’, or as a collection of some number of coils, all with the same axis, with different coil throws and perhaps a different number of turns. If we denote Ns(k) as the number of turns in coil k and Nc(k) as the coil throw, then the total number of turns is just the sum of all of the Ns’s and the electrical span angle for coil k is

2pπNc(k) φk =

![image 68](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile68.png>)

S

where S is the total number of slots in the stator (this assumes the slots have equal spacing, which may be a limitation here). The winding factor is then the weighted sum of the winding factors of all of the coils:

Na = Ns(k)

k

Ns(k) nφk kwna = sin

![image 69](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile69.png>)

![image 70](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile70.png>)

k Na 2

# 5 Skew

Often, rotors are skewed, in which case the rotor and stator link different fluxes. The self inductance will be what is computed in this note but the mutual inductances will be modified by the skew factor. The difference beween self and mutual inductance must be treated as leakage inductance.

If the skew from one end of the rotor to the other is, in electrical degrees, θsk, the skew factor for the nth harmonic can be shown to be:

sin(nθsk) ksn = 2

![image 71](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile71.png>)

![image 72](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile72.png>)

(nθ2sk ) The magnetizing and leakage inductance components are then:

![image 73](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile73.png>)

Xφn = ωLagnksn2 X1n = ωLagn(1 − ksn2 )

# 6 Operation: Fundamental only

Admitting that space harmonics may be important here, we outline operation considering the space fundamental only. Space harmonics can be added conveniently once the basic operation is understood.

The coordinate system shown in Figure 2 is used.

a f

## r

φ φ

b

Figure 2: Rotating Field Coordinates

If we assume that the two stator phases are noted as a and b and two equivalent rotor phases are A and B, flux linkages are:

- λa = Laia + LφiA
- λb = Lbib + αLφiB


- λA = Lφia + LAiA
- λB = αLφib + LAiB


where we have assumed that the rotor equivalent winding has the same number of turns and winding factor as the run winding of the stator.

Now this is not a convenient set to use because the interaction of the rotor makes the equivalent phases A and B difficult to use. So we will formulate a coordinate transformation. Working in complex amplitudes, we assume that the equivalent quantities in the rotor coordinates are the sum of components rotating forward and backward:

IA 1

= IB 2

![image 74](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile74.png>)

![image 75](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile75.png>)

![image 76](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile76.png>)

1 1 j −j

IF IR

![image 77](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile77.png>)

![image 78](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile78.png>)

The inverse transformation is:

IF 1 −j I

= A IR 1 j IB

![image 79](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile79.png>)

![image 80](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile80.png>)

![image 81](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile81.png>)

![image 82](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile82.png>)

Then the complex amplitudes of flux linkages are:

Lφ Lφ

- Λa = LaIa + IF + I 2 2 R

jαLφ jαLφ

- Λb = LbIb + I 2 F


![image 83](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile83.png>)

![image 84](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile84.png>)

![image 85](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile85.png>)

![image 86](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile86.png>)

![image 87](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile87.png>)

![image 88](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile88.png>)

− I 2 R

![image 89](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile89.png>)

![image 90](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile90.png>)

![image 91](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile91.png>)

![image 92](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile92.png>)

![image 93](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile93.png>)

![image 94](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile94.png>)

ΛF = LφIa − jαLφIb + LAIF ΛR =  LφIa + jαLφIb + LAIR

![image 95](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile95.png>)

![image 96](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile96.png>)

![image 97](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile97.png>)

![image 98](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile98.png>)

![image 99](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile99.png>)

![image 100](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile100.png>)

![image 101](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile101.png>)

![image 102](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile102.png>)

Voltage equations are, in the stator coordinate system:

jXφ jXφ

- V a = (jXa + Ra)Ia + I 2 F

+ I

2 R αXφ αXφ

- V b = (jXb + Rb)Ib − IF + I 2 2 R


![image 103](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile103.png>)

![image 104](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile104.png>)

![image 105](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile105.png>)

![image 106](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile106.png>)

![image 107](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile107.png>)

![image 108](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile108.png>)

![image 109](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile109.png>)

![image 110](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile110.png>)

![image 111](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile111.png>)

![image 112](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile112.png>)

![image 113](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile113.png>)

![image 114](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile114.png>)

jXφ αXφ jXA R2 0 = Ia + I

+ + I

2 2s F jXφ αXφ jXA R2

2 2 b

![image 115](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile115.png>)

![image 116](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile116.png>)

![image 117](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile117.png>)

![image 118](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile118.png>)

![image 119](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile119.png>)

![image 120](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile120.png>)

![image 121](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile121.png>)

0 = Ia − I + + 2 2 b 2 2(2 − s)

![image 122](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile122.png>)

![image 123](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile123.png>)

![image 124](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile124.png>)

![image 125](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile125.png>)

![image 126](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile126.png>)

![image 127](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile127.png>)

IR

![image 128](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile128.png>)

This set of four linear equations is readily solved for the four currents Ia, Ib, IF and IR. To find mechanical energy converted, see that air-gap power and power dissipated on the rotor are, (working in RMS):

R2 2 R2 IF| + |IR|

Pag = | 2

![image 129](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile129.png>)

![image 130](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile130.png>)

2s 2(2 − s) Pd = | F|2 2

R2 R I + |IR|2

![image 131](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile131.png>)

![image 132](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile132.png>)

2 2 Mechanical energy converted is the difference:

R2 R2 IF| (1 − s) − |IR|2 (1 − s)

Pm = | 2

![image 133](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile133.png>)

![image 134](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile134.png>)

2s 2(2 − s) and torque is

p p Tm = Pm =

R2 R2 |IF|2 − |IR|2

![image 135](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile135.png>)

![image 136](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile136.png>)

![image 137](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile137.png>)

![image 138](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile138.png>)

ω(1 − s) ω 2s 2(2 − s)

# 7 Operation With Space Harmonics

The space harmonics couple together only in the stator winding which produces the space harmonic fields in response to armature currents. They are independent of each other in the rotor, however. The coupling is reflected in an addition of all of the harmonic components in the production of voltage in the stator. Each rotating component (forward and backward at each harmonic order) will have its own voltage balance equation. Considering only one of the harmonics, which we will refer to as n, the voltage equations become:

jXφ jXφ jXφn jXφn

- V A = (jXa + Ra)Ia + I I + 2 F

+

2 R

I 2 Fn

+ I

2 Rn αXφ αXφ αnXφn αnXφn

- V B = (jXb + Rb)Ib − IF + IR − I + 2 2 2 Fn


![image 139](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile139.png>)

![image 140](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile140.png>)

![image 141](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile141.png>)

![image 142](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile142.png>)

![image 143](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile143.png>)

![image 144](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile144.png>)

![image 145](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile145.png>)

![image 146](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile146.png>)

![image 147](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile147.png>)

![image 148](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile148.png>)

I

2 Rn jXφ αXφ jXA R2

![image 149](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile149.png>)

![image 150](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile150.png>)

![image 151](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile151.png>)

![image 152](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile152.png>)

![image 153](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile153.png>)

![image 154](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile154.png>)

![image 155](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile155.png>)

![image 156](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile156.png>)

![image 157](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile157.png>)

![image 158](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile158.png>)

0 = I I + 2 a

+ b + 2 2 2s

IF jXφ αXφ

![image 159](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile159.png>)

![image 160](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile160.png>)

![image 161](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile161.png>)

![image 162](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile162.png>)

![image 163](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile163.png>)

![image 164](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile164.png>)

![image 165](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile165.png>)

jXA R2

0 = I 2 a

− I 2 b

+

+ I

2 2(2 − s) R jXφn αnXφn jXAn R2,n

![image 166](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile166.png>)

![image 167](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile167.png>)

![image 168](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile168.png>)

![image 169](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile169.png>)

![image 170](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile170.png>)

![image 171](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile171.png>)

![image 172](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile172.png>)

0 = I 2 a

+ I 2 b

+ + 2 2sn+

IFn jXφn αnXφn jXAn R2,n

![image 173](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile173.png>)

![image 174](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile174.png>)

![image 175](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile175.png>)

![image 176](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile176.png>)

![image 177](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile177.png>)

![image 178](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile178.png>)

![image 179](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile179.png>)

+ I 2 2 2sn− Rn

0 = Ia − Ib + 2

![image 180](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile180.png>)

![image 181](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile181.png>)

![image 182](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile182.png>)

![image 183](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile183.png>)

![image 184](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile184.png>)

![image 185](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile185.png>)

![image 186](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile186.png>)

Harmonic slips are the ratio between rotor frequency and stator frequency and are:

sn+ = ns − (n − 1) sn− = (n + 1) − ns

Torques from the space harmonics are estimated in the same way as for the fundamental: air-gap and dissipated power are:

R R2 F + |IRn|2

Pag = |I n|2 2

![image 187](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile187.png>)

![image 188](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile188.png>)

2sn+ 2sn− Pd = |IFn|2

R2

R2 IRn|

+ | 2

![image 189](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile189.png>)

![image 190](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile190.png>)

2 2 Inserting the definition for harmonic order slip, we find torque due to the nth harmonic is:

np Tmn = | 2

R2 2 R2 IFn| − |IRn|

![image 191](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile191.png>)

![image 192](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile192.png>)

![image 193](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile193.png>)

ω 2sn+ 2sn−

Adding harmonic terms is straightforward and though, if there are a lot of space harmonics considered, it yields a relatively large coupling matrix, the resulting linear equation set is straightforward to solve.

Generally, in a single phase motor the auxiliary circuit is connected to an external impedance (e.g. a capacitor or parallel combination of a capacitor and a resistor) and then to the same voltage source as the main winding. The resulting set of expressions is then:

jXφ jXφ jXφn jXφn V = (jXa + Ra)Ia + IF + I I

+ 2 2 Fn

+ I 2 Rn

2 R

![image 194](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile194.png>)

![image 195](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile195.png>)

![image 196](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile196.png>)

![image 197](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile197.png>)

![image 198](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile198.png>)

![image 199](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile199.png>)

![image 200](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile200.png>)

![image 201](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile201.png>)

![image 202](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile202.png>)

![image 203](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile203.png>)

αXφ αXφ αnXφn αnXφn V = (jXb + Rb + Ze)Ib − IF + I I +

− 2 2 Fn

I

2 R

2 Rn jXφ αXφ

![image 204](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile204.png>)

![image 205](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile205.png>)

![image 206](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile206.png>)

![image 207](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile207.png>)

![image 208](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile208.png>)

![image 209](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile209.png>)

![image 210](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile210.png>)

![image 211](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile211.png>)

![image 212](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile212.png>)

![image 213](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile213.png>)

jXA R2

0 = I 2 a

+ I 2 b

+

+ 2 2s

IF jXφ αXφ jXA R2

![image 214](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile214.png>)

![image 215](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile215.png>)

![image 216](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile216.png>)

![image 217](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile217.png>)

![image 218](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile218.png>)

![image 219](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile219.png>)

![image 220](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile220.png>)

0 = I 2 a

− I 2 b

+ + I

2 2(2 − s) R jXφn αnXφn jXAn R2,n

![image 221](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile221.png>)

![image 222](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile222.png>)

![image 223](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile223.png>)

![image 224](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile224.png>)

![image 225](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile225.png>)

![image 226](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile226.png>)

![image 227](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile227.png>)

0 = Ia + Ib + + 2 2 2 2sn+

IFn jXφn αnXφn 2,

![image 228](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile228.png>)

![image 229](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile229.png>)

![image 230](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile230.png>)

![image 231](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile231.png>)

![image 232](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile232.png>)

![image 233](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile233.png>)

![image 234](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile234.png>)

jXAn R n

0 = Ia − Ib +

+ I

2 2 2 2sn− Rn where Ze is the value of the external impedance element.

![image 235](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile235.png>)

![image 236](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile236.png>)

![image 237](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile237.png>)

![image 238](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile238.png>)

![image 239](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile239.png>)

![image 240](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile240.png>)

![image 241](<68c5951b80b2480b6d02bfd08d416ad6_MIT6_685F13_chapter12_images/imageFile241.png>)

MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

