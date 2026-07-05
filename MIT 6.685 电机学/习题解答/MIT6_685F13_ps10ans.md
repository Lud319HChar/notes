# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines

Problem Set 10 Solutions November 27, 2013

- Problem 1: Permanent Magnets


Note that, if we can conspire to make the radial fields be symmetric about the angular position θ = 90◦, a suitable form for the magnetic fields of harmonic order n will be:

Hrn = H+ r np−1 + H −(n)r −np−1 sinnpθ

( (n) )

Hθn = H+ r np−1 − H −(n)r −np−1 cos npθ

( (n) )

This combination of fields is in fact the gradient of a scalar potential that satisfies Laplace’s equation, and you can check that it has zero divergence:

H = −∇ψ ∇2ψ = 0

1 ∂ 1 ∂ ∂ ∇ · H = rHr + Hθ + Hz = 0 r ∂r r ∂θ ∂z

![image 1](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile1.png>)

![image 2](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile2.png>)

![image 3](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile3.png>)

![image 4](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile4.png>)

![image 5](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile5.png>)

In this problem, we have four boundary conditions, corresponding to two regions:

- Region 1 Ri < r < R
- Region 2 R < r < Rs


where Ri is the surface of the inner iron, R is the inner surface of the magnets and Rs is the outer surface of the magnets and the inner surface of the outer steel tube. The boundary conditions are, for each space harmonic:

- Hθ(1) = 0 atr = Ri
- Hθ(2) = 0 atr = Rs Hθ(1) = Hθ (2) atr = R Hr(1) = Hr (2) + Mn atr = R


The first two of these translate to:

H−(1) = R i 2npH+(1) H− (2) = Rs2npH+(2)

Using these two conditions in the third and fourth conditions yields:

( )2np ( )2np

(1) Ri (2) Rs H+ 1 − = H+ 1 −

![image 6](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile6.png>)

![image 7](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile7.png>)

r R

( )2np ( )2np

(1) Ri (2) Rs H+ 1 + = H 1 + + MnR−(np+1) r + R

![image 8](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile8.png>)

![image 9](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile9.png>)

A bit of algebraic tedium yields an answer for the interesting coefficient:

Mn R2np − R2np H+(1) = R−(np+1) s2np 2np

![image 10](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile10.png>)

![image 11](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile11.png>)

2 Rs − Ri

Using this amplitude and the basic expression for magnetic field, we find the magnetic fields, for which the nth harmonics are:

( ) ( )2np ( )

Mn R2np − R2np r np−1 Ri r −np−1 Hrn = R−(np+1) s 2np 2np + sin npθ 2 Rs − Ri R R R

![image 12](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile12.png>)

![image 13](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile13.png>)

![image 14](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile14.png>)

![image 15](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile15.png>)

![image 16](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile16.png>)

)2np −np−1 Mn r Ri r

R2np − R2np np−1

