# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines

Problem Set 9 Solutions November 12, 2011

Problem 1: Large Generator

For reference we leave the original table of parameters here. Machine Rationg 600 MVA Rater Terminal Voltage 22 kV

Synchronous, d- axis reactance xd 2.0 Synchronous, q- axis reactance xq 1.8 Transient, d- axis reactance x′d 0.40 Subtransient, d- axis reactance xd ” 0.20 Subtransient, q- axis reactance xq ” 0.20 Transient, open-circuit time constant Tdo′ 5.0 s Subtransient, open-circuit time constant Tdo ” 0.2 s Subtransient, open-circuit time constant Tqo ” 0.5 s Inertial Constant H 3.0 s Armature Time Constant Ta 0.1 s

- 1. The equal mutuals parameters are computed by inverting these expressions:


xd = xaℓ + xad x ′ d = xaℓ + xad||xfℓ

xd ” = xaℓ + xad||xfℓ||xkdℓ xq = xaℓ + xaq xq ” = xaℓ + xaq ||xkqℓ

Assuming a given value of xaℓ and with a little manipulation, we find the following: xad = xd − xaℓ

x ′d − xaℓ xfℓ = xad ′

![image 1](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile1.png>)

xd − xd 1 xkdℓ = 1

![image 2](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile2.png>)

x − 1 − 1

![image 3](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile3.png>)

![image 4](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile4.png>)

![image 5](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile5.png>)

d ”−xaℓ xad xfℓ xaq = xq − xaℓ

xq ” − xaℓ xkqℓ = xaq

![image 6](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile6.png>)

xq − xq ” Now, the transient time constant is:

′ xfℓ + xad Tdo =

![image 7](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile7.png>)

ω0rf

and the subtransient time constant is:

xkdℓ + xad||xfℓ Tdo ” =

![image 8](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile8.png>)

ω0rkd the q-axis is similar, so the resistances are:

xfℓ + xad rf = ′

![image 9](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile9.png>)

ω0Tdo

xkdℓ + xad||xfℓ rkd =

![image 10](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile10.png>)

ω0Tdo ” xkqℓ + xaq

rdq =

![image 11](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile11.png>)

ω0Tqo ”

These expressions are implemented in two scripts, mi.m and miq.m which are appended and are exercised by another script called p9 2.m which is also appended. The results are, in both per-unit and ohms (referred to the stator: see below):

![image 12](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile12.png>)

>> p9_2 6.685 Problem Set 9, Problem 3, Part 2: Basics Parameter Per Unit Ohms

xad 1.9 1.53 xaq 1.7 1.37 xfl 0.356 0.287 xkdl 0.15 0.121 xkql 0.106 0.0857 rf 0.0012 0.000966 rkd 0.00597 0.00481 rkq 0.00958 0.00773 ra 0.00531 0.00428

- 2. The base impedance is:

V B 2 222 ZB = = ≈ .806Ω

PB 600 The parameters in ordinary units (ohms) are simply the per-unit parameters multiplied by the base.

- 3. The ’classical’ result for this is:

1 − t 1 1 1 −Tt ′ 1 1 − t ia = e Ta − + ′ − e d + − ′ e Td ” cos ωt xd ” xd xd xd xd ” xd

This is plotted on top of the simulation results from the next part.

- 4. The simulation model is fairly straightforward: Assuming that speed does not change much during the simulation, the state equations are:


![image 13](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile13.png>)

![image 14](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile14.png>)

![image 15](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile15.png>)

![image 16](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile16.png>)

![image 17](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile17.png>)

![image 18](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile18.png>)

![image 19](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile19.png>)

![image 20](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile20.png>)

![image 21](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile21.png>)

![image 22](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile22.png>)

![image 23](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile23.png>)

dψd

= ωψq − ω0raid dt

![image 24](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile24.png>)

dψq

= ωψd − ω0raiq dt

![image 25](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile25.png>)

dψkd

= −ω0rkdikd dt

![image 26](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile26.png>)

dψdq

= −ω0rkqikq dt

![image 27](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile27.png>)

dψf

= vf − ω0rf if dt

