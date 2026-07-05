# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines

Problem Set 11 Solutions November 27, 2011

- Problem 1: Variable Reluctance Motor Much of the solution to this problem is keeping track of where the inductance is varying. Note for some value of flux λ, if L(λθ) < Is, then:


![image 1](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile1.png>)

λ I =

![image 2](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile2.png>)

L(θ) W′ =

- 1

m L(θ)I2

- 2


![image 3](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile3.png>)

I2 ∂L Te =

![image 4](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile4.png>)

![image 5](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile5.png>)

2 ∂θ If the flux is greater than that:

I = λ + IsL(θ) − Lmin

![image 6](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile6.png>)

![image 7](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile7.png>)

Lmin Lmin ′ 1 ( ) Wm = I2 IsI

Lmin + L(θ) − Lmin ∂L

![image 8](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile8.png>)

2 s

Te = IIs

![image 9](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile9.png>)

∂θ

The details are shown in the scripts attached. I do not presume to present these as masterpieces of slick programming, but they seem to work. A subroutine is used to present inductance and rate of change of inductance and then a second subroutine calculates current and torque, given flux, inductance and rate of change of inductance. Here are some pictures. First, Figure 1 shows the (unsaturated) inductance and rate of change of inductance as a function of rotor angle, for one stator pole.

Next, Figure 2 shows current as a function of rotor position for several values of flux, from 0.2 T to 2.0 T in increments of 0.2 T. This is computed easily as:

λ λ i = L(θ) if L(θ) < Isat

![image 10](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile10.png>)

![image 11](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile11.png>)

= Isat 1 − L Lmin(θ) + Lminλ otherwise To obtain torque, we note that the magnetic coenergy is:

![image 12](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile12.png>)

![image 13](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile13.png>)

λ m 2 L(θ) < Isat

w′ = 1L(θ)i2 if

![image 14](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile14.png>)

![image 15](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile15.png>)

= 21L(θ)Isat2 + L(θ)(i − Isat) otherwise

![image 16](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile16.png>)

Problem Set 9, Problem 1

0.5

0.4

Inductance,Hy

0.3

0.2

0.1

0

−1.5 −1 −0.5 0 0.5 1 1.5

- 0.5

- 1


dL/dtheta

0

−0.5

−1

−1.5 −1 −0.5 0 0.5 1 1.5

Angle, Radians

Figure 1: Inductance and rate of change of inductance vs. angle

Then torque is:

λ T e = i22 ∂L∂θ if L(θ) < Isat

![image 17](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile17.png>)

![image 18](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile18.png>)

![image 19](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile19.png>)

( )

= Isati − 12Isat2 ∂L∂θ otherwise

![image 20](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile20.png>)

![image 21](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile21.png>)

This is shown in Figure 3 To find average torque note there are three phases and four rotor poles, so there are 3×4 = 12 cycles per revolution. Thus

12 < Te >= × W 2π

![image 22](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile22.png>)

where W is work done per ’stroke’. We approximate this by:

W = Tedθ ≈ TeΔθ

and we have taken Δθ to be a suitably small value. Note we have used only the duration of one flux pulse to calculate this work.

Finally, we have picked out two starting angles, one in the motoring range and one in the generating range and have plotted instantaneous flux, current and torque. Note that current in the winding is a positive number, but, particularly in generating operation, current may be freewheeling through the diodes back into the power supply, and so this current can appear to be negative to the supply.

30

25

20

Current,A

15

10

5

0 −2 −1.5 −1 −0.5 0 0.5 1 1.5 2

Angle, Radians

- Figure 2: Current vs. position with flux as a parameter
- Figure 3: Torque vs. position with flux as a parameter


Problem Set 9, Problem 1

60

40

20

Torque,N−m

0

−20

−40

−60

−2 −1.5 −1 −0.5 0 0.5 1 1.5 2

Angle, Radians

50

| | | | | | | | |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |


40

30

20

10

AverageTorque

0

−10

−20

−30

−40

−50

−1.6 −1.4 −1.2 −1 −0.8 −0.6 −0.4 −0.2 0 Starting Angle, Radians

- Figure 4: Average torque as a function of pulse start angle


Problem Set 9, Problem 1: Motoring (one pulse only)

- 0

