# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines

Problem Set 1 Solutions September 6, 2013

- Problem 1: If the coil is thin, Inductance is found easily to be:


N2πR2 L = µ0

![image 1](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile1.png>)

h If the coil is not thin, the magnetic field inside will be as shown in Figure 1.

H

z N i h

w

R

Figure 1: Field Intensity vs. Radius Flux linked by a coil filament at radius r is then:

Ni r R − r′ φ(r) = µ0 π (R − w)2 + µ0 2πr′dr′ h R−w w

l

![image 2](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile2.png>)

![image 3](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile3.png>)

In principle, this could be evaluated and then averaged over the coil radius to get inductance. However, it appears (to this calculus duffer) to re-parameterize the problem by assigning x = R − r, the distance from the outside of the coil. Then:

Ni x Hz = x < W

![image 4](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile4.png>)

![image 5](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile5.png>)

h w Ni

= x > w h

![image 6](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile6.png>)

In which case, flux can be found for the region of the coil:

[ l w ′ ] µ0Ni ( ′) x

φ(x) = π(R − w)2 + 2π R − x dx′

![image 7](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile7.png>)

![image 8](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile8.png>)

h x w After some manipulation, this becomes:

µ0πNi 1 2 Rx2 2 x 3

φ(x) = R2 − Rw + w − + h 3 w 3 w

![image 9](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile9.png>)

![image 10](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile10.png>)

![image 11](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile11.png>)

![image 12](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile12.png>)

![image 13](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile13.png>)

then inductance is found by averaging φ over the extent of the coil, and with a few steps of grunge left out:

l w

1

N L =

φ(x)dx

![image 14](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile14.png>)

![image 15](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile15.png>)

i 0 w

2 x3

Rx2

µ0πN2

l W R2 − Rw +

1

w2 −

=

dx hw 0 3 w 3 w

+

![image 16](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile16.png>)

![image 17](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile17.png>)

![image 18](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile18.png>)

![image 19](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile19.png>)

![image 20](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile20.png>)

1 w 2 h 3 R 2 R

µ0πN2R2

4 w

1 −

+

=

![image 21](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile21.png>)

![image 22](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile22.png>)

![image 23](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile23.png>)

![image 24](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile24.png>)

![image 25](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile25.png>)

- Problem 2: With a steady DC current, field along the centerline is simply:


Ni H0 =

![image 26](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile26.png>)

h In the event of a transient, Faraday’s Law can be used: E- · d-ℓ = − ll d

B- · -nda dt

![image 27](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile27.png>)

Taking this integral within the conductive cylinder at radius Rc, this is: 2πRc d (Hi − H0) + πRc2 µ0Hi = 0 σ dt

![image 28](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile28.png>)

![image 29](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile29.png>)

where Hi is the field inside and H0 = Nih is the field outside the shell. The shell time constant is identified:

![image 30](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile30.png>)

µ0σtsRc Ts =

![image 31](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile31.png>)

2 and the differential equation for field is:

d Ts Hi + Hi = Ho dt

![image 32](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile32.png>)

Driven by a step of Ho = Nih u(t),

![image 33](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile33.png>)

Ni − t Hi = 1 − e Ts

![image 34](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile34.png>)

![image 35](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile35.png>)

h This is shown in Figure 2

To find the response of the field inside the shell, see that the symmetrical triangle wave can be expressed as the sum of two waveforms, each consisting of a ramp and a constant value, as shown in Figure 3. This observation allows us to calculate the magnetic field once and then add the same solution, inverted in sign and delayed.

First, we solve the field problem for the first excitation, consisting of a ramp of length T and a slopt of NIhT , followed by a constant value of NIh . During the ramp, since the ramp is the integral of the step, the response is the integral of the step response, and for the period after the end of the ramp, the solution follows a simple first-order response to the steady state field:

![image 36](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile36.png>)

![image 37](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile37.png>)

x 104 Problem 1.2, part 2a

- 0
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- 10


| | | | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |


A/m

0 0.005 0.01 0.015 0.02 0.025 0.03 0.035 0.04 0.045 0.05 time, sec

Figure 2: Step Response

Figure 3: Addition of two waves to form the triangle

[

t ]

t H(t) = H0 τ − 1 0 < t < T H(t) = H0

τ −τ T

− e

![image 38](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile38.png>)

![image 39](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile39.png>)

![image 40](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile40.png>)

T t−T ] τ −τ e− τ