![image 28](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile28.png>)

During the simulation we need currents which are simple combinations of fluxes: xf xkd − x2ad xad (xad − xf ) xad (xad − xkd) id = ψd + ψkd + ψf

![image 29](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile29.png>)

![image 30](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile30.png>)

![image 31](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile31.png>)

D D D xad (xad − xf ) xdxf − x 2ad xad (xad − xd)

ikd = ψd + ψkd + ψf

![image 32](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile32.png>)

![image 33](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile33.png>)

![image 34](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile34.png>)

D D D xad (xad − xkd) xad (xad − xd) xdxkd − x 2

if = ψd + ψkd + ad ψf D D D

![image 35](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile35.png>)

![image 36](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile36.png>)

![image 37](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile37.png>)

and of course the determinant, which is the denominator of these expressions is:

D = xdxkdxf + 2x3ad − xad2 (xd + xkd + xf )

Finally, we need to have initial conditions. If the machine is initially unloaded and has terminal voltage eaf = 1, the direct- and quadrature- axis fluxes are at the beginning of the fault:

ψd = eaf = 1.0 ψq = 0

ψkd = ψd = 1.0 ψkq = ψq = 0

xfℓ ψf = ψd +

![image 38](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile38.png>)

xad

This fault is simulated using a script appended. the resulting current, and the current from the classical method, are both included in Figure 1.

The difference between the ’simulated’ and ’classical’ calculations are small enough that it is difficult to see in Figure 1. We can take the difference and plot it and do that in Figure 2.

Fault Current: Simulated and Classical 10

| | | | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |


8

6

ia,perunit

4

2

0

−2

0 0.05 0.1 0.15 0.2 0.25 0.3 0.35 0.4 0.45 0.5 Time, s

Figure 1: Phase A Fault Current: Simulated and Classical

Fault Current: Difference between Simulated and Classical

0.15

| | | | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |


0.1

0.05

0

per−unit

−0.05

- −0.1

−0.15

- −0.2 Time, s


0 0.05 0.1 0.15 0.2 0.25 0.3 0.35 0.4 0.45 0.5

Figure 2: Phase A Fault Current: Difference between Simulated and Classical

- 5. The open circuit transient would (if completed) have the final flux equal to ψdo = eaf = ψd + xdid = 2.234


and the transient and subtransient flux quantities are:

ψdo ′ = e q′ = ψd + x d′ id ψdo ” = eqo ” = ψd + xd ”id

ψqo ” = −edo ” = ψq + xq ”iq

then: Values have been computed in the appended script:

Problem Set 9, Problem 1, part 5 Torque Angle = 1.064 Power Factor Angle = 0 D axis flux psid = 0.4856 Q axis flux psiq = -0.8742 D axis current Id= 0.8742 Q axis current Iq = 0.4856 V behind xdp, eqp= 0.8353 V behind sync x eaf= 2.234 V beh xdpp, eqpp = 0.6605 V behind xqpp edpp = -0.9713

ψd = ψdo ” − ψ do ′ e− Tdo t ” + ψdo ′ − ψdo e − T do t ′ + ψdo ψq = ψqo ”e− Tqo t ”

![image 39](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile39.png>)

![image 40](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile40.png>)

![image 41](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile41.png>)

These results are shown in Figure 3

Opening: Voltages Behind Subtransient Reactances 2.5

2

eqpp,per−unit

1.5

1

0.5

0 1 2 3 4 5 6 7 8 9 10

0

−0.2

edpp,per−unit

−0.4

−0.6

- −0.8
- −1 0 1 2 3 4 5 6 7 8 9 10


Time, s

Figure 3: Voltage Behind Subtransient Reactance: Open

- 6. The synchronous, transient and ’fictitious transient’ torque angle curves are:


veaf v2 1 1 Tsynchronous = − xd sin δ − 2 xq − xd sin2δ ve ′q v2 1 1 Ttransient = − x′d sin δ − 2 xq − x′ d sin2δ ve ′ q Tfictitious = − ′ sin δ xd

![image 42](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile42.png>)

![image 43](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile43.png>)

![image 44](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile44.png>)

![image 45](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile45.png>)

