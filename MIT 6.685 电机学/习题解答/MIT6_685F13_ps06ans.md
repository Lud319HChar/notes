# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines

Problem Set 6 Solutions October 17, 2013

- Problem 1: Induction Motor


- 1. The winding plan is shown in Figure 1. Each phase half has two columns (one for each side of the coil). The right hand column is the sum of all turns in that particular slot. See that each phase has two sets of coils. To make it fit on the page, I have wrapped the whole thing into two columns.
- 2. For the next three parts I wrote a little Matlab script which is attached. Note that the winding factor is obtained by weight averaging the pitch factors of all of the coils by their number of turns. The breadth factor of this winding is one, since all coils have the same axis.


Slot A A' B B' C

C' Tot

Slot

A A' B B' C C' Tot

|1|6| | | | |12|
|---|---|---|---|---|---|---|
|2|12| | | | |6|
|3|18| | | | | |
|4|18| | | | | |
|5|12| | |6| | |
|6|6| | |12| | |
|7| | | |18| | |
|8| | | |18| | |
|9| | | |12|6| |
|10| | | |6|12| |
|11| | | | |18| |
|12| | | | |18| |
|13| |6| | |12| |
|14| |12| | |6| |
|15| |18| | | | |
|16| |18| | | | |
|17| |12|6| | | |
|18| |6|12| | | |
|19| | |18| | | |
|20| | |18| | | |
|21| | |12| | |6|
|22| | |6| | |12|
|23| | | | | |18|
|24| | | | | |18|


|25|6| | | | |12|
|---|---|---|---|---|---|---|
|26|12| | | | |6|
|27|18| | | | | |
|28|18| | | | | |
|29|12| | |6| | |
|30|6| | |12| | |
|31| | | |18| | |
|32| | | |18| | |
|33| | | |12|6| |
|34| | | |6|12| |
|35| | | | |18| |
|36| | | | |18| |
|37| |6| | |12| |
|38| |12| | |6| |
|39| |18| | | | |
|40| |18| | | | |
|41| |12|6| | | |
|42| |6|12| | | |
|43| | |18| | | |
|44| | |18| | | |
|45| | |12| | |6|
|46| | |6| | |12|
|47| | | | | |18|
|48| | | | | |18|


18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18

18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18 18

Figure 1: Winding Pattern

Problem Set 6, Problem 1 Total Number of Turns = 144 Winding Factors kw1 = 0.935908 kw5 = 0.103875 kw7 = 0.0253335 kwm = 0.935908 kwp = -0.935908 Magnetizing Reactance = 96.4565 Ohms Fundamental Flux Density = 0.699206 T (Peak)

- Problem 2: This is the permanent magnet retarder problem. We might assume that the shuttle current is: { }


KR = Re Kre−jkx In the shuttle frame of reference this is:

![image 1](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile1.png>)

{ }

KR = Re K re−jk(x′−ut) Ampere’s Law applied to this case is:

![image 2](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile2.png>)

∂Hy g = KR

![image 3](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile3.png>)

∂x This means that transverse magnetic field is: j

![image 4](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile4.png>)

Hy = KR + Hm kg

![image 5](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile5.png>)

![image 6](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile6.png>)

![image 7](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile7.png>)

where Hm is field from the permanent magnets. Electric field affecting the shuttle is:

![image 8](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile8.png>)

j Ez′ = v × By = uµ0 KR + Hm

( )

![image 9](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile9.png>)

kg So that current in the shuttle is:

![image 10](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile10.png>)

![image 11](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile11.png>)

j KR = σsµ0u KR + Hm

( )

![image 12](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile12.png>)

kg Or, current in the shuttle is:

![image 13](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile13.png>)

![image 14](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile14.png>)

![image 15](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile15.png>)

σsuBm

KR = - 1 − j σskguµ0

![image 16](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile16.png>)

![image 17](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile17.png>)

![image 18](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile18.png>)

If KR is in the z direction and B is in the y direction, K × B is in the -x direction, so force per unit area is:

![image 19](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile19.png>)

- 1 σsuB m2

Tx = −

- 2 1 + -


![image 20](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile20.png>)

![image 21](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile21.png>)

-2 kg

σsuµ0

![image 22](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile22.png>)