[

1

− T 1 − e t > T

![image 41](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile41.png>)

![image 42](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile42.png>)

![image 43](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile43.png>)

It is straightforward to combine this solution with its inverted and shifted version, and now there are three time regions:

[ t ]

H(t) = H0 τ t − T τ 1 − e−τ 0 < t < T

![image 44](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile44.png>)

![image 45](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile45.png>)

![image 46](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile46.png>)

[ T t−T ] [ t−T ]

H(t) = H0 1 − T τ 1 − e−τ e− τ − H0 t−TT − Tτ 1 − e− τ T < t < 2T

![image 47](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile47.png>)

![image 48](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile48.png>)

![image 49](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile49.png>)

![image 50](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile50.png>)

![image 51](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile51.png>)

![image 52](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile52.png>)

T 2 t−2T

H(t) = H0Tτ 1 − e− τ e− τ 2T < t

![image 53](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile53.png>)

![image 54](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile54.png>)

![image 55](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile55.png>)

This is shown in Figure 4, along with the triangle wave that would be the field were the shell not there.

Finally (for this problem), we must find coil voltage. Since the coil has resistance and links time varying flux, we have:

dλ v(t) = RwI(t) +

![image 56](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile56.png>)

dt

x 104 6.685 Problem 1, Axial Field

- 0

- 1

- 2

- 3

- 4

- 5

- 6

- 7

- 8

- 9

- 10


|Outer<br><br>Inner<br><br>|
|---|


A/m

0 0.005 0.01 0.015 0.02 0.025 0.03 0.035 0.04 Time, Seconds

Figure 4: addition of two waves to form the triangle

Coil resistance is found by Rw = ℓw/σAw. ℓw is total wire length, and it is found my multiplying average wire length by the number of turns:

w ℓw = 2π R − N 2

![image 57](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile57.png>)

Wire area Aw is found by multiplying the coil cross section by space factor and dividing by the number of turns:

hwλa Aw =

![image 58](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile58.png>)

N So coil resistance is

( w)

2π R − 2 N2 Rw =

![image 59](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile59.png>)

![image 60](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile60.png>)

hwλa

To find flux, we can observe that total flux linkage can be expressed as the sum of flux inside of the shell, which we have just calculated, plus flux that would be linked by the inductance that would exist were the region of the shell to be perfectly diamagnetic. That inductance is found by a minor modification of the calculation of inductance above:

µ0πN2 4 w 1 w 2 L0 = R2 − Rc2 − +

![image 61](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile61.png>)

![image 62](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile62.png>)

![image 63](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile63.png>)

![image 64](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile64.png>)

![image 65](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile65.png>)

h 3 R 2 R

To find the rate of change of flux within the shell, we could either differentiate the field we found above or take advantage of the fact that the response to the derivative of a function is the derivative of the response to that function, and note that the derivative of the exciting current is two steps. In either case, we get the derivative of the magnetic field inside the shell:

H˙ (t) = Hd 1 − e−τt 0 < t < T H˙ (t) = Hd 1 − e−Tτ e−t−τT − Hd 1 − e−t−τT T < t < 2T

![image 66](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile66.png>)

![image 67](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile67.png>)

![image 68](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile68.png>)

![image 69](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile69.png>)

T 2 t−2T

H˙ (t) = −Hd 1 − e−τ e− τ 2T < t

![image 70](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile70.png>)

![image 71](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile71.png>)

where Hd is the slope of the magnetic field that would exist in the absence of the shell (the driving field):

NI Hd =

![image 72](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile72.png>)

hT With these fragments, we can calculate voltage:

di

+ λ˙s dt

v(t) = Rwi(t) + L0

![image 73](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile73.png>)

where the derivative of shell linked flux is:

λ˙s(t) = πRc2Nµ0H˙ (t)

The grungy calculations are carried out by a Matlab script that is appended. The three components of voltage are shown in Figure 5 and the final terminal voltage is shown in Figure 6.

For the dimensions given in the problem set, parameters turn out to be:

Resistance 40.8 Ω Inductance L0 (excluding the shell region 1.08 H Inductance L (without the shell) 1.47 H Approximate Inductance (ignoring coil thickness) 1.58 H

- Problem 3 (Note this problem is mis-labeled in the original problem set as Problem 4)


Rotational speed is:

10,000 Ω = 2π × ≈ 1047Radians/sec

![image 74](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile74.png>)

60 and then torque is:

10,000 T = ≈ 9.55N-m

![image 75](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile75.png>)

1047 Rotor volume is

T 9.55 3 VR = = = 4.77 × 10−4 m

![image 76](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile76.png>)

![image 77](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile77.png>)

2τ 10,000 If rotor speed RΩ = 230 m/s, R = .22 m. and then rotor length is: 4.77 × 10−4 ℓ = ≈ .0031m

![image 78](<7c2b5d15deca07ca729b6b30359ad665_MIT6_685F13_ps01ans_images/imageFile78.png>)

π × .222 This is a kind of strange machine! We would probably seek some other morphology...

6.685 Problem 1

600

400

Resitive VoltsInductive

200

0

0 0.005 0.01 0.015 0.02 0.025 0.03 0.035 0.04

2000 1000

0 −1000 −2000

0 0.005 0.01 0.015 0.02 0.025 0.03 0.035 0.04

400 200

InsideShell

0 −200 −400

0 0.005 0.01 0.015 0.02 0.025 0.03 0.035 0.04 Time, Seconds

Figure 5: Components of Voltage

6.685 Problem 1 2000

1500

1000

500

0

−500

−1000

−1500

0 0.005 0.01 0.015 0.02 0.025 0.03 0.035 0.04 Time, Seconds

Figure 6: Coil Terminal Voltage

% 6.685, Fall 2013 Problem Set 1, Problem 2

h = .1; % height R = .2; % coil outer radius w = .01; % coil thickness R_c = .1; % shell radius sig = 6e7; % shell conductivity

- ts = .001; % shell thickness muzero = 4e-7*pi; % permeability of free space N = 1000; % turns in the coil lama = 0.5; % winding factor for the coil
- tt = .01; % transient time tau = R_c*sig*ts*muzero/2; % shell time constant I_0 = 10; fprintf(’Problem 1, part 3 tau = %g\n’, tau)


H_0 =N*I_0/h; % this is the steady state field Hdot_0 = H_0/tt; % this is magnitude of outer field derivative

t = 0:.0001:.04; % going to plot over this range of time

I = zeros(size(t)); Idot = zeros(size(t)); Ha = zeros(size(t)); H = zeros(size(t)); Hdot = zeros(size(t));

for k = 1:length(t); if t(k)<tt, Ha(k) = H_0 * t(k)/tt;

- H(k) = H_0 * (t(k)/tt - (tau/tt)*(1 - exp(-t(k)/tau))); Hdot(k) = Hdot_0 * (1 - exp(-t(k)/tau));
- I(k) = I_0 * t(k)/tt; Idot(k) = I_0/tt;


elseif t(k)<2*tt Ha(k) = H_0*(1-(t(k)-tt)/tt);

- H(k) = H_0 * (1 - exp(-(t(k)-tt)/tau)*(tau/tt)*(1-exp(-tt/tau))...

- -((t(k)-tt)/tt - (tau/tt)*(1-exp(-(t(k)-tt)/tau)))); Hdot(k) = Hdot_0 * ((1 - exp(-tt/tau)) * exp((-t(k)-tt)/tau)...
- -(1 - exp(-(t(k)-tt)/tau)));


- I(k) = I_0 * (1 - (t(k)-tt)/tt); Idot(k) = - I_0/tt;


else

Ha(k) = 0;

- H(k) = H_0*(tau/tt)*exp(-(t(k)-2*tt)/tau)*(1-exp(-tt/tau))^2; Hdot(k) = -Hdot_0 * (1 - exp(-tt/tau))^2 * exp(-(t(k)-2*tt)/tau);


end end

- I(k) = 0; Idot(k) = 0;


% so now plot magnetic field through the shield

- figure(1) plot(t, Ha, t, H) title(’6.685 Problem 1, Axial Field’) ylabel(’A/m’) xlabel(’Time, Seconds’) legend(’Outer’, ’Inner’) % Now get the parameters of the system

% winding resistance Rw = 2*pi*(R-w/2)*N^2/(h*w*lama*sig);

% Inductance of outer part L_0 = (muzero*pi*N^2/h) * (R^2 - R_c^2 - (4/3)*R*w + .5 * w^2);

fprintf(’Winding Resistance = %g Ohms\n’, Rw); fprintf(’Inductance (excluding inside shell = %g H\n’, L_0)

L_t = (muzero*pi*N^2/h) * (R^2 - (4/3)*R*w + .5 * w^2); L_a = (muzero*pi*N^2/h) * R^2;

fprintf(’Inductance, total = %g\n’, L_t); fprintf(’Inductance, Approximate = %g\n’, L_a);

% voltage from flux linkage from inside the shell Vr = Rw .* I; Vl = L_0 .* Idot; Vi = pi*R_c^2 * N * muzero .* Hdot;

V = Vr + Vl + Vi;

- figure(2) plot(t, Vr, t, Vl, t, Vi, t, V); title(’6.685 Problem 1, Voltages’) ylabel(’Volts’) xlabel(’Time, Seconds’) legend(’Resistance’, ’Inductance’, ’Inside Shell’, ’Total’)
- figure(3)


- subplot 311 plot(t, Vr);


- title(’6.685 Problem 1’) ylabel(’Resitive’)
- subplot 312 plot(t, Vl); ylabel(’Inductive’) subplot(313) plot(t, Vi) ylabel(’Inside Shell’) xlabel(’Time, Seconds’)


- figure(4) clf plot(t, V); title(’6.685 Problem 1’) ylabel(’Volts’) xlabel(’Time, Seconds’)


MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