![image 46](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile46.png>)

![image 47](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile47.png>)

![image 48](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile48.png>)

![image 49](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile49.png>)

![image 50](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile50.png>)

Values for the important parameters were calculated in conjunction with Problem 6. The results are plotted in Figure 4.

Per−Unit

Torque−Angle Curves

Synchronous

Transient

Phony

- 0

- 0.5

- 1

1.5

2

- 2.5

- 3




0 0.5 1 1.5 2 2.5 3 3.5 Radians

Figure 4: Torque-Angle Curves

- 7. Steady state operation is found with reference to Figure 5. This should look familiar, with the addition of a little piece that represents voltage produced by armature resistance. Direct and quadrature axis fluxes are related to the voltage ’inside’ this resistance: Vi = V + raia. Then the normal rules apply. There is a voltage on the qaxis: e1 = Vi + jxqia and that sets the torque angle: δ = angle(e1). Then, as normal, id = ia sin(δ + ψ) and iq = ia cos(δ + ψ). Once we have δ, we can also find the fluxes. Noting the angle of the internal voltage: α = angle(Vi), and with reference to the figure, ψd = |Vi|cos(δ + α) and −ψq = |Vi|sin(δ + α).


x i

x I d d

q q

e

1 q−axis

j X I

q

ψ

d

I

q

δ

ψ

V

raI

I

ψ

− q

Id

d−axis

Figure 5: Steady State Operation

Now: the voltage behind synchronous reactance is eaf = ψd + xdid = xadif0 and this fixes the value of field current and voltage: vf = rf if0. In turn, field winding flux must be ψf = (xad + xfℓ)if0 = xf if0 Finally, we need to find the fluxes linked by the ’damper’ windings, and these are simply ψkd = ψd + xaℓid and ψkq = xxaq

ψq . And in steady state, we have found δ and ω = ω0.

![image 51](<ee954276168ad9682113ab26969c7743_MIT6_685F13_ps09ans_images/imageFile51.png>)

q

Problem Set 9, Steady State Operation psid = 0.789533 psiq = -0.621035 psikd = 0.883392 psikq = -0.586533 psif = 1.3834 delta = 0.663726 Torque = 0.855305

V Field = 0.00168

These are the five state variables as initial conditions. To prove that we have it right, we can simulate the machine. The script for this is appended. Note that the simulation does seem to show some odd oscillation. It is not too difficult to determine that this odd oscillation, which is indeed quite small, is affected by the integration scheme (ode23 or ode45) and by the error tolerance limits that can be set to govern operation of the integration, so we can conclude that our even seeing this is an artifact of the error limits set by MATLAB. See figure 6.

0.7

anglespeed

0.65

0.6

0 0.01 0.02 0.03 0.04 0.05 0.06 0.07 0.08 0.09 0.1

450

400

350

0 0.01 0.02 0.03 0.04 0.05 0.06 0.07 0.08 0.09 0.1

Field

- 0

- 1


q damper d damper

fluxes

q armature d armature

−1

0 0.01 0.02 0.03 0.04 0.05 0.06 0.07 0.08 0.09 0.1 Time, sec

Figure 6: Steady State Operation

- 8. The last part of this is synchronization out of phase by 20 degrees. This requires the full, seven state simulation, and we can use the same integration routine we used in the previous part. The initial conditions are the same as for the fault simulation, with the


added valuse of δ0 = π/9 and ω0. Of course, mechanical torque must be set to zero. The results are shown in Figures 7 through 9.

x 104 Problem Set 9, Problem 3, Part 9 Current 5

| | | | | | |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |


- A
- B
- C


4

3

2

1

Amperes

0

- −1
- −2
- −3
- −4
- −5


0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1

Time, sec

Figure 7: Synchronizing out of Phase: Phase Currents

x 106 Problem Set 9, Problem 3, Part 9 Torque

- 0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1

2

- 1


0

- −1
- −2
- −3
- −4
- −5 Time, sec


N−m

Figure 8: Synchronizing out of Phase: Torque

Problem Set 9, Problem 3, Part 9 Angle

0.35

0.3

0.25

0.2

0.15

Delta,radians

0.1

0.05