- 0.5

- 1


- 1.5

- 2


Flux,Inductance

−2 −1.5 −1 −0.5 0 0.5 1 1.5 2

30

20

Current

10

0

−2 −1.5 −1 −0.5 0 0.5 1 1.5 2

40

20

Torque

0

−20

−2 −1.5 −1 −0.5 0 0.5 1 1.5 2

Angle

Figure 5: Motoring Operation

Problem Set 9, Problem 1: Generating (one pulse only)

- 0

- 0.5

- 1


- 1.5

- 2


Flux,Inductance

−2 −1.5 −1 −0.5 0 0.5 1 1.5 2

30

20

Current

10

0

−2 −1.5 −1 −0.5 0 0.5 1 1.5 2

20

0

Torque

−20

−40

−2 −1.5 −1 −0.5 0 0.5 1 1.5 2

Angle

Figure 6: Generating Operation

- Problem 2: Damping


The objective here is to understand how to linearize the synchronous machine model, which is decidedly nonlinear (but not pathologically so). We seek a model that looks like this:

2H d2δ dδ

+ B = Te + Tm

![image 23](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile23.png>)

![image 24](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile24.png>)

![image 25](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile25.png>)

ω0 dt2 dt considering only damping from the quadrature axis damper winding. If the torque angle is doing this: { }

δ = δ0Re δ1ejΩt then a damping torque would be produced:

![image 26](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile26.png>)

dδ { jΩt} −B = Re −jΩBδ1e

![image 27](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile27.png>)

dt The damper in question has the following state equation: dψkq

![image 28](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile28.png>)

= −ω0rkqikq dt

![image 29](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile29.png>)

The quadrature axis armature current and q-axis damper currents are:

xkq xaq iq = 2 ψq − 2 ψkq xqxkq − xaq xqxkq − xaq xaq xq ikq = − 2 ψq − 2 ψkq xqxkq − xaq xqxkq − xaq

![image 30](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile30.png>)

![image 31](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile31.png>)

![image 32](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile32.png>)

![image 33](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile33.png>)

A little bit of manipulation is required to coerce the first of these into:

ψq + e′d iq = ′

![image 34](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile34.png>)

xq

where 2

′ xqxkq − xaq xq =

![image 35](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile35.png>)

xkq Then, using the same notation,

xaq ψq xq ψkq ikq − +

![image 36](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile36.png>)

![image 37](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile37.png>)

![image 38](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile38.png>)

![image 39](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile39.png>)

xkq x ′q xkq x ′q if torque angle is varying as postulated above, the variation in flux is:

ψq1 = −v sin δ0δ1 The differential equation for damper flux becomes:

![image 40](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile40.png>)

![image 41](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile41.png>)

dψkq1 rkq xq rkq xaq

+ ω0 ψkq1 = ω0 ψq1 dt xkq xkq xkq x ′q

![image 42](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile42.png>)

![image 43](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile43.png>)

![image 44](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile44.png>)

![image 45](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile45.png>)

![image 46](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile46.png>)

Recognizing the damper time constant:

′ xkq Tkq = Tqo =

![image 47](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile47.png>)

ω0rkq The q- axis short circuit time constant is:

′ ′ x′q Tq = Tqo

![image 48](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile48.png>)

xq The damper winding differential equation becomes, using complex notation:

′ xag jΩTq + 1 ψkq1 = ψq1

( )

![image 49](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile49.png>)

xq This means that the voltage behind q- axis reactance is: ′ xaq xaq2 ψq1 ed1 = − ψkq1 = − ′

![image 50](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile50.png>)

![image 51](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile51.png>)

![image 52](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile52.png>)

xkq xqxkq 1 + jΩTq The quadrature axis current variation is:

ψq1 + e′dq ψq1 xaq2 ψq1

iq1 = ′ = ′ 1 − ′ xq xq xqxkq 1 + jΩTq

![image 53](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile53.png>)

![image 54](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile54.png>)

![image 55](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile55.png>)

![image 56](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile56.png>)

