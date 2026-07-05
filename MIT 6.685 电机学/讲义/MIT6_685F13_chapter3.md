# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines

Class Notes 3: Eddy Currents, Surface Impedances and Loss Mechanisms

c 2005 James L. Kirtley Jr.

# 1 Introduction

Losses in electric machines arise from conduction and magnetic hysteresis. Conduction losses are attributed to straightforward transport conduction and to eddy currents. Transport losses are relatively easy to calculate so we will not pay them much attention. Eddy currents are more interesting and result in frequency dependent conduction losses in machines.

Eddy currents in linear materials can often be handled rigorously, but eddy currents in saturating material are more difficult and are often handled in a heuristic fashion. We present here both analytical and semi-emiprical ways of dealing with such losses.

We start with surface impedance: the ratio of electric field to surface current. This is important not just in calculating machine losses, but also in describing how some machines operate.

# 2 Surface Impedance of Uniform Conductors

The objective of this section is to describe the calculation of the surface impedance presented by a layer of conductive material. Two problems are considered here. The first considers a layer of linear material backed up by an infinitely permeable surface. This is approximately the situation presented by, for example, surface mounted permanent magnets and is probably a decent approximation to the conduction mechanism that would be responsible for loss due to asynchronous harmonics in these machines. It is also appropriate for use in estimating losses in solid rotor induction machines and in the poles of turbogenerators. The second problem, which we do not work here but simply present the previously worked solution, concerns saturating ferromagnetic material.

## 2.1 Linear Case

The situation and coordinate system are shown in Figure 1. The conductive layer is of thicknes T and has conductivity σ and permeability µ0. To keep the mathematical expressions within bounds, we assume rectilinear geometry. This assumption will present errors which are small to the extent that curvature of the problem is small compared with the wavenumbers encountered. We presume that the situation is excited, as it would be in an electric machine, by a current sheet of the form Kz = Re Kej(ωt−kx)

![image 1](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile1.png>)

In the conducting material, we must satisfy the diffusion equation:

![image 2](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile2.png>)

∂H H = µ0σ

∇2

![image 3](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile3.png>)

![image 4](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile4.png>)

∂t

### Conductive Region

### H

### K z

### x

### y

| |
|---|
| |


### x

### Permeable Surface

Figure 1: Axial View of Magnetic Field Problem

In view of the boundary condition at the back surface of the material, taking that point to be y = 0, a general solution for the magnetic field in the material is:

- Hx = Re Asinhαyej(ωt−kx)
- Hy = Re


k j Acosh αyej(ωt−kx)

![image 5](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile5.png>)

α where the coefficient α satisfies:

α2 = jωµ0σ + k2 and note that the coefficients above are chosen so that H has no divergence.

![image 6](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile6.png>)

Note that if k is small (that is, if the wavelength of the excitation is large), this spatial coefficient α becomes

1 + j α =

![image 7](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile7.png>)

δ where the skin depth is:

![image 8](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile8.png>)

2 ωµ0σ Faraday’s law:

δ =

![image 9](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile9.png>)

![image 10](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile10.png>)

∂B ∇ × E = − ∂t

![image 11](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile11.png>)

![image 12](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile12.png>)

gives:

ω Ez = −µ0 H

k y Now: the “surface current” is just

![image 13](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile13.png>)

![image 14](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile14.png>)

![image 15](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile15.png>)

Ks = −Hx so that the equivalent surface impedance is:

![image 16](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile16.png>)

![image 17](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile17.png>)

E Z = z

ω

= jµ coth αT −Hx 0 α

![image 18](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile18.png>)

![image 19](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile19.png>)

![image 20](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile20.png>)

![image 21](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile21.png>)

![image 22](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile22.png>)

A pair of limits are interesting here. Assuming that the wavelength is long so that k is negligible, then if αT is small (i.e. thin material),

ω 1 Z → jµ0 =

![image 23](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile23.png>)

![image 24](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile24.png>)

α2T σT

![image 25](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile25.png>)

On the other hand as αT → ∞,

