# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines

Problem Set 2 solutions September 18, 2013

- Problem 1: Torque is, for this system, Te = −Mi1i2 sin θ and voltage in coil 1 is v1 = dλdt1 = d dtM cos θi2.


![image 1](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile1.png>)

![image 2](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile2.png>)

- 1. if i2 = constant, then the answers are trivial:

Te = MI1I2 sin ωt

v1 = −ωMI2 sin ωt These are plotted in Figure 1

Problem 1, Constant Secondary Current 2

1

- −0.02 −0.015 −0.01 −0.005 0 0.005 0.01 0.015 0.02

Torque,Nm

0

- −1
- −2


200

Terminal1Voltage

100

0

−100

−200 −0.02 −0.015 −0.01 −0.005 0 0.005 0.01 0.015 0.02

Time, s

Figure 1: Problem 1: Fixed Current in Coil 2

- 2. if λ2 = 0,


M i2 = − I1 cos ωt

![image 3](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile3.png>)

L2 Torque is straightforward:

e (MI1)2 (MI1)2

T = sin ωtcos ωt = sin2ωt

![image 4](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile4.png>)

![image 5](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile5.png>)

L2 2L2 Flux in coil 1 is:

M M2I1 2 M2I1 λ1 = −M cos ωt I1 cos ωt = − cos ωt = − (1 + cos2ωt) L2 L2 2L2

![image 6](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile6.png>)

![image 7](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile7.png>)

![image 8](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile8.png>)

Problem 1, Zero Secondary Flux 1

0.5

Terminal1VoltageTorque,Nm

0

- −0.5

- −1 −0.02 −0.015 −0.01 −0.005 0 0.005 0.01 0.015 0.02


150 100

50 0

−50 −100 −150

−0.02 −0.015 −0.01 −0.005 0 0.005 0.01 0.015 0.02 Time, s

Figure 2: Problem 1: Zero flux in Coil 2

Differentiating this we have

M2I1 v1 = sin2ωt L2

![image 9](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile9.png>)

- These are plotted in Figure 2


- 3. Connected to a resistor, this is most conveniently worked in complex amplitudes: V2 = −RI2 = jωL2I2 + jωMI2


or

−jωM I2 = I1

![image 10](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile10.png>)

R + jωL2 which gives us

i2 = −|I2|cos (ωt + φ) where

ωM |I2| = J I1 R2 + (ωL2)2

![image 11](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile11.png>)

![image 12](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile12.png>)

π ωL2 φ = − tan−1

![image 13](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile13.png>)

![image 14](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile14.png>)

2 R Torque is:

Te = −MI1|I2|sinωtcos(ωt + φ) MI1|I2|

= − (sin(2ωt + φ) − sin φ) 2

![image 15](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile15.png>)

voltage in coil 1 is v1 = dλdt1 which can be evaluated to be:

![image 16](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile16.png>)

di2 v1 = −ωM sinωti2 + M cos ωt

![image 17](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile17.png>)

dt

= ωM|I2|(sinωtcos(ωt + φ) + cos ωtsin(ωt + φ))

= ωM|I2|sin(2ωt + φ)

Problem 1, Secondary shorted through resistor 0.5

0

Terminal1VoltageTorque,Nm

- −0.5
- −1


−1.5 −0.02 −0.015 −0.01 −0.005 0 0.005 0.01 0.015 0.02

150 100

50 0

−50 −100 −150

−0.02 −0.015 −0.01 −0.005 0 0.005 0.01 0.015 0.02 Time, s

Figure 3: Problem 1: Coil 2 connected to 20 Ohm Resistor

- These are plotted in Figure 3


- 4. The last part of this is simply taking the average value of torque and plotting over a range of speeds. This is plotted in Figure 4.


Problem 1, Average Torque −0.384

−0.386

−0.388

−0.39

N−m

−0.392

−0.394

−0.396

−0.398

−0.4

1500 1600 1700 1800 1900 2000 2100 2200 2300 2400 2500 RPM

Figure 4: Problem 1: Average Torque

- Problem 2: 1. using the principal of virtual work,


′ 1 Wm = Li2 + λi 2

![image 18](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile18.png>)

We don’t know L but if it doesn’t vary it doesn’t matter, and force is just ∂Wm′ ∂λ fe = = i ∂x ∂x From the voltage ’test’ described in the problem statement:

![image 19](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile19.png>)

![image 20](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile20.png>)

dλ dλ dx v = =

![image 21](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile21.png>)

![image 22](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile22.png>)

![image 23](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile23.png>)

dt dx dt

and if u = dxdt = 5m/s, and we can also use t = xu, so that:

![image 24](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile24.png>)

![image 25](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile25.png>)

dλdx = uA2xe−αux and then force is:

![image 26](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile26.png>)