0

−0.05

−0.1

−0.15

0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 Time, sec

1

Figure 9: Synchronizing out of Phase: Angle

% 6.685 Problem Set 9, Problem 1, basic calculator ps9params % this gets the parameters

% the following two calls generate the internal stuff

[xad xkdl xfl rkd rf] = mi(xd, xdp, xdpp, tdop, tdopp, xl, omz); [xaq xkql rkq] = miq(xq, xqpp, tqopp, xl, omz); Zb = Vb^2/Pb; ra = .5*(xdpp+xqpp)/(omz*ta); fprintf(’6.685 Problem Set 9, Problem 3, Part 2: Basics\n’); fprintf(’Parameter Per Unit Ohms\n’); fprintf(’ xad %10.3g %10.3g\n’,xad,xad*Zb); fprintf(’ xaq %10.3g %10.3g\n’,xaq,xaq*Zb); fprintf(’ xfl %10.3g %10.3g\n’,xfl,xfl*Zb); fprintf(’ xkdl %10.3g %10.3g\n’,xkdl,xkdl*Zb); fprintf(’ xkql %10.3g %10.3g\n’,xkql,xkql*Zb); fprintf(’ rf %10.3g %10.3g\n’,rf,rf*Zb); fprintf(’ rkd %10.3g %10.3g\n’,rkd,rkd*Zb); fprintf(’ rkq %10.3g %10.3g\n’,rkq,rkq*Zb); fprintf(’ ra %10.3g %10.3g\n’,ra, ra*Zb);

------------------------

% 6.685 Fall 2013 % Parameters for Problem Set 9, Problem 3: % This is ps9params.m

xd=2.0; % synchronous d- axis reactance xq=1.8; % synchronous q- axis reactance xdp = .4; % transient (d-axis) reactance xdpp = .2; % subtransient d- axis reactance xqpp = .2; % subtransient q- axis reactance tdop = 5; % transient (open circuit) time constant tdopp = .2; % subtransient d- axis time constant tqopp = .5; % subtransient q- axis time constant xl = .1; % armature leakage reactance omz = 60*2*pi; % base frequency H = 3; % rotor inertia constant ta = .1; % armature time constant psi=0; % power factor angle Pb = 600e6; % base power (rating) Vb = 22e3; % base voltage (rating) p=1; % number of pole pairs

------------------------

% 6.685 Fall 2011 % Problem Set 9, Problem 3, parts 3 and 4

global ydd ydk ykd ydf yff yqq yqk ykf ykq rf rkd rkq omz ra vf ps9params t0 = 0; tf = .5; [xad xkdl xfl rkd rf] = mi(xd, xdp, xdpp, tdop, tdopp, xl, omz); xkd = xad + xkdl; xf = xad + xfl; xmd = [xd xad xad; xad xkd xad; xad xad xf]; ymd = inv(xmd); [xaq xkql rkq] = miq(xq, xqpp, tqopp, xl, omz); xkq = xaq + xkql; xmq = [xq xaq; xaq xkq]; ymq = inv(xmq); ydd = ymd(1,1); ydk = ymd(1,2); ykd = ymd(2,2); ydf = ymd(1,3); yff = ymd(3,3); ykf = ymd(2,3); yqq = ymq(1,1); yqk = ymq(1,2); ykq = ymq(2,2); ra = .5*(xdpp+xqpp)/(omz*ta); vf = rf/xad; % flux vector is [psid psiq psikd psikq psif] psi0 = [1 0 1 0 1+xfl/xad]; dt = (tf-t0)/1024; time = t0:dt:tf; [t,psi] = ode23(’sf’,time, psi0);

id = ydd .* psi(:,1) + ydk .* psi(:,3) + ydf .* psi(:,5); iq = yqq .* psi(:,2) + yqk .* psi(:,4);

a = 2*pi/3; ia = id .* cos (omz .* t) - iq .* sin (omz .* t); ib = id .* cos (omz .* t - a) - iq .* sin (omz .* t - a); ic = id .* cos (omz .* t + a) - iq .* sin (omz .* t + a); iff = ydf .* psi(:,1) + ykf .* psi(:,3) + yff .* psi(:,5); ikd = ydk .* psi(:,1) + ykd .* psi(:,2) + ykf .* psi(:,3);