1 + j Z → σδ

![image 26](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile26.png>)

![image 27](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile27.png>)

Next it is necessary to transfer this surface impedance across the air-gap of a machine. So, assume a new coordinate system in which the surface of impedance Zs is located at y = 0, and we wish to determine the impedance Z = −Ez/Hx at y = g.

![image 28](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile28.png>)

![image 29](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile29.png>)

![image 30](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile30.png>)

![image 31](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile31.png>)

In the gap there is no current, so magnetic field can be expressed as the gradient of a scalar potential which obeys Laplace’s equation:

![image 32](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile32.png>)

H = −∇ψ and

∇2ψ = 0 Ignoring a common factor of ej(ωt−kx), we can express H in the gap as:

![image 33](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile33.png>)

Hx = jk ψ+eky + ψ−e−ky H y = −k ψ+eky − ψ−e−ky

![image 34](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile34.png>)

![image 35](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile35.png>)

![image 36](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile36.png>)

![image 37](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile37.png>)

![image 38](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile38.png>)

![image 39](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile39.png>)

At the surface of the rotor,

Ez = −HxZs or

![image 40](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile40.png>)

![image 41](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile41.png>)

![image 42](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile42.png>)

−ωµ0 ψ+ − ψ− = jkZs ψ+ + ψ− and then, at the surface of the stator ,

![image 43](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile43.png>)

![image 44](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile44.png>)

![image 45](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile45.png>)

![image 46](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile46.png>)

![image 47](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile47.png>)

Ez ω ψ kg kg Z = − =

− ψ−e− jµ

+ e 0

![image 48](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile48.png>)

![image 49](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile49.png>)

![image 50](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile50.png>)

![image 51](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile51.png>)

![image 52](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile52.png>)

![image 53](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile53.png>)

x ψ+ekg + ψ−e−kg A bit of manipulation is required to obtain:

H k

![image 54](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile54.png>)

![image 55](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile55.png>)

![image 56](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile56.png>)

![image 57](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile57.png>)

ω ekg (ωµ0 jkZ ) e−kg (ωµ0 + jkZ ) Z = jµ0 − s − s

![image 58](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile58.png>)

![image 59](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile59.png>)

![image 60](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile60.png>)

![image 61](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile61.png>)

k ekg (ωµ0 − jkZs) + e−kg (ωµ0 + jkZs) It is useful to note that, in the limit of Zs → ∞, this expression approaches the gap impedance

![image 62](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile62.png>)

![image 63](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile63.png>)

![image 64](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile64.png>)

![image 65](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile65.png>)

ωµ0 Zg = j

![image 66](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile66.png>)

k2g and, if the gap is small enough that kg → 0,

![image 67](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile67.png>)

Z → Zg||Zs

![image 68](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile68.png>)

![image 69](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile69.png>)

![image 70](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile70.png>)

# 3 Iron

Electric machines employ ferromagnetic materials to carry magnetic flux from and to appropriate places within the machine. Such materials have properties which are interesting, useful and problematical, and the designers of electric machines must deal with this stuff. The purpose of this note is to introduce the most salient properties of the kinds of magnetic materials used in electric machines.

We will be concerned here with materials which exhibit magnetization: flux density is something other than B = µ0H. Generally, we will speak of hard and soft magnetic materials. Hard materials are those in which the magnetization tends to be permanent, while soft materials are used in magnetic circuits of electric machines and transformers. Since they are related we will find ourselves talking about them either at the same time or in close proximity, even though their uses are widely disparite.

## 3.1 Magnetization:

It is possible to relate, in all materials, magnetic flux density to magnetic field intensity with a consitutive relationship of the form:

B = µ0 H + M

where magnetic field intensity H and magnetization M are the two important properties. Now, in linear magnetic material magnetization is a simple linear function of magnetic field:

M = χmH so that the flux density is also a linear function:

B = µ0 (1 + χm) H