- Problem 3: In these solutions, I am using a value for gap g that is actually the distance from the magnets to the upper boundary. This is different (by a constant) from what is shown in the problem set: g(solution) = g(problem set−h. To do a translation from what is here, feel free to just add h to g wherever it appears. If the problem can be assumed to be one-dimensional, fields are all in the +y direction and:


Hgg + Hmh = 0

Since flux density is uniform:

B = µ0Hg = µmHm + Br It is straightforward to find that:

- g

= Br

- h


µ0Hg (1 + µr )

![image 23](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile23.png>)

where µr = µµm

, then flux density in the system is:

![image 24](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile24.png>)

0

Br h By = g = Br

![image 25](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile25.png>)

![image 26](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile26.png>)

1 + µrh h + µrg

![image 27](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile27.png>)

Now relax the geometry to have arbitrary gap and magnet dimensions. This is a two-region problem. Call ’Region 1’ to be above the magnet: 0 < y < g, and ’Region 2 is the layer that has the magnets: −h < y < 0. We pick the top of the magnets to be y = 0 for convenience. Magnetic fields in the two regions can be expressed as: In region 1:

- - -
- - -
- - -
- - -


Hy = Ae−ky + Beky cos kx

- Hx = Ae−ky − Beky sin kx

In region 2:

- Hy = Ce−ky + Deky cos kx Hx = Ce−ky − Deky sin kx


This coordinate system was chosen to make the algebra easier. At the top and bottom ferromagnetic boundaries the x-directed field must vanish:

Ae−kg − Bekg = 0 Cekh − De−kh = 0

which means:

B = Ae−2kg D = Ce2kh

The other two boundary conditions are that magnetic field parallel to the boundary must be continuous and so must be flux density across the boundary between regions 1 and 2:

- - - - -
- - - - -


A 1 − e−2kg = C 1 − e2kh µ0A 1 + e−2kg = µmC 1 + e2kh + Br The rest is algebra, resulting in expressions for the two constants in the gap region:

- -

1 2kh µ0 Br 1 − e

![image 28](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile28.png>)

- A = (1 − e2kh) (1 + e−2kg) − µr (1 − e−2kg) (1 + e2kh)

µ1 Br 1 − e2kh e−2kg

- B = 0 (1 − e2kh) (1 + e−2kg) − µr (1 − e−2kg) (1 + e2kh)


![image 29](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile29.png>)

- -

![image 30](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile30.png>)

![image 31](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile31.png>)

Then at y = g,

- - -

![image 32](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile32.png>)

![image 33](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile33.png>)

![image 34](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile34.png>)

![image 35](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile35.png>)

![image 36](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile36.png>)

![image 37](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile37.png>)

![image 38](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile38.png>)

![image 39](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile39.png>)

- - -

![image 40](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile40.png>)

![image 41](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile41.png>)

- - -


2 1 − e2kh e−kg

Hy = Br coskx µ0 (1 − e2kh)(1 + e−2kg) − µr (1 − e−2kg)(1 + e2kh)

![image 42](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile42.png>)

Just as a check, note that as its argument goes to a small number, ex → 1 + x, and the magnetic field does indeed approach the small wavenumber limit.

2 −2kh Br h Hy = Br =

µ0 −2kh × 2 − µr × 2kg × 2 µ0 h + µrg Finally, if the gap becomes very large e−kg → 0, B → 0 and

Br 1 − e2kh A = 2kh

µ0 (1 − e ) − µr (1 + e2kh) the magnetic fields are:

Br 1 − e2kh e−ky

Hy = 2kh cos kx µ0 (1 − e ) − µr (1 + e2kh) Br 1 − e2kh e−ky

Hx = 2kh sin kx

![image 43](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile43.png>)

µ0 (1 − e ) − µr (1 + e2kh)

- Problem 4 This problem is one that can be worked using surface impedance techniques. Note that in the region above the moving sheet, complex amplitudes of the magnetic field components will be:


H(xu) = H−e −kye−jkx Hy(u) = −jH−e −kye−jkx

![image 44](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile44.png>)

![image 45](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile45.png>)

which means that the ratio of fields is:

H

Γu = y = −j Hx There will be a current induced in the moving conductor: assuming that the slip frequency is ωs = sω, that current will be:

![image 46](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile46.png>)

![image 47](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile47.png>)

![image 48](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile48.png>)

ωs Kz = −µ0σs Hy = −RHy k where we use the symbol R to denote the normalized velocity. Then, since magnetic field at the bottom of the sheet must be:

![image 49](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile49.png>)

![image 50](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile50.png>)

![image 51](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile51.png>)

![image 52](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile52.png>)

H(xℓ) = Hx(u) + Kz then the ratio of fields at the underside of the moving sheet is:

![image 53](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile53.png>)

![image 54](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile54.png>)

![image 55](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile55.png>)

−j Γℓ =

![image 56](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile56.png>)

1 + jR

Now, as we showed in class, it is possible to translate this ratio of fields from just below the moving sheet to just above the driving current sheet. The translation is just like the derivation in class, but note that the displacement is toward negative y, so the sign of the sinh terms is reversed:

−j sinhkg + Γℓ cosh kg Γs = j

![image 57](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile57.png>)

j cosh kg − jΓℓsinhkg Now the two components of the Maxwell Stress Tensor can be found immediately by:

- 1 { } µ0

< Txy > = µ0Re HxHy∗ = |Hx|2Re{Γs}

- 2 2


![image 58](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile58.png>)

![image 59](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile59.png>)

![image 60](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile60.png>)

![image 61](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile61.png>)

![image 62](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile62.png>)

- 1 1 µ0

< Tyy > = µ0|Hy|2 − µ0|Hx|2 = − |Hx|2 1 − |Γs|2

- 2 2 2


![image 63](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile63.png>)

![image 64](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile64.png>)

![image 65](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile65.png>)

![image 66](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile66.png>)

![image 67](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile67.png>)

![image 68](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile68.png>)

- -

since the normal vector to the moving sheet is in the −y direction, the sign of Txy must be reversed. An example of lift and propulsive force, normalized to 21µ0|Hx|2 is shown in Figure 2

![image 69](<aa446a1987ed9ac458eb3b8ef3178f77_MIT6_685F13_ps06ans_images/imageFile69.png>)

Appendix: Script for Problem 1 % 6.685 Problem Set 6, Problem 1, 2013

% dimensions Vll = 480; % line-line voltage R = .0254*5.7/2; % rotor radius L = .0254*6; % rotor length g = .0254*.0185; % air-gap p=2; % number of pole pairs om = 2*pi*60; % frequency N_s = [6 12 18 18 12 6]; % turns/coil N_c = [17 15 13 11 9 7]; % coil throw

- 0 0.2 0.4 0.6 0.8 1 1.2 1.4 1.6 1.8 2

LIM Force Densities: kg = .01 and kg = 1.0

- 1


0.5

Normalized

0

Traction, kg=.01

Lift, kg=.01

Traction, kg=1

Lift, kg=1

−0.5

Dimensionless Speed

Figure 2: Propulsion and Lift

Na = 2*sum(N_s); % total number of turns Vph = Vll/sqrt(3); % phase voltage

muzero= pi*4e-7; gamma = 2*pi/24; % slot angle

kw = sum(N_s .* sin(N_c .*gamma/2)) / sum(N_s); kw5 = sum(N_s .* sin(N_c .* 5*gamma/2)) / sum(N_s); kw7 = sum(N_s .* sin(N_c .* 7*gamma/2)) / sum(N_s); kwm = sum(N_s .* sin(N_c .* 23*gamma/2)) / sum(N_s); kwp = sum(N_s .* sin(N_c .* 25*gamma/2)) / sum(N_s);

La = (3/2)*(4/pi)*(muzero*R*L/(p^2 *g)) * Na^2 * kw ^2; Xa = om*La; B1 = (p/om)*sqrt(2)*Vph/(2*R*L*Na*kw);

fprintf(’Problem Set 6, Problem 1\n’) fprintf(’Total Number of Turns = %4.0f\n’, Na) fprintf(’Winding Factors\n’) fprintf(’kw1 = %g \n’, kw); fprintf(’kw5 = %g kw7 = %g\n’, kw5, kw7) fprintf(’kwm = %g kwp = %g\n’, kwm, kwp) fprintf(’Magnetizing Reactance = %g Ohms\n’, Xa) fprintf(’Fundamental Flux Density = %g T (Peak)\n’, B1)

% open linear motor

kg = [.01 1]; % normalized gap

- R0 = 5; % Mag Reynold’s number at stall
- S = 0:.01:2; % speed in Magnetic arbitrary Number units R = R0 .* (1-S); % magnetic ’reynolds number’


figure(1) clf; hold on kg = .01; gamat = -j ./ (1 + j .* R); gamaz = j .* (-j * sinh(kg) + gamat .* cosh(kg)) ./( j*cosh(kg) - gamat .* sinh(kg));

- Txy1 = real(gamaz);

- Tyy1 = 1 - abs(gamaz) .^2; kg = 1; gamat = -j ./ (1 + j .* R); gamaz = j .* (-j * sinh(kg) + gamat .* cosh(kg)) ./( j*cosh(kg) - gamat .* sinh(kg));

Txy2 = real(gamaz);

- Tyy2 = 1 - abs(gamaz) .^2; plot(S, -Txy1, S, Tyy1, S, -Txy2, S, Tyy2) title(’LIM Force Densities: kg = .01 and kg = 1.0’) ylabel(’Normalized’) xlabel(’Dimensionless Speed’) legend(’Traction, kg=.01’, ’Lift, kg=.01’, ’Traction, kg=1’, ’Lift, kg=1’) grid on




MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