% here is the fault current done by ’classical’ calculation tdp = tdop*xdp/xd;

tdpp = tdopp*xdpp/xdp; iac = (1/xdpp).* exp(-t ./ ta) - (1/xd + (1/xdp-1/xd) .* exp(-t ./ tdp) ...

+ (1/xdpp - 1/xdp) .* exp(-t ./ tdpp)) .* cos(omz .* t);

- figure(1) clf plot(t, ia, t, iac) title(’Fault Current: Simulated and Classical’); ylabel(’ia, per unit’); xlabel(’Time, s’); grid on
- figure(2) clf plot(t, ia-iac) title(’Fault Current: Difference between Simulated and Classical’) ylabel(’per-unit’) xlabel(’Time, s’) grid on


----------------------------

% model elements from terminal parameters function [xad, xkd, xf, rkd, rf] = mi(xd, xdp, xdpp, tdop, tdopp, xl, omz) xad = xd - xl; xf = xad * (xdp - xl) / (xad - xdp + xl); xkd = 1/(1/(xdpp-xl) - 1/xad - 1/xf); rf = (xf+xad)/(omz * tdop); rkd = (xkd + xad*xf/(xad+xf))/(omz*tdopp);

-----------------------------

% model elements from terminal parameters

function [xaq, xkq, rkq] = miq(xq, xqpp, tqopp, xl, omz) xaq = xq - xl; xkq = xaq*(xqpp - xl)/(xaq-xqpp+xl); rkq = (xaq+xkq)/(omz*tqopp);

------------------------------

% 6.685 Fall 2011 % Problem Set 9, Problem 3, parts 3 and 4

global ydd ydk ykd ydf yff yqq yqk ykf ykq rf rkd rkq omz ra vf ps9params t0 = 0; tf = .5;

[xad xkdl xfl rkd rf] = mi(xd, xdp, xdpp, tdop, tdopp, xl, omz); xkd = xad + xkdl; xf = xad + xfl; xmd = [xd xad xad; xad xkd xad; xad xad xf]; ymd = inv(xmd); [xaq xkql rkq] = miq(xq, xqpp, tqopp, xl, omz); xkq = xaq + xkql; xmq = [xq xaq; xaq xkq]; ymq = inv(xmq); ydd = ymd(1,1); ydk = ymd(1,2); ykd = ymd(2,2); ydf = ymd(1,3); yff = ymd(3,3); ykf = ymd(2,3); yqq = ymq(1,1); yqk = ymq(1,2); ykq = ymq(2,2); ra = .5*(xdpp+xqpp)/(omz*ta); vf = rf/xad; % flux vector is [psid psiq psikd psikq psif] psi0 = [1 0 1 0 1+xfl/xad]; dt = (tf-t0)/1024; time = t0:dt:tf; [t,psi] = ode23(’sf’,time, psi0);

id = ydd .* psi(:,1) + ydk .* psi(:,3) + ydf .* psi(:,5); iq = yqq .* psi(:,2) + yqk .* psi(:,4);

a = 2*pi/3; ia = id .* cos (omz .* t) - iq .* sin (omz .* t); ib = id .* cos (omz .* t - a) - iq .* sin (omz .* t - a); ic = id .* cos (omz .* t + a) - iq .* sin (omz .* t + a); iff = ydf .* psi(:,1) + ykf .* psi(:,3) + yff .* psi(:,5); ikd = ydk .* psi(:,1) + ykd .* psi(:,2) + ykf .* psi(:,3);

% here is the fault current done by ’classical’ calculation tdp = tdop*xdp/xd; tdpp = tdopp*xdpp/xdp; iac = (1/xdpp).* exp(-t ./ ta) - (1/xd + (1/xdp-1/xd) .* exp(-t ./ tdp) ...

+ (1/xdpp - 1/xdp) .* exp(-t ./ tdpp)) .* cos(omz .* t);

- figure(1) clf plot(t, ia, t, iac)


title(’Fault Current: Simulated and Classical’); ylabel(’ia, per unit’); xlabel(’Time, s’); grid on