Note that in the most general case the magnetic susceptibility χm might be a tensor, leading to flux density being non-colinear with magnetic field intensity. But such a relationship would still be linear. Generally this sort of complexity does not have a major effect on electric machines.

## 3.2 Saturation and Hysteresis

In useful magnetic materials this nice relationship is not correct and we need to take a more general view. We will not deal with the microscopic picture here, except to note that the magnetization is due to the alignment of groups of magnetic dipoles, the groups often called domaines. There are only so many magnetic dipoles available in any given material, so that once the flux density is high enough the material is said to saturate, and the relationship between magnetic flux density and magnetic field intensity is nonlinear.

Shown in Figure 2, for example, is a “saturation curve” for a magnetic sheet steel that is sometimes used in electric machinery. Note the magnetic field intensity is on a logarithmic scale. If this were plotted on linear coordinates the saturation would appear to be quite abrupt.

At this point it is appropriate to note that the units used in magnetic field analysis are not always the same nor even consistent. In almost all systems the unit of flux is the weber (Wb),

![image 71](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile71.png>)

#### Figure 2: Saturation Curve: Commercial M-19 Silicon Iron

Flux Density

Remanent Flux Density Br

Saturation Flux Density Bs

Magnetic Coercive Field Field Hc

Saturation Field Hs

Figure 3: Hysteresis Curve Nomenclature

which is the same as a volt-second. In SI the unit of flux density is the tesla (T), but many people refer to the gauss (G), which has its origin in CGS. 10,000 G = 1 T. Now it gets worse, because there is an English system measure of flux density generally called kilo-lines per square inch. This is because in the English system the unit of flux is the line. 108 lines is equal to a weber. Thus a Tesla is 64.5 kilolines per square inch.

The SI and CGS units of flux density are easy to reconcile, but the units of magnetic field are a bit harder. In SI we generally measure H in amperes/meter (or ampere-turns per meter). Often, however, you will see magnetic field represented as Oersteds (Oe). One Oe is the same as the magnetic field required to produce one gauss in free space. So 79.577 A/m is one Oe.

In most useful magnetic materials the magnetic domaines tend to be somewhat “sticky”, and a more-than-incremental magnetic field is required to get them to move. This leads to the property called “hysteresis”, both useful and problematical in many magnetic systems.

Hysteresis loops take many forms; a generalized picture of one is shown in Figure 3. Salient features of the hysteresis curve are the remanent magnetization Br and the coercive field Hc. Note that the actual loop that will be traced out is a function of field amplitude and history. Thus there are many other “minor loops” that might be traced out by the B-H characteristic of a piece of material, depending on just what the fields and fluxes have done and are doing.

Hysteresis is important for two reasons. First, it represents the mechanism for “trapping” magnetic flux in a piece of material to form a permanent magnet. We will have more to say about that anon. Second, hysteresis is a loss mechanism. To show this, consider some arbitrary chunk of material for which we can characterize an MMF and a flux:

F = NI = H · dℓ

V N

B · d A

Φ =

dt =

![image 72](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile72.png>)

Area

Energy input to the chunk of material over some period of time is

w = V Id t = FdΦ = H · dℓ dB

· dA dt

t

Now, imagine carrying out the second (double) integral over a continuous set of surfaces which are perpendicular to the magnetic field H. (This IS possible!). The energy becomes:

w =

t

H · dBdvol dt

and, done over a complete cycle of some input waveform, that is:

w = Wmdvol

vol Wm = H

· dB

t

That last expression simply expresses the area of the hysteresis loop for the particular cycle. Generally, for most electric machine applications we will use magnetic material characterized as “soft”, having as narrow a hysteresis loop (and therefore as low a hysteretic loss) as possible. At the other end of the spectrum are “hard” magnetic materials which are used to make permanent magnets. The terminology comes from steel, in which soft, annealed steel material tends to have narrow loops and hardened steel tends to have wider loops. However permanent magnet technology has advanced to the point where the coercive forces possible in even cheap ceramic magnets far exceed those of the hardest steels.

## 3.3 Conduction, Eddy Currents and Laminations:

Steel, being a metal, is an electrical conductor. Thus when time varying magnetic fields pass through it they cause eddy currents to flow, and of course those produce dissipation. In fact, for almost all applications involving “soft” iron, eddy currents are the dominant source of loss. To reduce the eddy current loss, magnetic circuits of transformers and electric machines are almost invariably laminated, or made up of relatively thin sheets of steel. To further reduce losses the steel is alloyed with elements (often silicon) which poison the electrical conductivity.

There are several approaches to estimating the loss due to eddy currents in steel sheets and in the surface of solid iron, and it is worthwhile to look at a few of them. It should be noted that this is a “hard” problem, since the behavior of the material itself is difficult to characterize.

## 3.4 Complete Penetration Case

Consider the problem of a stack of laminations. In particular, consider one sheet in the stack represented in Figure 4. It has thickness t and conductivity σ. Assume that the “skin depth” is much greater than the sheet thickness so that magnetic field penetrates the sheet completely. Further, assume that the applied magnetic flux density is parallel to the surface of the sheets:

B = izRe

√

2B0ejωt

![image 73](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile73.png>)

y

t

x z

Figure 4: Lamination Section for Loss Calculation

Now we can use Faraday’s law to determine the electric field and therefore current density in the sheet. If the problem is uniform in the x- and z- directions,

∂Ex

= ∂y −jω0B0

![image 74](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile74.png>)

![image 75](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile75.png>)

Note also that, unless there is some net transport current in the x- direction, E must be antisymmetric about the center of the sheet. Thus if we take the origin of y to be in the center, electric field and current are:

Ex = −jωB0y Jx = −jωB0σy

![image 76](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile76.png>)

![image 77](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile77.png>)

Local power dissipated is

2 P(y) ω2B2

= 0σy2 = | |

J

![image 78](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile78.png>)

σ To find average power dissipated we integrate over the thickness of the lamination:

2 t < P >=

t

2 2 2 1

![image 79](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile79.png>)

![image 80](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile80.png>)

y2dy = ω2B2 0 0 12 0

P(y)dy = ω2B2 t 0

t2σ

σ t

![image 81](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile81.png>)

![image 82](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile82.png>)

![image 83](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile83.png>)

Pay attention to the orders of the various terms here: power is proportional to the square of flux density and to the square of frequency. It is also proportional to the square of the lamination thickness (this is average volume power dissipation).

As an aside, consider a simple magnetic circuit made of this material, with some length ℓ and area A, so that volume of material is ℓA. Flux lined by a coil of N turns would be:

Λ = NΦ = NAB0 and voltage is of course just V = jwL. Total power dissipated in this core would be:

1 2 Pc = Aℓ ω2B2

- 1 0

t2

V σ =

- 2 Rc


![image 84](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile84.png>)

![image 85](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile85.png>)

where the equivalent core resistance is now

A 12N2 Rc =

![image 86](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile86.png>)

![image 87](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile87.png>)

ℓ σt2

B

B0

H

Figure 5: Idealized Saturating Characteristic

## 3.5 Eddy Currents in Saturating Iron

The same geometry holds for this pattern, although we consider only the one-dimensional problem (k → 0). The problem was worked by McLean and his graduate student Agarwal [2] [1]. They assumed that the magnetic field at the surface of the flat slab of material was sinusoidal in time and of high enough amplitude to saturate the material. This is true if the material has high permeability and the magnetic field is strong. What happens is that the impressed magnetic field saturates a region of material near the surface, leading to a magnetic flux density parallel to the surface. The depth of the region affected changes with time, and there is a separating surface (in the flat problem this is a plane) that moves away from the top surface in response to the change in the magnetic field. An electric field is developed to move the surface, and that magnetic field drives eddy currents in the material.

Assume that the material has a perfectly rectangular magnetization curve as shown in Figure 5, so that flux density in the x- direction is:

Bx = B0sign(Hx) The flux per unit width (in the z- direction) is:

Φ =

−∞

Bxdy 0

and Faraday’s law becomes:

∂Φ Ez =

![image 88](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile88.png>)

∂t while Ampere’s law in conjunction with Ohm’s law is:

∂Hx

= σEz ∂y

![image 89](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile89.png>)

Now, McLean suggested a solution to this set in which there is a “separating surface” at depth ζ below the surface, as shown in Figure 6 . At any given time:

y Hx = Hs(t) 1 +

![image 90](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile90.png>)

ζ Hs

Jz = σEz =

![image 91](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile91.png>)

ζ

y

x

| | |Bs|
|---|---|---|
| |B<br><br>s| |


Separating Surface

Penetration Depth

Figure 6: Separating Surface and Penetration Depth

That is, in the region between the separating surface and the top of the material, electric field Ez is uniform and magnetic field Hx is a linear function of depth, falling from its impressed value at the surface to zero at the separating surface. Now: electric field is produced by the rate of change of flux which is:

∂Φ ∂ζ Ez = = 2Bx

![image 92](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile92.png>)

![image 93](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile93.png>)

∂t ∂t Eliminating E, we have:

∂ζ Hs 2ζ =

![image 94](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile94.png>)

![image 95](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile95.png>)

∂t σBx and then, if the impressed magnetic field is sinusoidal, this becomes:

dζ2 H0

dt σB0| | This is easy to solve, assuming that ζ = 0 at t = 0,

= sin ωt

![image 96](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile96.png>)

![image 97](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile97.png>)

ζ =

![image 98](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile98.png>)

2H0 ωt sin

![image 99](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile99.png>)

![image 100](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile100.png>)

ωσB0 2

Now: the surface always moves in the downward direction (as we have drawn it), so at each half cycle a new surface is created: the old one just stops moving at a maximum position, or penetration depth:

![image 101](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile101.png>)

2H0 ωσB0 This penetration depth is analogous to the “skin depth” of the linear theory. However, it is an absolute penetration depth.

δ =

![image 102](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile102.png>)

The resulting electric field is:

2H0 ωt Ez = cos 0 < ωt < π σδ 2

![image 103](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile103.png>)

![image 104](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile104.png>)

This may be Fourier analyzed: noting that if the impressed magnetic field is sinusoidal, only the time fundamental component of electric field is important, leading to:

8 H0 Ez = (cos ωt + 2sinωt + ...) 3π σδ

![image 105](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile105.png>)

![image 106](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile106.png>)

Complex surface impedance is the ratio between the complex amplitude of electric and magnetic field, which becomes:

E Zs = z

8 1

= (2 + j) Hx 3π σδ

![image 107](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile107.png>)

![image 108](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile108.png>)

![image 109](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile109.png>)

![image 110](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile110.png>)

![image 111](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile111.png>)

![image 112](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile112.png>)