The first-order torque variation (at least the part that has damping in it will be:

- 1 { } v 2 cos2 δ0 xaq2 ψq1

T1 = Re ψdi ∗ = Re 1 −

- 2 q1 2 x ′q xqxkq 1 + jΩTq ′


![image 57](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile57.png>)

![image 58](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile58.png>)

![image 59](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile59.png>)

![image 60](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile60.png>)

![image 61](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile61.png>)

Matching terms, we get the equivalent of the damping coefficient:

⎛ ⎞

- 1 v 2 cos2 δ0 ⎜ x2aq ΩTq′ ⎟

ΩB = ⎝ ( )2⎠

- 2 x ′q xqxkq 1 + ΩTq′


![image 62](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile62.png>)

![image 63](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile63.png>)

![image 64](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile64.png>)

![image 65](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile65.png>)

This at least has the right sign, indicating that there is positive damping, but it does not have the right frequency dependence. It works only for values of ΩTq′ < 1.

- Problem 3: Single Phase Motor


Essentially all of the story is told in the code here. I have set the motor up in the same way for both running and starting conditions. As in class, the starting condition involves this matrix equation:

⎡ ⎤ ⎡ jxφ jxφ ⎤ ⎡ ⎤ V j(x1 + xφ) 0 2 2 Ia ⎢ ⎥ ⎢ −xφ xφ ⎥ ⎢ ⎥ ⎢ V ⎥ ⎢ 0 Ze + j(x1 + xφ) 2 2 ⎥⎢ Ib ⎥

![image 66](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile66.png>)

![image 67](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile67.png>)

![image 68](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile68.png>)

![image 69](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile69.png>)

⎢ ⎣ 0 ⎥⎦ = ⎢ ⎣ jx 2φ x2φ jx2φ + rs2 0 ⎥⎦ ⎢⎣ IF ⎦⎥ 0 jx2φ −2xφ 0 jx2φ + 2r−2s IR

![image 70](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile70.png>)

![image 71](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile71.png>)

![image 72](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile72.png>)

![image 73](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile73.png>)

![image 74](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile74.png>)

![image 75](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile75.png>)

![image 76](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile76.png>)

![image 77](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile77.png>)

The solution consists of evaluating this equation for the full range of slip, asking Matlab to solve it for IF and IR and then getting torque:

r2

p r2 T = |IF|2

− |IR|2

![image 78](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile78.png>)

![image 79](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile79.png>)

![image 80](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile80.png>)

ω s 2 − s The impedance Ze is, respectively, that of a capacitance:

1 Ze =

![image 81](<75825e109686abbd75d3fd638114e7c8_MIT6_685F13_ps11ans_images/imageFile81.png>)

jωc or simply a resistance.

For the ’running’ condition, this same expression can be used, but without the line and column that describe the starting winding. That is, strike the second row and second column of the matrix.

The results are shown in Figure 7

Single Phase Motor: Resistive Single Phase Start 3.5

|Running Capacitive Starting<br><br>Resistive Starting<br><br>|
|---|


Torque,N−m

- 0

- 0.5

- 1

1.5

2

- 2.5

- 3




0 500 1000 1500 2000 2500 3000 3500 Speed, RPM

Figure 7: Split Phase Motor Run and Start

Script for Problem 1

% 6.685 2013 Problem Set 11, Problem 1 % uses ssrmind.m and cur.m

global Ns Nr tho Lmax Lmin Isat

% variables Ns = 6; % number of stator poles Nr = 4; % number of rotor poles Lmax = .30; % maximum inductance Lmin = .075; % minimum inductance

- tho = 9*pi/20; % overlap angle Isat = 5; % saturation current (Kirtley’s trivial model) lam_peak = 2; % operating maximum flux


% first, test inductance procedure dth = pi/1200; % we will see dth again: a small angle theta = -pi/2:dth:pi/2; L = zeros(size(theta)); dL = zeros(size(theta)); for i=1:length(theta),

[L(i), dL(i)] = srmind(theta(i)); end

- figure(1)

- subplot 211 plot(theta, L) title(’Problem Set 9, Problem 1’) ylabel(’Inductance, Hy’) axis([-pi/2 pi/2 0 0.5])
- subplot 212 plot(theta, dL) ylabel(’dL/dtheta’) xlabel(’Angle, Radians’) axis([-pi/2 pi/2 -1 1])


% now we compute current over a range of fluxes lambda = 0.2:0.2:2; % given these values of flux

I = zeros(size(theta)); % placeholders T = zeros(size(theta));

- figure(2) % set up figures for the results clf


hold on

- figure(3) clf hold on


for k = 1:length(lambda), lam = lambda(k); for i = 1:length(theta),

[I(i), T(i)] = cur(L(i), dL(i), lam); end

- figure(2) plot(theta, I)
- figure(3) plot(theta, T)


end

- figure(2) hold off title(’Problem Set 9, Problem 1’) ylabel(’Current, A’) xlabel(’Angle, Radians’) grid on
- figure(3) hold off title(’Problem Set 9, Problem 1’) ylabel(’Torque, N-m’) xlabel(’Angle, Radians’) grid on


% now that we know what is up, we construct a steady state waveform % we use only one pulse of flux theta_s = -pi/2:dth:0; % voltage pulse starts at these locations

- theta_1 = -tho/2:dth:0; % angles of the voltage pulse: start
- theta_2 = 0:dth:tho/2; % and finish theta_v = [theta_1 theta_2]; % array of angles


- lambda_1 = 2*lam_peak/tho .* (theta_1 + tho/2); % flux as a function of angle
- lambda_2 = 2*lam_peak/tho .* (tho/2 - theta_2); % resulting from square voltage pulse lambda_v = [lambda_1 lambda_2]; % this is the flux waveform Tav = zeros(size(theta_s)); % placeholder for average torque for it = 1:length(theta_s); % now sweep over starting angle


gle

Lambda = zeros(size(theta)); % now we must have flux as function of rotor an I_l = zeros(size(theta)); % and current T_l = zeros(size(theta)); % and local torque for il = 1:length(lambda_v), % this sets up flux waveform

end

Lambda(it+il) = lambda_v(il); % which is zero outside this range [I_l(it+il), T_l(it+il)] = cur(L(it+il), dL(it+il), lambda_v(il)); % bingo: all is do

ne

end Tav(it) = (.5*Ns*Nr/pi)*dth*sum(T_l); % and here we take the average

- figure(4) plot(theta_s, Tav) title(’Problem Set 9, Problem 1’) ylabel(’Average Torque’) xlabel(’Starting Angle, Radians’) grid on

% then we pick out a motoring and generating case im = 200;

Lambda = zeros(size(theta)); I_l = zeros(size(theta)); T_l = zeros(size(theta)); for il = 1:length(lambda_v),

Lambda(im+il) = lambda_v(il); [I_l(im+il), T_l(im+il)] = cur(L(im+il), dL(im+il), lambda_v(il));

end

- figure(5)

- subplot 311 plot(theta, L, theta, Lambda) title(’Problem Set 9, Problem 1: Motoring (one pulse only)’) ylabel(’Flux, Inductance’)
- subplot 312 plot(theta, I_l) ylabel(’Current’)
- subplot 313 plot(theta, T_l) ylabel(’Torque’) xlabel(’Angle’)


ig = 450; Lambda = zeros(size(theta)); I_l = zeros(size(theta)); T_l = zeros(size(theta)); for il = 1:length(lambda_v),

Lambda(ig+il) = lambda_v(il); [I_l(ig+il), T_l(ig+il)] = cur(L(ig+il), dL(ig+il), lambda_v(il));

end

- figure(6)


- subplot 311 plot(theta, L, theta, Lambda) title(’Problem Set 9, Problem 1: Generating (one pulse only)’) ylabel(’Flux, Inductance’)
- subplot 312 plot(theta, I_l) ylabel(’Current’)
- subplot 313 plot(theta, T_l) ylabel(’Torque’) xlabel(’Angle’) function [L, dL] = srmind(th)


----------------------

% some horrible programming practice global Ns Nr tho Lmax Lmin Isat % returns VRM inductance %Ns (not used) is number of stator poles %Nr is number of rotor poles %tho is overlap angle % Lmax is max inductance % Lmin is min inductance

thr = 2*pi/Nr; % repetition angle th1 = tho/2; % Overlap angle thd = thr/2-th1*(1-Lmin/Lmax); % angle over which L does not vary! thz = thr/2-th1; % position of zero projection of L thm = mod(th, thr); % angle with respect to primary

- thp = abs(thr/2-thm); % variation angle if thp<thd, % is the angle where L does not vary?


L = Lmin; % then we are at minumum inductance else

L = Lmax*(thp-thz)/th1; % this works because there is no region of max inductance end

% now to get derivative thc1 = th1*(1-Lmin/Lmax); % lower corner thc2 = thr-thc1; % upper corner

dLdt = Lmax/th1; % inductance slope if thm < thc1, % where is angle with respect to corners?

dL = -dLdt; % if less than fiirst corner, slope is negative elseif thm > thc2, % if greater than second corner it is positive

dL = dLdt; else dL = 0; % or in the middle it is constant

end

-------------------------

function [I,T] = cur(L, dL, lam) global Ns Nr tho Lmax Lmin Isat

if lam/L < Isat, I = lam/L; T = .5*I^2 * dL;

else

I = lam/Lmin - Isat*(L/Lmin-1); T = (Isat*I-.5*Isat^2)* dL;

end

Script for Problem 3

% 6.685 Problem Set 11, Problem 3 % single phase motor: starting and running

xm = 98; % magnetizing reactance x1 = 1.25; % stator leakage x2 = 0.75; % rotor leakage

- r1 = 2.0; % stator resistance
- r2 = 1.20; % rotor resistance


v = 120; % RMS stator voltage p = 1; % pole pairs om = 2*pi*60; % radian frequency C = 50e-6; % starting capacitor Ze = 1/(j*om*C); % impedance of starting capacitor zer = 10; % split phase resistance for starting

% first, do the run case

S = logspace(-3, 0, 500); N = (om*60/(2*pi)) .* (1-S);

- Tr = zeros(size(S)); If = zeros(size(S)); Ir = zeros(size(S)); % running torque calculation for k = 1:length(S)

s = S(k); Ar = [j*x1+j*xm+r1 .5*j*xm .5*j*xm;

.5*j*xm j*x2+.5*j*xm+r2/s 0;

.5*j*xm 0 j*x2+.5*j*xm+r2/(2-s)]; V = [v 0 0]’; I = Ar\V; If(k) = I(2); Ir(k) = I(3);

- Tr(k) = (p/om) * (abs(If(k))^2 * r2/s - abs(Ir(k))^2 * r2/(2-s));


end

- Ts = zeros(size(S)); Tsr = zeros(size(S));


% starting torque calculation: Capacitor Start for k = 1:length(S)

s = S(k);

As = [j*x1+j*xm+r1 0 .5*j*xm .5*j*xm; 0 Ze+j*x1+j*xm+r1 -.5*xm .5*xm;

.5*j*xm .5*xm .5*j*xm+r2/s 0;

.5*j*xm -.5*xm 0 .5*j*xm+j*x2+r2/(2-s)]; V = [v v 0 0]’; I = As\V; If(k) = I(3); Ir(k) = I(4);

- Ts(k) = (p/om) * (abs(If(k))^2 * r2/s - abs(Ir(k))^2 * r2/(2-s));


end maxt = max(max(Tr), max(Ts));

- figure(1) plot(N, Tr, N, Ts) title(’Single Phase Motor’) ylabel(’Torque, N-m’) xlabel(’Speed, RPM’) axis([0 3600 0 1.1*maxt]) legend(’Running’, ’Starting’)

% starting torque calculation: Resistance Split Phase Start Zer = 10;

for k = 1:length(S) s = S(k); As = [j*x1+j*xm+r1 0 .5*j*xm .5*j*xm;

0 Zer+j*x1+j*xm+r1 -.5*xm .5*xm;

.5*j*xm .5*xm .5*j*xm+r2/s 0;

.5*j*xm -.5*xm 0 .5*j*xm+j*x2+r2/(2-s)]; V = [v v 0 0]’; I = As\V; If(k) = I(3); Ir(k) = I(4); Tsr(k) = (p/om) * (abs(If(k))^2 * r2/s - abs(Ir(k))^2 * r2/(2-s));

end

%maxt = max(max(Tr), max(Ts));

- figure(2) plot(N, Tr, N, Ts, N, Tsr) title(’Single Phase Motor: Resistive Single Phase Start’) ylabel(’Torque, N-m’) xlabel(’Speed, RPM’) axis([0 3600 0 1.1*maxt]) legend(’Running’, ’Capacitive Starting’, ’Resistive Starting’)


MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