- figure(2) clf plot(t, ia-iac) title(’Fault Current: Difference between Simulated and Classical’) ylabel(’per-unit’) xlabel(’Time, s’) grid on


----------------------------

function dpsi = sf(t, psi);

global ydd ydk ykd ydf yff yqq yqk ykf ykq rf rkd rkq omz ra vf

psid = psi(1); psiq = psi(2); psikd = psi(3); psikq = psi(4); psif = psi(5);

id = ydd * psid + ydk * psikd + ydf * psif; ikd = ydk * psid + ykd * psikd + ykf * psif; iff = ydf * psid + ykf * psikd + yff * psif;

iq = yqq * psiq + yqk * psikq; ikq = yqk * psiq + ykq * psikq;

- psidot1 = omz*psiq - omz*ra*id;
- psidot2 = -omz*psid - omz*ra*iq;
- psidot3 = -omz*rkd*ikd;
- psidot4 = -omz*rkq*ikq;
- psidot5 = omz*vf - omz*rf*iff; dpsi = [psidot1 psidot2 psidot3 psidot4 psidot5]’;


----------------------------

% 6.685 Electric Machines % Problem Set 9 Problem 3, part 5: Open Circuit voltage

ps9params

% Establish operating point

delt = atan((xq*cos(psi))/(1+sin(psi))); psid = cos(delt); psiq = - sin(delt); id = sin(delt+psi); iq = cos(delt+psi);

eqopp = psid + xdpp * id; eqop = psid + xdp * id; edopp = psiq - xqpp * iq; eaf = psid + xd * id;

t = .01:.01:5; eqpp = (eqopp-eqop) .* exp(-t ./ tdopp) ...

+ (eqop - eaf) .* exp(-t ./ tdop) + eaf; edpp = edopp .* exp(-t ./ tqopp);

- figure(3) clf


- subplot 211 plot(t,eqpp); title(’Opening: Voltages Behind Subtransient Reactances’); ylabel(’eqpp, per-unit’); grid on
- subplot 212 plot(t, edpp); xlabel(’Time, s’); ylabel(’edpp, per-unit’); grid on


fprintf(’Problem 9.3, Part 7\n’) fprintf(’Torque Angle = %10.4g Power Factor Angle = %10.4g\n’, delt, psi) fprintf(’D axis flux psid = %10.4g Q axis flux psiq = %10.4g\n’, psid, psiq) fprintf(’D axis current Id= %10.4g Q axis current Iq = %10.4g\n’, id, iq) fprintf(’V behind xdp, eqp= %10.4g V behind sync x eaf= %10.4g\n’, eqop, eaf) fprintf(’V beh xdpp, eqpp = %10.4g V behind xqpp edpp = %10.4g\n’, eqopp, edopp)

--------------------------

% 6.685 Fall 2011 % Problem Set 9, Problem 3 part 6: torque-angle curves ps9params

% Establish operating point (rated load, unity pf) % We are assuming a generator and the associated odd

% sign conventions

delt = atan((xq*cos(psi))/(1+sin(psi))); % torque angle psid = cos(delt); % fluxes on d- and q- axes psiq = - sin(delt);

- id = sin(delt+psi); % these are generator convention currents! iq = cos(delt+psi);

eqop = psid + xdp * id; % voltage behind transient reactance eaf = psid + xd * id; % voltage behind synchronous reactance

- d = 0:pi/100:pi; % plot over this range of angle


tesync = (eaf/xd) .* sin(d) + .5*(1/xq - 1/xd) .* sin(2 .* d); tetrans = (eqop/xdp) .* sin(d) + .5*(1/xq - 1/xdp) .* sin(2 .* d); tefict = (eqop/xdp) .* sin(d);

- figure(4) clf plot(d, tesync, d, tetrans, d, tefict) title(’Torque-Angle Curves’); xlabel(’Radians’); ylabel(’Per-Unit’); grid on legend(’Synchronous’, ’Transient’, ’Phony’)


----------------------------

% 6.685 homework set 9, Problem 3, part 8 % initial conditions for steady operation

global ydd ydk ykd ydf yff yqq yqk ykf ykq rf rkd rkq omz ra vf H Tm yado ydo yfo xkq