Thus, in practical applications, we can handle this surface much as we handle linear conductive surfaces, by establishing a skin depth and assuming that current flows within that skin depth of the surface. The resistance is modified by the factor of 316π and the “power factor” of this surface is about 89 % (as opposed to a linear surface where the “power factor” is about 71 %.

![image 113](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile113.png>)

Agarwal suggests using a value for B0 of about 75 % of the saturation flux density of the steel.

# 4 Semi-Empirical Method of Handling Iron Loss

Neither of the models described so far are fully satisfactory in describing the behavior of laminated iron, because losses are a combination of eddy current and hysteresis losses. The rather simple model employed for eddy currents is precise because of its assumption of abrupt saturation. The hysteresis model, while precise, would require an empirical determination of the size of the hysteresis loops anyway. So we must often resort to empirical loss data. Manufacturers of lamination steel sheets will publish data, usually in the form of curves, for many of their products. Here are a few ways of looking at the data.

A low frequency flux density vs. magnetic field (“saturation”) curve was shown in Figure 2. Included with that was a measure of the incremental permeability

dB

µ′

=

![image 114](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile114.png>)

dH

In some machine applications either the “total” inductance (ratio of flux to MMF) or “incremental” inductance (slope of the flux to MMF curve) is required. In the limit of low frequency these numbers may be useful.

For designing electric machines, however, a second way of looking at steel may be more useful. This is to measure the real and reactive power as a function of magnetic flux density and (sometimes) frequency. In principal, this data is immediately useful. In any well-designed electric machine the flux density in the core is distributed fairly uniformly and is not strongly affected by eddy currents, etc. in the core. Under such circumstances one can determine the flux density in each part of the core. With that information one can go to the published empirical data for real and reactive power and determine core loss and reactive power requirements.

Figure 7 shows core loss and “apparent” power per unit mass as a function of (RMS) induction for 29 gage, fully processed M-19 steel. The two left-hand curves are the ones we will find most useful. “P” denotes real power while “Pa” denotes “apparent power”. The use of this data is quite straightforward. If the flux density in a machine is estimated for each part of the machine and the mass of steel calculated, then with the help of this chart a total core loss and apparent power can be estimated. Then the effect of the core may be approximated with a pair of elements in parallel with the terminals, with:

q V 2 Rc = | |

![image 115](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile115.png>)

P q

Xc = |V |2 Q

![image 116](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile116.png>)

![image 117](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile117.png>)

#### Figure 7: Real and Apparent Loss: M19, Fully Processed, 29 Ga

Loss,W/Lb

##### M-19, 29 Ga, Fully Processed

100

| | | | | | | | | | | | | | | | | | | | | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | | | | | | | | | | | |


|0.1 T 0.3 T 0.5 T<br><br>0.7 T<br><br>1.0 T<br><br><br>Flux Density|
|---|


10

F

- 0.1
- 1


0.01

10 100 1000 10000

Frequency, Hz

Figure 8: Steel Sheet Core Loss Fit vs. Flux Density and Frequency

![image 118](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile118.png>)

Q = Pa2 − P2

Where q is the number of machine phases and V is phase voltage. Note that this picture is, strictly speaking, only valid for the voltage and frequency for which the flux density was calculated. But it will be approximately true for small excursions in either voltage or frequency and therefore useful for estimating voltage drop due to exciting current and such matters. In design program applications these parameters can be re-calculated repeatedly if necessary.

“Looking up” this data is a bit awkward for design studies, so it is often convenient to do a “curve fit” to the published data. There are a large number of possible ways of doing this. One method that has been found to work reasonably well for silicon iron is an “exponential fit”:

B ǫ P ≈ P0

B f f0

![image 119](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile119.png>)

![image 120](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile120.png>)

B0

ǫF

This fit is appropriate if the data appears on a log-log plot to lie in approximately straight lines. Figure 8 shows such a fit for the same steel sheet as the other figures.

For “apparent power” the same sort of method can be used. It appears, however, that the simple exponential fit which works well for real power is inadequate, at least if relatively high inductions are to be used. This is because, as the steel saturates, the reactive component of exciting current rises rapidly. I have had some success with a “double exponential” fit:

VA ≈ VA0

B ǫ0 B ǫ1

+ VA1 B0 B0

![image 121](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile121.png>)

![image 122](<73ce73e3a02b085d00df37882e7636fe_MIT6_685F13_chapter3_images/imageFile122.png>)

Table 1: Exponential Fit Parameters for Two Steel Sheets

29 Ga, Fully Processed M-19 M-36

Base Flux Density B0 1 T 1 T Base Frequency f0 60 Hz 60 Hz Base Power (w/lb) P0 0.59 0.67 Flux Exponent ǫB 1.88 1.86 Frequency Exponent ǫF 1.53 1.48

- Base Apparent Power 1 V A0 1.08 1.33
- Base Apparent Power 2 V A1 .0144 .0119


- Flux Exponent ǫ0 1.70 2.01
- Flux Exponent ǫ1 16.1 17.2


o first order the reactive component of exciting current will be linear in frequency.

T

# eferences

# R

- [1] W. MacLean, “Theory of Strong Electromagnetic Waves in Massive Iron”, Journal of Applied Physics, V.25, No 10, October, 1954
- [2] P.D. Agarwal, “Eddy-Current Losses in Solid and Laminated Iron”, Trans. AIEE, V. 78, pp 169-171, 1959


MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