( ) ( ( )

Hθn = R−(np+1) s 2np 2np − cos npθ 2 Rs − Ri R R R

![image 17](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile17.png>)

![image 18](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile18.png>)

![image 19](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile19.png>)

![image 20](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile20.png>)

![image 21](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile21.png>)

If the magnetization is uniform across the angle θm, the harmonic magnitudes are:

4 θm π Mn = M0 sin(np )sin(np

![image 22](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile22.png>)

![image 23](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile23.png>)

![image 24](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile24.png>)

nπ 2 2

A re-construction of the magnetization is shown in Figure 1. This shows about how good a reroduction of the actual magnetization waveform is. I have used harmonics of order up to 29.

Magnetization Density

0.5

0.4

0.3

0.2

0.1

0

T

- −0.1
- −0.2
- −0.3
- −0.4
- −0.5 0 1 2 3 4 5 6 7


angle

Figure 1: Reproduction of magnetization Remanent Flux Density waveform by Fourier series As the inner radius goes to zero, the coefficient H−(1) also must go to zero. The expressions we have derived are well behaved, however, and are correct for the case of no inner rotor. The fields are shown in Figures 2. Note I have used remanent flux density and so am plotting flux density (B = µ0H).

Flux Densities, Bore Empty 0.2

|Radial, Surf<br><br>Radial, R−1 mm<br><br>Tangential<br><br>|
|---|


0.15

0.1

0.05

0

T

−0.05

- −0.1

−0.15

- −0.2 0 1 2 3 4 5 6 7


Angle, Radians

Figure 2: Fields with No Rotor

Flux Densities, Rotor in Place

0.4

|Radial, Magnet Surface<br><br>Radial, Rotor Surface<br><br>Tangential<br><br>|
|---|


0.3

0.2

0.1

0

T

−0.1

−0.2

- −0.3


−0.4

0 1 2 3 4 5 6 7 Angle, Radians

Figure 3: Fields with Rotor Present

- Problem 2: Induction Motor Simulation


- 1. The first order model is the ’steady state’ model, which assumes that the electrical states reach steady state much more quickly than the mechanical state (speed). Slip is

s = 1 − pωωm

0

, where we are using ωm as the actual rotor speed. Then we can build up terminal impedance by:

R2 Zr = jX2 +

s Zag = Zr||jXm

Zt = R1 + jX1 + Zag Terminal current is Ia = ZVt

t

and rotor branch current is found using a divider relationship: jXm I2 = − Ia jXm + Zr If we take voltage (and consequently current) to be peak, torque is simply: p 3 p R2

![image 25](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile25.png>)

Te = Pag = |Is |2 ω0 2 ω0 s We model load torque as:

( )2

pωm Tℓ = T0

ω0 and the single state equation is:

dωm 1

= (Te − Tℓ) dt J

To get input power we simply multiply voltage by current: Pin = Re{VtIa∗}

This is implemented in the first set of scripts, appended and the results for this motor are shown in Figures 4 and 5.

- 2. For the second and third parts of this problem set we employ the induction motor model cast in terms of a coordinate system rotating at synchrous speed:


![image 26](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile26.png>)

![image 27](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile27.png>)

![image 28](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile28.png>)

![image 29](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile29.png>)

![image 30](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile30.png>)

![image 31](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile31.png>)

![image 32](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile32.png>)

![image 33](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile33.png>)

![image 34](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile34.png>)

![image 35](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile35.png>)

dλds

= Vds + ωeλqs − rsids dt

![image 36](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile36.png>)

dλqs

= Vqs − ωeλds − rsiqs dt

![image 37](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile37.png>)

dλdr

= ωsλqr − rridr dt

![image 38](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile38.png>)

dλqr

= −ωsλdr − rriqr dt

![image 39](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile39.png>)

3

Te = p (λdsiqs − λqsids) dωm 1

![image 40](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile40.png>)

2

= (Te − Tℓ) dt J

![image 41](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile41.png>)

![image 42](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile42.png>)

Starting: First Order Model

1000

|Unloaded<br><br>Loaded<br><br>|
|---|


900

800

700

600

RPM

500

400

300

200

100

0

0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5

Seconds

Figure 4: Starting Speed: First Order Model

Our formulation for load torque Tℓ is the same for these parts of the problem as for the first part. Now, we need to find the currents for both rotor and stator. Since the rotor is ’round’ the quadrature axis behaves exactly like the stator. The flux/current relationship is:

λds Ls M ids

=

λdr M Lr idr Those inductances are:

X1 + Xm Ls =

![image 43](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile43.png>)

ω0

X2 + Xm Lr =

![image 44](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile44.png>)

ω0 Xm

M =

![image 45](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile45.png>)

ω0 Inverting that matrix yields the current/flux relationship:

ids = y11λds + y12λdr idr = y12λds + y22λdr

For the third order model we assume that the stator is essentially in steady state and that resistance is small enough. So that

λds = Vq λqs = −Vd

Simulation of this case uses only the last three of the state equations. For our purposes here we assume that the terminal voltage is on the q- axis: Vq = Vt and Vd = 0. For this

x 106 Starting: First Order Model

2.5 2 1.5 1 0.5 0 −0.5

Watts

0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5

6

x 106

- 0

- 1

- 2

- 3

- 4

- 5


|Unloaded<br><br>Loaded<br><br>|
|---|


VARs

0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5

Seconds

Figure 5: Starting Power: First Order Model

problem, terminal voltage was stated as 4160 volts, rms, line-line. Phase voltage, peak is then: I

![image 46](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile46.png>)

- 2

![image 47](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile47.png>)

Vt = × 4160 ≈ 3397V

- 3


At the end we can calculate input power by multiplying terminal voltage times current, but for this case we need to add back in the resistive loss:

3 ( ) Pin = Vtiqs + R1 i2 qs + i2ds

![image 48](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile48.png>)

2

The third order model is implemented in two scripts which are appended. The results are shown in Figures 6 and 7

- 3. The fifth order model is even easier because we use the simulation model already stated directly. Power is simply voltage times current. The implementation of this in two scripts is appended and the results are shown in Figure 8 and 9.


Induction Motor Start: Third Order Model

1000

900

800

700

600

|Unloaded<br><br>Loaded|
|---|


RPM

500

400

300

200

100

| | | |
|---|---|---|
| | | |


0

0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5

Time, sec

- Figure 6: Starting Speed: Third Order Model
- Figure 7: Starting Power: Third Order Model


x 106 Induction Motor Start: Third Order Model

- 0

- 0.5

- 1


- 1.5

- 2


Watts

−0.5

−1

0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5

x 106

- 0

- 1

- 2

- 3

- 4

- 5


|Unloaded<br><br>Loaded<br><br>|
|---|


VARs

0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5

Time, sec

Induction Motor Start: Fifth Order Model

1000

|Unloaded<br><br>Loaded|
|---|


900

800

700

600

RPM

500

400

300

200

100

0

0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5

Time, sec

- Figure 8: Starting Speed: Fifth Order Model
- Figure 9: Starting Power: Fifth Order Model


x 106 Induction Motor Start: Fifth Order Model

- 0

- 0.5

- 1


- 1.5

- 2


RealPower

−0.5

−1

0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5

Time, sec

x 106

8

|Unloaded<br><br>Loaded<br><br>|
|---|


6

ReactivePower

4

2

0

0 0.5 1 1.5 2 2.5 3 3.5 4 4.5 5

Time, sec

- Problem 3: Doubly Fed Induction Generator In this one, too, the story is told by the script. Real and reactive stator power are simply:


Pout 1 − s

Ps =

![image 49](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile49.png>)

Qs = Qout Then stator current is, since we are working this in peak amplitudes:

Ps + jQs Is = 3

![image 50](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile50.png>)

2 V Magnetizing voltage is:

![image 51](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile51.png>)

![image 52](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile52.png>)

V φ = V + jX1Is Rotor current is then just the sum of stator current and magnetizing current:

![image 53](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile53.png>)

V φ I2 = Is +

![image 54](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile54.png>)

![image 55](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile55.png>)

jXφ Rotor voltage (in the stator frame and on the stator side of the ideal transformer) is: V 2 = V φ + jX2I2 and rotor complex power (again, in the stator frame) is:

![image 56](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile56.png>)

![image 57](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile57.png>)

![image 58](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile58.png>)

![image 59](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile59.png>)

![image 60](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile60.png>)

3 ∗ P2 + jQ2 = V2I2

![image 61](<42c995f723c364ee7092636cd1323c6f_MIT6_685F13_ps10ans_images/imageFile61.png>)

2 Real power is P2 multiplied by slip:

Pr = sP2

And reactive power is Q2 multiplied by the absolute value of slip (remember the phase reversal at zero slip!)

Qr = |s|Q2 The results of this calculation are shown in Figures 10 and 11

Doubly Fed Induction Generator

x 10 6 3.5

Stator Output

Rotor Input Mechanical

3

2.5

2

RealPower,Watts

1.5

1

0.5

0

- −0.5
- −1


800 900 1000 1100 1200 1300 1400 1500 1600

Rotor Speed, RPM

Figure 10: Doubly Fed Induction Generator Real Power

x 105 Doubly Fed Induction Generator 7

| | | | | | | | |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |


6

5

800 900 1000 1100 1200 1300 1400 1500 1600 RotorReactivePower,VARs

4

3

2

1

0

Rotor Speed, RPM

Figure 11: Doubly Fed Induction Generator Rotor Reactive Power

Script for Problem 1

- % 6.685 Problem Set 10, Problem 1, 2013


% Fields from a permanent magnet array % dimensions:

R = .04; % outer radius of magnets h = .0025; % magnet height thm = 5*pi/6; % magnet angular extent g = .0005; % air-gap dimension M0 = .4; % base magnetization (T);

Ri = R-g; % inner magnetic radius Ro = R+h; % outer magnetic radius

n = 1:2:99; % harmonic orders to consider

th = 0:pi/200:2*pi; % range of angles for plots

M = (4/pi) * M0 .* sin(n .* pi/2) .* sin(n .* thm/2) ./ n; % magnetization harmonics

H0 = zeros(size(th));

for k = 1:length(n);

H0 = H0 + M(k) .* sin(n(k) .* th); end

- figure(1) plot(th, H0) title(’Magnetization Density’) ylabel(’T’) xlabel(’angle’) % magnetic field with the bore empty r = R; % calculate field at magnet surface


- r1 = R - g; % and at a spot just inside Ri = 0;


- k1 = (Ro .^(2 .* n) - R .^ (2 .* n)) ./ (Ro .^ (2 .* n) - Ri .^ (2 .* n));
- k2 = (Ro .^(2 .* n) - R .^ (2 .* n)) ./ (Ro .^ (2 .* n) - Ri .^ (2 .* n)); % now calculate and plot these fields


kr = (r/R) .^ (n-1) + (Ri/R) .^ (2 .* n) .* (R ./ r) .^ (n+1); kr1 = (r1/R) .^ (n-1) + (Ri/R) .^ (2 .* n) .* (R ./ r1) .^ (n+1);

kt = (r/R) .^ (n-1) - (Ri/R) .^ (2 .* n) .* (R ./ r) .^ (n+1);

Br = zeros(size(th)); Bt = zeros(size(th)); Br1 = zeros(size(th)); Bt1 = zeros(size(th));

for k = 1:length(n) Br = Br + .5 .*M(k) .* k1(k) .* kr(k) .* sin(n(k) .* th); Br1 = Br1 + .5 .*M(k) .* k2(k) .* kr1(k) .* sin(n(k) .* th); Bt = Bt + .5 .*M(k) .* k1(k) .* kt(k) .* cos(n(k) .* th);

end

- figure(2) plot(th, Br, th, Br1, th, Bt) title(’Flux Densities, Bore Empty’) legend(’Radial, Surf’, ’Radial, R-1 mm’, ’Tangential’) ylabel(’T’) xlabel(’Angle, Radians’) % now with a rotor


- r = R; % calculate field at magnet surface


- r1 = R - g; % and at a spot just inside Ri = R - g; % here is the rotor surface


- k1 = (Ro .^(2 .* n) - R .^ (2 .* n)) ./ (Ro .^ (2 .* n) - Ri .^ (2 .* n));
- k2 = (Ro .^(2 .* n) - R .^ (2 .* n)) ./ (Ro .^ (2 .* n) - Ri .^ (2 .* n)); % now calculate and plot these fields


kr = (r/R) .^ (n-1) + (Ri/R) .^ (2 .* n) .* (R ./ r) .^ (n+1); kr1 = (r1/R) .^ (n-1) + (Ri/R) .^ (2 .* n) .* (R ./ r1) .^ (n+1);

kt = (r/R) .^ (n-1) - (Ri/R) .^ (2 .* n) .* (R ./ r) .^ (n+1);

Br = zeros(size(th)); Bt = zeros(size(th)); Br1 = zeros(size(th)); Bt1 = zeros(size(th));

for k = 1:length(n)

end

Br = Br + .5 .*M(k) .* k1(k) .* kr(k) .* sin(n(k) .* th); Br1 = Br1 + .5 .*M(k) .* k2(k) .* kr1(k) .* sin(n(k) .* th); Bt = Bt + .5 .*M(k) .* k1(k) .* kt(k) .* cos(n(k) .* th);

- figure(3) plot(th, Br, th, Br1, th, Bt) title(’Flux Densities, Rotor in Place’) legend(’Radial, Magnet Surface’, ’Radial, Rotor Surface’, ’Tangential’) ylabel(’T’) xlabel(’Angle, Radians’) Scripts for Problem 2


% Sample Parameters for Induction Motor Starting Scripts % Representative Parameters of a large 2400 v motor global vt omz y11 y12 y22 r1 r2 p J T_l

p = 4; omz = 120*pi; vt = sqrt(2/3)*6000;

- r1 = .460;
- r2 = .433;


- x1 = 3.51;


- x2 = 5.05; xad = 95.6; J = 80; T_0 = (p/omz)*8e5;


----------------------

- % 6.685 Problem Set 10, Problem 2, First Order Model % First Order Model: Induction Motor Acceleration


global x1 x2 xad r1 r2 J p omz vt T_l bparms % file with relevant parameters

x0=[0]; % start from rest T_l = 0; % unloaded start tspan = 0:.001:5; options = odeset(’reltol’,3e-5,’abstol’,3e-6);

[t,x] = ode23(’im1’,tspan,x0, options); % this is the simulator T_l =T_0; % start under load [tl, xl] = ode23(’im1’, tspan, x0, options); rpm = (60/(2*pi)) .* x; % just translates units rpml = (60/(2*pi)) .*xl;

- figure(1) clf plot(t, rpm, tl, rpml); % draw picture xlabel(’Seconds’); ylabel(’RPM’); title(’Starting: First Order Model’); legend(’Unloaded’, ’Loaded’)

% OK: now we compute terminal current omm = p .* x; omml = p .* xl; s = 1 - omm ./ omz; sl = 1 - omml ./ omz; Zr = j*x2 + r2 ./ s; Zrl = j*x2 + r2 ./ sl; Zt = r1 + j*x1 + j*xad .* Zr ./ (j*xad + Zr); Ztl = r1 + j*x1 + j*xad .* Zrl ./ (j*xad + Zrl);

- P = 1.5 .* real(vt^2 ./ Zt); Pl = 1.5 .* real(vt^2 ./ Ztl);
- Q = 1.5 * imag(vt^2 ./ conj(Zt)); Ql = 1.5 * imag(vt^2 ./ conj(Ztl));


- figure(2) clf


- subplot 211

- plot(t, P, tl, Pl) ylabel(’Watts’) title(’Starting: First Order Model’)

subplot 212

- plot(t, Q, t, Ql) ylabel(’VARs’) xlabel(’Seconds’) legend(’Unloaded’, ’Loaded’) function xdot = im1(t, x) % First Order Acceleration global x1 x2 xad r1 r2 J p omz vt T_l




----------------------

omm = x; % rotational frequency

- s = 1-p*omm/omz; % per-unit slip zr = r2/s + j*x2; % rotor impedance zm = j*xad; % magnetizing impedance zag = zm*zr/(zm+zr); % looking across the air-gap zt = zag + j*x1 + r1; % terminal impedance ia = vt / zt; % terminal current


ir = ia * zm / (zm+zr); % rotor current pag = 1.5*abs(ir)^2 * r2/s; % air-gap power Tl = T_l*(p*omm/omz)^2; % load torque xdot = ((pag/omz) * p -Tl)/ J; % torque over inertia

----------------------

- % 6.685 Problem Set 10, Problem 3 % Implementation of third order induction motor model % simulation of across-the-line starting global vt omz y11 y12 y22 r1 r2 p J T_l bparms % go get parameters


% first, generate admittances Ls = (x1+xad)/omz; Lr = (x2+xad)/omz; M = xad/omz;

- y11 = Lr/(Ls*Lr-M^2);


- y22 = Ls/(Ls*Lr-M^2); y12 = -M/(Ls*Lr-M^2);


% first simulated unloaded start T_l = 0; tspan = 0:.001:5; X0 = [0 0 0]’; [t, X] = ode23(’im3’, tspan, X0); omm = X(:,3); rpm = (30/pi) .* omm; iq = y12 .* X(:,2); % quadrature axis current id = y11 * vt/omz + y12 .* X(:,1); % direct axis current Pin = 1.5*vt .* iq + r1 .* (id .^2 + iq .*2); Qin = 1.5*vt .* id;

% now simulate loaded T_l = T_0; [tl, X] = ode23(’im3’, tspan, X0); omml = X(:,3); rpml = (30/pi) .* omml; iq = y12 .* X(:,2); % quadrature axis current id = y11 * vt/omz + y12 .* X(:,1); % direct axis current Pinl = 1.5*vt .* iq + r1 .* (id .^2 + iq .^2); Qinl = 1.5*vt .* id;

- figure(3) plot(t, rpm, tl, rpml)


title(’Induction Motor Start: Third Order Model’) ylabel(’RPM’) xlabel(’Time, sec’) legend(’Unloaded’, ’Loaded’)

- figure(4) clf


- subplot 211 plot(t, Pin, tl, Pinl) title(’Induction Motor Start: Third Order Model’) ylabel(’Watts’)
- subplot 212 plot(t, Qin, t, Qinl) ylabel(’VARs’) xlabel(’Time, sec’) legend(’Unloaded’, ’Loaded’) function xdot = im3(t, x) global vt omz y11 y12 y22 r1 r2 p J T_l


----------------------

lamdad = vt/omz; lamdaq = 0; lamdadr = x(1); lamdaqr = x(2); omm = x(3);

omme = p*omm; oms = omz-omme;

Tl = T_l*(omme/omz)^2;

ids = y11*lamdad + y12*lamdadr; iqs = y11*lamdaq + y12*lamdaqr; idr = y12*lamdad + y22*lamdadr;

- iqr = y12*lamdaq + y22*lamdaqr;


dlamdadr = oms*lamdaqr - r2*idr; dlamdaqr = -oms*lamdadr - r2*iqr; domm = (1.5*p/J)*(lamdad * iqs - lamdaq * ids)-Tl/J;

xdot = [dlamdadr dlamdaqr domm]’;

---------------------

% 6.685 Problem Set 10, Problem 3 % Implementation of fifth order induction motor model

% simulation of across-the-line starting global vt omz y11 y12 y22 r1 r2 p J T_l

bparms % go get parameters

% first, generate admittances Ls = (x1+xad)/omz; Lr = (x2+xad)/omz;

- M = xad/omz;


- y11 = Lr/(Ls*Lr-M^2); y22 = Ls/(Ls*Lr-M^2);
- y12 = -M/(Ls*Lr-M^2);


% first simulated unloaded start T_l = 0; tspan = 0:.001:5; X0 = [0 0 0 0 0]’; [t, X] = ode23(’im5’, tspan, X0); omm = X(:,5); rpm = (30/pi) .* omm; iq = y11 .* X(:,2) + y12 .* X(:,4); id = y11 .* X(:,1) + y12 .* X(:,3); Pin = 1.5*vt .* iq; Qin = 1.5*vt .* id; % now simulate loaded T_l = T_0; [tl, X] = ode23(’im5’, tspan, X0); omml = X(:,5); rpml = (30/pi) .* omml; iq = y11 .* X(:,2) + y12 .* X(:,4); id = y11 .* X(:,1) + y12 .* X(:,3); Pinl = 1.5*vt .* iq; Qinl = 1.5*vt .* id;

- figure(5) plot(t, rpm, tl, rpml) title(’Induction Motor Start: Fifth Order Model’) ylabel(’RPM’) xlabel(’Time, sec’) legend(’Unloaded’, ’Loaded’)
- figure(6)


- subplot 211 plot(t, Pin, tl, Pinl)


title(’Induction Motor Start: Fifth Order Model’) ylabel(’Real Power’) xlabel(’Time, sec’) axis([0 5 -1e6 2e6])

- subplot 212 plot(t, Qin, tl, Qinl) ylabel(’Reactive Power’) xlabel(’Time, sec’) legend(’Unloaded’, ’Loaded’) function xdot = im5(t, x) global vt omz y11 y12 y22 r1 r2 p J T_l


------------------------

lamdad = x(1); lamdaq = x(2); lamdadr = x(3); lamdaqr = x(4); omm = x(5);

omme = p*omm; oms = omz-omme;

Tl = T_l*(omme/omz)^2;

ids = y11*lamdad + y12*lamdadr;

- iqs = y11*lamdaq + y12*lamdaqr; idr = y12*lamdad + y22*lamdadr; iqr = y12*lamdaq + y22*lamdaqr;


dlamdad = omz*lamdaq - r1*ids; dlamdaq = vt - omz*lamdad - r1*iqs; dlamdadr = oms*lamdaqr - r2*idr; dlamdaqr = -oms*lamdadr - r2*iqr; domm = (1.5*p/J)*(lamdad * iqs - lamdaq * ids)-Tl/J;

xdot = [dlamdad dlamdaq dlamdadr dlamdaqr domm]’; Script for Problem 4 % 6.685 Fall 2011 Problem set 10, Problem 4

om = 2*pi*60; LaA = 10.37e-3; % rotor to stator peak mutual inductance N_t = 3; % transformer turns ratio La = 3.5e-3; % stator phase inductance

Lab = -1.75e-3; % stator phase to phase mutual inductance Lm = 1.5*LaA/N_t; % magnetizing inductance: referred to stator side LA = 31.5e-3; % rotor phase A inductance LAB = -15.75e-3; % rotor phase a-b inductance Ll = La-Lab-Lm; % leakage inductance Lrl = (LA-LAB)/N_t^2 - Lm; % this is rotor side leakage referred to the stator side Xm = om*Lm; Xl = om*Ll; Xrl = om*Lrl; V = 690*sqrt(2/3); % working in peak amplitudes VA = 2.4e6; % to be running at this output pf = .95; % and this power factor omm = om .* (.7:.01:1.3); % range of working speeds p = 3; % number of pole pairs

- N = 60/(2*pi*p) .* omm;


- s = 1 - omm ./ om; % and resulting slips Pout = pf * VA; % real power at system terminals Qout = sqrt(1-pf^2)*VA; % reactive power at system terminals P = Pout ./ (1 - s); % real part at machine terminals Q = Qout; % reactive part Ir = P ./ (1.5*V); % real part of current Ii = Q ./ (1.5*V); % reactive part of current Is = Ir-j .* Ii; % complex stator current Vm = V + j*Xl .* Is; % voltage at magnetizing branch Im = Vm ./ (j*Xm); % magnetizing branch current Ir = Is+Im; % current into the rotor Vx = Vm+j*Xrl .* Ir; % rotor voltage in stator frame Vrs = s .* Vx; % rotor voltage at low speed Pcr = 1.5 .*Vrs .* conj(Ir); % complex power into rotor Pr = real(Pcr); Qr = imag(Pcr) .* sign(s); Pw = P-Pr;


- figure(1) clf

- %subplot 211 plot(N, P, N, Pr, ’--’, N, Pw, ’-.’) title(’Doubly Fed Induction Generator’) ylabel(’Real Power, Watts’) xlabel(’Rotor Speed, RPM’) legend(’Stator Output’, ’Rotor Input’, ’Mechanical’) grid on
- %subplot 212


- figure(2) plot(N, Qr) title(’Doubly Fed Induction Generator’)


## ylabel(’Rotor Reactive Power, VARs’) xlabel(’Rotor Speed, RPM’) grid on

MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