ps9params % get the starting point parameters p9_2 % and this does the early part

% note some things will get reset % (see immediately below for % example)

pf = .85; % power factor vt = 1; % terminal voltage ia = 1; % terminal current magnitude psi = acos(pf); % power factor angle i_a = ia*(pf - j*sin(psi)); % as a complex vector v_i = vt + ra*i_a; % this is the internal voltage vector vi = abs(v_i); % this is the absolute value of internal voltage ai = angle(v_i); % and this is the angle of the internal voltage

e_1 = v_i + j*i_a*xq; % the voltage that defines the q axis e1 = abs(e_1); delta = angle(e_1); % and this is the phase angle id = ia*sin(delta + psi); % this is direct axis current iq = ia*cos(delta + psi); % and this is quadrature axis current vq = vi*cos(delta - ai); % q axis component of that internal voltage vd = vi*sin(delta - ai); % d axis component eaf = vq + id*xd; % voltage behind synchronous reactance i_f = eaf/xad; % steady field current vf = i_f*rf; % exciter voltage psid0 = vq; % fluxes are -90 degrees rotated from internal voltage psiq0 = -vd; psikd0 = psid0 + id*xl; % same as flux on the magnetizing inductance psikq0 = psiq0 + iq*xl; % this is the same too psif0 = psikd0 + xfl*i_f; % flux initial condition

s

Tm = psid0*iq-psiq0*id; % generating torque

fprintf(’Problem Set 11, Steady State Operation\n’) fprintf(’psid = %g\n’, psid0) fprintf(’psiq = %g\n’, psiq0) fprintf(’psikd = %g\n’, psikd0) fprintf(’psikq = %g\n’, psikq0) fprintf(’psif = %g\n’, psif0) fprintf(’delta = %g\n’, delta) fprintf(’Torque = %g\n’, Tm) fprintf(’V Field = %g\n’, vf)

% now precompute some stuff used by the simulation % direct axis xkd = xad + xkdl; xf = xad + xfl; xmd = [xd xad xad; xad xkd xad; xad xad xf]; ymd = inv(xmd); % quadrature axis xkq = xaq + xkql; xmq = [xq xaq; xaq xkq]; ymq = inv(xmq); ydd = ymd(1,1); ydk = ymd(1,2); ykd = ymd(2,2); ydf = ymd(1,3); yff = ymd(3,3); ykf = ymd(2,3); yqq = ymq(1,1);

yqk = ymq(1,2); ykq = ymq(2,2); xdo = [xkd xad; xad xf]; ydop = inv(xdo); ydo = ydop(1,1); yado = ydop(1,2); yfo = ydop(2,2); % Establish operating point to start

% initial state vector is [psikd psikq psif om delt] x0 = [psid0 psiq0 psikd0 psikq0 psif0 omz delta];

timeo = 0:.00001:.1;

%[tb,xb] = ode45(’steadydelt’, timeo, x0, newopts); If higher fidelity is %needed [tb,xb] = ode45(’steadydelt’, timeo, x0);

figure(1)

- subplot 311 plot(tb, xb(:,7)); ylabel(’angle’) ma = max(xb(:,7)); na = min(xb(:,7)); axis([0 .1 .9*na 1.1*ma]);
- subplot 312 plot(tb, xb(:,6)); ylabel(’speed’) ma = max(xb(:,6)); na = min(xb(:,6)); axis([0 .1 .8*na 1.2*ma]);
- subplot 313 plot(tb, xb(:,5), tb, xb(:,4), tb, xb(:,3), tb, xb(:,2), tb, xb(:,1)) ylabel(’fluxes’) axis([0 .1 -1.5 1.5]); legend(’Field’, ’q damper’, ’d damper’, ’q armature’, ’d armature’) xlabel(’Time, sec’)


--------------------------

function dpsi = steadydelt(t, psi);

global ydd ydk ykd ydf yff yqq yqk ykf ykq rf rkd rkq omz ra vf H Tm yado ydo yfo xkq

psid = psi(1); psiq = psi(2);

psikd = psi(3); psikq = psi(4); psif = psi(5); om = psi(6); delta = psi(7);