![image 27](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile27.png>)

![image 28](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile28.png>)

dλ −100x

fe = i = (40e)xe dx

![image 29](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile29.png>)

6.685 Problem Set 2, part 2

0.4

| | | | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |


0.3

0.2

0.1

0

N

−0.1

−0.2

−0.3

−0.4

−0.05 −0.04 −0.03 −0.02 −0.01 0 0.01 0.02 0.03 0.04 0.05 m

Figure 5: Force vs. position

2. Energy required to lift the magnet is W = mgh = .05 ∗ 9.812 ∗ 1 = 0.49J. This is also force integrated over distance:

∞

W = I040exe−100xdx

0.01

Using

αx 1 αx

xe dx = (αx − 1) e α2

![image 30](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile30.png>)

where α = −100,

∞

2

xe−100xdx = 10−4 (100 × .01 + 1) e−100×.01 =

× 10−4

![image 31](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile31.png>)

.01 e Then required current is:

0.49 I = ≈ 61.25A 80 × 10−4

![image 32](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile32.png>)

- Problem 3: 1. The rail width is such that, when the yoke is centered, each side has an overlap of 21 w. Area is 201 square meter, so force per unit area must be:


![image 33](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile33.png>)

![image 34](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile34.png>)

F 50,000 B2 P = = = 106Pa =

![image 35](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile35.png>)

![image 36](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile36.png>)

![image 37](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile37.png>)

- A .05 2µ0

Then flux density across the gap must be:

F

- B = 2µ0 ≈ 1.58T A


![image 38](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile38.png>)

![image 39](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile39.png>)

Required current is:

B NI = 2g ≈ 37,720A-T µ0

![image 40](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile40.png>)

- 2. To accommodate lateral motion, note that total permeance of the system is:

1 P = 1

P 1 + P 1 2 where

(w ) µ0ℓ − x

- P1 = 2 g

(w ) µ0ℓ + x

- P2 = 2 g


then (w)2 2

µ0ℓ − x P = 2

g w Suspension Force is:

(NI)2 ∂P F = −

2 ∂g Or, inverting, required ampere-turns is:

8Fwg2 NI =

µ0 (w2 − 4x2) This is plotted in the top part of Figure 2.

- 3. Lateral force is found by differentiating the permeance with respect to lateral position x:

(NI)2 ∂P (NI)2 2x µ0ℓ Fx = = −

2 ∂x 2 w g

- 4. Since we have already calculated NI(x), we may combine that expression and the derivative of permeance with respect to x to get:


![image 41](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile41.png>)

![image 42](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile42.png>)

![image 43](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile43.png>)

![image 44](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile44.png>)

![image 45](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile45.png>)

![image 46](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile46.png>)

![image 47](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile47.png>)

![image 48](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile48.png>)

![image 49](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile49.png>)

![image 50](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile50.png>)

![image 51](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile51.png>)

![image 52](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile52.png>)

![image 53](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile53.png>)

![image 54](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile54.png>)

![image 55](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile55.png>)

![image 56](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile56.png>)

![image 57](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile57.png>)

![image 58](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile58.png>)

![image 59](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile59.png>)

8gFx Fx = −

![image 60](<4566242502579275cb62808cf570c7e4_MIT6_685F13_ps02ans_images/imageFile60.png>)

w2 − 4x2 This is plotted in the lower half of Figure 2.

x 104 6.685 Problem Set 2, Problem 3 4.4

| | | | | | |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |


4.2

AmpTurnsRestoring,N

4

3.8

- 3.6 −0.015 −0.01 −0.005 0 0.005 0.01 0.015

x 104

- 4


| | | | | | |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |


2

0

−2

−4

−0.015 −0.01 −0.005 0 0.005 0.01 0.015

Offset, m

Figure 6: Required Ampere-Turns and Lateral Force

% 6.685 Problem Set 2, Problem 1 % Parameters L1 = .1; L2 = .1; M = .08; I1 = 5; R = 20; om = 2*pi*60; t =-1/60:1/6000:1/60;

- % Part 1: Constant Current I2 = 5; Tm1 = M*I1*I2; Vm1 = om*M*I2;

- T_e1 = -M*I1*I2 .* sin(om .* t);

- V11 = -om*M*I2 .* sin(om .* t); fprintf(’Problem Set 2, Problem 1\n’)

- fprintf(’Part 1: Torque Magnitude = %g\n’, Tm1)

- fprintf(’Part 1: Voltage Magnitude = %g\n’, Vm1)

- figure(1)

- subplot 211

- plot(t, T_e1) title(’Problem 1, Constant Secondary Current’) ylabel(’Torque, Nm’)

subplot 212

- plot(t, V11); ylabel(’Terminal 1 Voltage’) xlabel(’Time, s’)


% Part 2: Rotor shorted