id = ydd * psid + ydk * psikd + ydf * psif; ikd = ydk * psid + ykd * psikd + ykf * psif; iff = ydf * psid + ykf * psikd + yff * psif;

iq = yqq * psiq + yqk * psikq; ikq = yqk * psiq + ykq * psikq;

- te = psid*iq - psiq*id;

psidot1 = om*psiq - omz*ra*id + omz*sin(delta); psidot2 = -om*psid - omz*ra*iq + omz*cos(delta); psidot3 = -omz*rkd*ikd; psidot4 = -omz*rkq*ikq; psidot5 = omz*vf - omz*rf*iff; omdot = (omz/(2*H)) * (Tm+te); ddot = om-omz;

dpsi = [psidot1 psidot2 psidot3 psidot4 psidot5 omdot ddot]’;

% 6.685 Fall 2011 % synchronizing out of phase by 20 degrees = pi/9;

global ydd ydk ykd ydf yff yqq yqk ykf ykq rf rkd rkq omz ra vf H Tm yado ydo yfo xkq

ps9params % to get stuff into the environment p9_2 % some more stuff t0 = 0;

- tf = 1.0; Npoints = 10000; [xad xkdl xfl rkd rf] = mi(xd, xdp, xdpp, tdop, tdopp, xl, omz); xkd = xad + xkdl; xf = xad + xfl; xmd = [xd xad xad; xad xkd xad; xad xad xf]; ymd = inv(xmd); [xaq xkql rkq] = miq(xq, xqpp, tqopp, xl, omz); xkq = xaq + xkql; xmq = [xq xaq; xaq xkq]; ymq = inv(xmq);


------------------------

ydd = ymd(1,1); ydk = ymd(1,2); ykd = ymd(2,2); ydf = ymd(1,3); yff = ymd(3,3); ykf = ymd(2,3); yqq = ymq(1,1); yqk = ymq(1,2); ykq = ymq(2,2); ra = .5*(xdpp+xqpp)/(omz*ta); vf = rf/xad; % flux vector is [psid psiq psikd psikq psif omz deltz] deltaz=pi/9; % 20 degrees! psi0 = [1 0 1 0 1+xfl/xad omz deltaz]; Tm = 0; dt = (tf-t0)/Npoints; time = t0:dt:tf; [t,psi] = ode23(’steadydelt’,time, psi0);

psid = psi(:,1); psiq = psi(:,2); psikd = psi(:,3); psikq = psi(:,4); psif = psi(:,5); om = psi(:,6); delt = psi(:,7);

id = ydd .* psid + ydk .* psikd + ydf .* psif; iq = yqq .* psiq + yqk .* psikq;

a = 2*pi/3; ia = id .* cos (omz .* t + delt) - iq .* sin (omz .* t + delt); ib = id .* cos (omz .* t - a+ delt) - iq .* sin (omz .* t - a + delt); ic = id .* cos (omz .* t + a+ delt) - iq .* sin (omz .* t + a + delt);

iff = ydf .* psid + ykf .* psikd + yff .* psif; ikd = ydk .* psid + ykd .* psikd + ykf .* psif;

te = psid .* iq - psiq .* id;

% now convert to ordinary variables

IB = Pb/(sqrt(3)*Vb); Tb = p*Pb/omz;

Ia = IB .* ia; Ib = IB .* ib; Ic = IB .* ic; Torque = te .* Tb;

- figure(1) plot(t, Ia, t, Ib, t, Ic); title(’Problem Set 9, Problem 3, Part 9 Current’) ylabel(’Amperes’) xlabel(’Time, sec’) legend(’A’, ’B’, ’C’) grid on
- figure(2) plot(t, Torque) title(’Problem Set 9, Problem 3, Part 9 Torque’) ylabel(’N-m’) xlabel(’Time, sec’) grid on
- figure(3) clf plot(t, delt) title(’Problem Set 9, Problem 3, Part 9 Angle’) ylabel(’Delta, radians’) xlabel(’Time, sec’) grid on
- figure(4) clf plot(t, psi(:,6)-omz) title(’Problem Set 9, Problem 3, Part 9 Differential Speed’) ylabel(’Slip, radians/second’) xlabel(’time, sec’) grid on


MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