Tm2 = (M*I1)^2/(2*L2); Vm2 = om*M^2*I1/L2;

T_e2 = (M^2/(2*L2))*I1^2 .* sin(2*om .*t); V12 = (om*M^2*I1/L2) .* sin(2*om .*t); fprintf(’Part 2: Torque Magnitude = %g\n’, Tm2) fprintf(’Part 2: Voltage Magnitude = %g\n’,Vm2)

figure(2)

- subplot 211

plot(t, T_e2) title(’Problem 1, Zero Secondary Flux’) ylabel(’Torque, Nm’)

- subplot 212


















- plot(t, V12); ylabel(’Terminal 1 Voltage’) xlabel(’Time, s’)

% Part 3: Rotor shorted through a resistor

I2m = om*M*I1/sqrt((om*L2)^2+R^2); phi = atan(om*L2/R); theta = pi/2 - phi;

T_e3 = -(M*I1*I2m/2) .* (sin(theta) - sin(2*om .* t + theta)); V13 = om*M*I2m .* sin(2*om .* t + theta);

figure(3)

- subplot 211

plot(t, T_e3) title(’Problem 1, Secondary shorted through resistor’) ylabel(’Torque, Nm’)

- subplot 212


- plot(t, V13); ylabel(’Terminal 1 Voltage’) xlabel(’Time, s’) % part 4: Average torque over a speed range RPM = 1500:2500;


Om = (2*pi/60) .* RPM; I_2 = I1 .* Om .* M ./ sqrt(R^2 + (Om .* L2) .^2); Theta = pi/2 - atan(Om .* L2 ./ R);

Tav = -.5*M*I1 .* I_2 .* sin(Theta);

- figure(4) plot(RPM, Tav) title(’Problem 1, Average Torque’); ylabel(’N-m’) xlabel(’RPM’)


% 6.685 Problem set 2, problem 2, 2013

- a = 500;

- A = 1000*exp(1); %x0 = .01:.01:1;

- t = -.015:.0001:.015;

- f = A .* t .* exp(-a .* abs(t)); %g = exp(-a .* abs(x)) .* (-a .* abs(x) -1) ./ a^2;


- figure(1)

- %subplot(211) plot(t, f)
- %subplot(212) %plot(x, g) title(’Coil Voltage’) xlabel(’time, mS’) ylabel(’Volts’) axis([-.015 .015 -2.5 2.5]) grid on


% now we can plot force vs. position u = 5; x = -.15:.001:.15; D = (A/u^2) .* x .* exp(-(a/u) .* abs(x));

- figure(2) plot(x, D) title(’d flux/dx’) ylabel(’Wb/m’) xlabel(’distance from center, m’) axis([-.15 .15 -.5 .5]) grid on


- v = sqrt((2/M) .* W);


% now get energy stored

- B = A/u^2;


- b = a/u; x = 0:.0001:.15; W_0 = -(B/b) .* x .* exp(-b .* x) + (B/b^2) .* (1-exp(-b .* x)); % energy with respe figure(4) plot(x, W_0) title(’Energy from center of coil’) ylabel(’Joules’) xlabel(’Distance from coil center, m’)


ct

x0 = .01; % to get energy with respect to this position xx = .01:.0001:.15; W = (B/b) .* (x0 * exp(-b * x0) - xx .* exp(-b .* xx)) + (B/b^2) .* (exp(-b*x0) - exp(-b .* xx M = .05;

));

x1 = .1; W1 = (B/b) *(x0 *exp(-b*x0) - x1*exp(-b*x1)) + (B/b^2) * (exp(-b*x0) - exp(-b*x1)); v0 = sqrt((2/M) * W1);

fprintf(’Velocity = %g\n’, v0)

- figure(3) plot(xx, v) title(’Velocity vs. x’) ylabel(’m/s’) xlabel(’position, m’)


% 6.685, Fall, 2013 problem set 2, problem 3

F = 50000; % required force muzero = pi*4e-7;

W = .1; % width l = 1; % length

- g = .015; % gap


- A = W*l; % resulting area
- B = sqrt(2*muzero*F/A); NIz = 2*g*B/muzero; fprintf(’Required Supporting Flux Density %g T\n’, B) fprintf(’Required Coil Current %g A-t\n’,NIz)


d=W/400; % increment of x x = -W/4:d:W/4; % over this range of x NIsq = 8*F*W*g^2 ./(muzero*l*(W^2- 4 .*x .^2)); NI =sqrt(NIsq); Fx = - 8*g*F .*x ./(W^2 - 4 .*x .^2);

figure(1)

- subplot 211 plot(x, NI) title(’6.685 Problem Set 2, Problem 3’) ylabel(’Amp Turns’) grid on
- subplot 212 plot(x, Fx) ylabel(’Restoring, N’) xlabel(’Offset, m’) grid on


MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

