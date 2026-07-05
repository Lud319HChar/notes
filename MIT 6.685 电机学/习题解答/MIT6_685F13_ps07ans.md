# Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines

Problem Set 7 Solutions October 23, 2013

- Problem 1: Induction Motor


The story here is told by the script, attached, that does all of the heavy lifting. Look at Figure 1 that shows the equivalent circuit for the machine. Note that the core loss is represented by a resistive element. More on that in a few lines.

I t I

R 2

X1 X2

1

+

R

2 s

Rc Xm

V

−

Figure 1: Induction Motor Equivalent Circuit For each point of operation, the impedance of the core is:

And then the air-gap impedance is:

Zc = Rc||jXm

R2 Zag = Zc|| jX2 +

![image 1](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile1.png>)

s Total machine impedance is:

Zt = R1 + jX1 + Z)ag Voltage across the core resistance and magnetizing reactance is:

Zag Vc = V

![image 2](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile2.png>)

Zt Terminal current is:

V It =

![image 3](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile3.png>)

Zt And rotor current is found from a simple current divider:

Zc I2 = It

![image 4](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile4.png>)

Zc + jX2 + R s2

![image 5](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile5.png>)

Air-gap power is:

R2 Pag = 3|I2|2 s

![image 6](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile6.png>)

Terminal input power is:

Pin = 3Re {V It∗ }

Now: there are a few ad-hoc and heuristic ways we handle certain loss elements. One is ’stray’ loss, which may be estimated by considering space harmonic parasitic circuits (you will see this in Problem Set 8). For now, it is appropriate to simply treat stray loss as drag. Thus mechanical output power is:

Pm = Pag (1 − s) (1 − fs) where fs is the ’stray loss factor’, which here is 2.5%.

Now: to handle core loss, we treat it as a resistance. The issue is that this is not actually a linear element, and variations of frequency and voltage across the core will affect the value of that resistance. For our purposes, we see that core loss can be represented as:

3|Vc|2 3V 2 f 2 B 2 3V 2 f 1.8 B 2.2 Pc = = 0 = 0

![image 7](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile7.png>)

![image 8](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile8.png>)

![image 9](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile9.png>)

![image 10](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile10.png>)

![image 11](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile11.png>)

![image 12](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile12.png>)

![image 13](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile13.png>)

Rc Rc f0 B0 R0 f0 B0

Where the quantities subscripted ’0’ are base elements. The value to be used for core resistance is then:

f −0.2 B 0.2 Rc = R0

![image 14](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile14.png>)

![image 15](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile15.png>)

f0 B0 Then, noting that

V f B

=

![image 16](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile16.png>)

![image 17](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile17.png>)

![image 18](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile18.png>)

V0 f0 B0 We have a value to use for core resistance:

V 0.2 f −0.4 Rc = R0

![image 19](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile19.png>)

![image 20](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile20.png>)

V0 f0

Since the voltage across the core element is a function of voltage, we can use an iterative approach: a simple gaussian iteration to find the actual core voltage. Some value for core resistance is used to find voltage, that voltage is used to find a new value for core resistance, and the process is repeated until two successive values of resistance are within some small tolerance. For details on this, see the script that is appended. Torque-speed and power-speed curves for Problem 1 are shown in Figures 2 and 3.

To find data on operation over a range of mechanical load, we first find the values of slip for the lower and upper values of that load and cross plot, as is shown in Figure 4.

6.685 Problem Set 7, Problem 1

12000

| | | | | | | | | |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |


10000

8000

Torque,N−m

6000

4000

2000

0

0 100 200 300 400 500 600 700 800 900

Speed, RPM

- Figure 2: Induction Motor Torque vs. Speed, Base Frequency

x 105 6.685 Problem Set 7, Problem 1

| | | | | | | | | |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |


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


OutputPower,W

0 100 200 300 400 500 600 700 800 900 Speed, RPM

- Figure 3: Induction Motor Power vs. Speed, Base Frequency


6.685 Problem Set 7, Problem 1 0.95

0.9

0.85

PerUnit

0.8

eff

pf

0.75

0.7

0.5 1 1.5 2 2.5 3 3.5 4 Power, watts

x 105

Figure 4: Efficiency and Power Factor, Base Frequency, Varying Load

- Problem 2 This problem asks for operation over a range of frequencies. The first part of this is similar to the first part of the first problem, but requires that the reactances be corrected for actual frequency:


f X1 = X1b

![image 21](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile21.png>)

f0 f

X2 = X2b

![image 22](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile22.png>)

f0

f Xm = Xmb

![image 23](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile23.png>)

f0

Core resistance is handled as in the first problem. Torque-speed curves for the several frequencies cited are shown in Figure 5

6.685 Problem Set 7, Problem 2 12000

10000

8000

Torque,N−m

6000

4000

2000

0

0 200 400 600 800 1000 1200 1400 1600 1800

Speed, RPM

Figure 5: Torque-Speed Curves at Several Frequencies

Finally, all of the techniques described are used to estimate efficiency and machine power factor for a volts/Hz drive application. Note the odd looking kink at the point where the system goes from volts/Hz to constant voltage.

6.685 Problem Set 7, Problem 2 175 kW

0.9

eff

pf

0.8

0.7

0.6

PerUnit

0.5

0.4

0.3

0.2

0.1

400 600 800 1000 1200 1400 1600 1800 2000 Speed, RPM

Figure 6: Adjustable Speed Drive Performance

- Problem 3 This is just an exercise in using MATLAB to do a complex calculation and plotting the result. For a bar with width w and height h, the impedance is:


1 1 + j h Zb = coth (1 + j)

![image 24](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile24.png>)

![image 25](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile25.png>)

![image 26](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile26.png>)

w σδ δ where the skin depth is: √

![image 27](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile27.png>)

δ = 2ωµ0σ

and σ is material conductivity. The slot top contribues an additional reactive impedance:

d Zt = jωµ0

![image 28](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile28.png>)

u where d is the radial height of the slot top (depression) and u is the top width.

Total impedance is Zs = Zb + Zt. This is plotted in magnitude-angle format in Figure 7 and in real and reactive form in Figure 8. For reference and for ’idiot check’, the values of resistance and reactance are included as dotted lines. As expected, the low frequency limits of both resistance and reactance match. Note the actual reactance is always a bit below the limit, and the actual resistance is always above the limit.

Slot Impedance

- 10−1

10−5

10−4

10−3

- 10−2


|Bar Slot<br><br>|
|---|


Ohms/meter

100 101 102 103

- 0

- 0.5

- 1


- 1.5

- 2


radians

100 101 102 103

Hz

Figure 7: Slot Impedance: Magnitude-angle

Finally, we insert this into the machine model of Problem 1. To do this, we first of all compute the resistance and reactance of the slot per unit length if it were not affected by diffusion:

1 R20 =

![image 29](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile29.png>)

whσ

hd 1 h X20 = ωµ0 +

![image 30](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile30.png>)

![image 31](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile31.png>)

![image 32](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile32.png>)

wd 3 w

Slot Impedance

- 10−1
- 10−2
- 10−3
- 10−4
- 10−5 Hz


|Resistance<br><br>Bar Reactance Slot Reactance<br><br>R, freq ind X, freq ind<br><br>|
|---|


Ohms/meter

100 101 102 103

Figure 8: Slot Impedance: Real and Reactive

Then, using the computation for slot impedance per unit length, and calling that Zs, and using R2z and X2z as the base values used in Problem 1, we have:

R2z R2 = Re{Zs} R20

![image 33](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile33.png>)

X2z X2 = 0.2X2z + 0.8Im{Zs} sX20

![image 34](<545fb7b3d497bf8d11c039d5e0f54b35_MIT6_685F13_ps07ans_images/imageFile34.png>)

The second of the two expressions relates to the fact that reactance on the armature side of the air-gap is 1/s times the imaginary part of the imaginary part of slot impedance.

The resulting torque-speed curve is compared with the frequency independent parameter torque-speed curve in Figure 9. Note that this shows an effect far more dramatic than one would expect in a real machine (5 cm is a really deep bar). The peak torque is impacted both by an increase in resistance and by a reduction in reactance.

6.685 Problem Set 7, Problem 3

14000

12000

10000

Deep Bar

8000

Torque,N−m

Frequency Independent

6000

4000

2000

0

0 100 200 300 400 500 600 700 800 900 Speed, RPM

Figure 9: Torque-Speed Curve with Deep Rotor Bars

% 6.685 Problem Set 7, Problem 1 (2013) % this is a 450 kW induction motor

V = 600/sqrt(3); % line-neutral voltage (RMS, line-neutral) f = 60; % Line frequency p = 4; % number of pole pairs x1 = .038; % stator leakage reactance x2 = .114; % rotor leakage reactance

- r1 = .017; % stator resistance
- r2 = .010; % rotor resistance xm = 3.5; % magnetizing reactance


Pc0 = 10000; % core base loss (w) slc = .025; % stray load coefficient epsf = 1.8; % core loss frequency exponent epsb = 2.2; % core loss flux exponent Rc = 3*V^2/Pc0; % core parallel element

% part 1: ordinary torque/speed curve % use the parallel core loss element om = 2*pi*f; % frequency in radians/second s = logspace(-3,0,500); % use this range of slip

Zr = j*x2 + r2 ./ s; % rotor impedance Zm = j*xm*Rc/(j*xm + Rc); % magnetizing element impedance Zag = Zr .* Zm ./ (Zr + Zm); % air-gap impedance Zt = j*x1 + r1 + Zag; % terminal impedance

it = V ./ Zt; % terminal current i2 = it .* Zm ./ (Zm + Zr); % rotor current Pag = 3 .* abs(i2) .^2 .* r2 ./ s;% air-gap power T = (p/om) .* Pag; % this is torque omm = (om/p) .* (1 - s); % mechanical speed N = (60/(2*pi)) .* omm; % in RPM, for convenience Pm = Pag .* (1 - s) .* (1 - slc); % mechanical power out Pin = 3 .* real(V .* conj(it)); % real power in Pa = 3 * V .* abs(it); % apparent power in

- figure(1) clf plot(N, T) title(’6.685 Problem Set 7, Problem 1’) ylabel(’Torque, N-m’) xlabel(’Speed, RPM’) grid on


- % save for later Tz = T;
- figure(2) clf plot(N, Pm) title(’6.685 Problem Set 7, Problem 1’) ylabel(’Output Power, W’) xlabel(’Speed, RPM’) grid on

% now we should find the rough range of slips for % the specified range of power

[maxp, imaxp] = max(Pm);

Pmin = 100000; Pmax = 400000; for k = 1:imaxp

if Pm(k) < Pmin & Pm(k+1) > ismin = k;

end if Pm(k) < Pmax & Pm(k+1) >

ismax = k; end

end

Pmr = Pm(ismin:ismax); Pinr = Pin(ismin:ismax); Par = Pa(ismin:ismax);

eff = Pmr ./ Pinr; pf = Pinr ./ Par;

- figure(3) clf plot(Pmr, eff, Pmr, pf)


% index of maximum power

% minimum power of range % maximum power of range

Pmin

Pmax

% over this range of output % input power for this range % apparent power in

% efficiency % power factor

- title(’6.685 Problem Set 7, Problem 1’) ylabel(’Per Unit’) xlabel(’Power, watts’) grid on legend(’eff’, ’pf’) % now on to problem 2


% shameless hack to get parameters right omz = om; x1z = x1; x2z = x2; xmz = xm; Rcz = Rc; fz = f;

freq = [20 40 60 80 100 120]; volts = (600/sqrt(3)) .* [20/60 40/60 1 1 1 1];

- figure(4) clf hold on


for k = 1:length(freq) V = volts(k); om = 2*pi*freq(k); x1 = x1z *om/omz; % correct reactances x2 = x2z * om/omz; xm = xmz * om/omz; Rc = Rcz*(fz/f)^.2; % and core for frequency

Zr = j*x2 + r2 ./ s; % rotor impedance Zm = j*xm*Rc/(j*xm + Rc); % magnetizing element impedance Zag = Zr .* Zm ./ (Zr + Zm); % air-gap impedance Zt = j*x1 + r1 + Zag; % terminal impedance

it = V ./ Zt; % terminal current i2 = it .* Zm ./ (Zm + Zr); % rotor current Pag = 3 .* abs(i2) .^2 .* r2 ./ s;% air-gap power T = (p/om) .* Pag; % this is torque omm = (om/p) .* (1 - s); % mechanical speed N = (60/(2*pi)) .* omm; % in RPM, for convenience

plot(N, T) end

hold off

- title(’6.685 Problem Set 7, Problem 2’) ylabel(’Torque, N-m’) xlabel(’Speed, RPM’) grid on % ok: now we are going to look for a single power over a range


% of speeds.

freq = 27:1:125;

eff = zeros(size(freq)); pf = zeros(size(freq)); Nd = zeros(size(freq));

for k = 1:length(freq) if freq(k) < 60

V = (600/sqrt(3)) * freq(k)/60; else

V = 600/sqrt(3);

end om = 2*pi*freq(k); x1 = x1z *om/omz; x2 = x2z * om/omz; xm = xmz * om/omz; Rc = Rcz * (f/fz)^.2;

Zr = j*x2 + r2 ./ s; % rotor impedance Zm = j*xm*Rc/(j*xm + Rc); % magnetizing element impedance Zag = Zr .* Zm ./ (Zr + Zm); % air-gap impedance Zt = j*x1 + r1 + Zag; % terminal impedance

it = V ./ Zt; % terminal current i2 = it .* Zm ./ (Zm + Zr); % rotor current Pag = 3 .* abs(i2) .^2 .* r2 ./ s; % air-gap power T = (p/om) .* Pag; % this is torque omm = (om/p) .* (1 - s); % mechanical speed N = (60/(2*pi)) .* omm; % in RPM, for convenience Pm = Pag .* (1 - s) .* (1 - slc); % mechanical power out Pin = 3 .* real(V .* conj(it)); % real power in Pa = 3 * V .* abs(it); % apparent power in

% now to find the specific operating point [maxp, imaxp] = max(Pm); % index of maximum power for kk = 1:imaxp

if Pm(kk) < 175000 & Pm(kk+1)>175000 sr = s(kk) + (s(kk+1)-s(kk)) * (37300-Pm(kk))/(Pm(kk+1)-Pm(kk)); break

end

end % now we have the operating point, away we go

% for operation at that value of slip:

Zr = j*x2 + r2 / sr; % rotor impedance Zm = j*xm*Rc/(j*xm + Rc); % magnetizing element impedance Zag = Zr * Zm / (Zr + Zm); % air-gap impedance Zt = j*x1 + r1 + Zag; % terminal impedance

end

it = V / Zt; % terminal current i2 = it * Zm / (Zm + Zr); % rotor current Pag = 3 * abs(i2) ^2 * r2 / sr; % air-gap power T = (p/om) * Pag; % this is torque omm = (om/p) * (1 - sr); % mechanical speed Nd(k) = (60/(2*pi)) * omm; % in RPM, for convenience Pm = Pag * (1 - sr) * (1 - slc); % mechanical power out Pin = 3 * real(V * conj(it)); % real power in Pa = 3 * V * abs(it); % apparent power in eff(k) = Pm/Pin; pf(k) = Pin/Pa;

- figure(5) clf plot(Nd, eff, Nd, pf) title(’6.685 Problem Set 7, Problem 2 175 kW’) ylabel(’Per Unit’) xlabel(’Speed, RPM’) grid on legend(’eff’, ’pf’)


% part 3: ordinary torque/speed curve with deep bar % use the parallel core loss element

- w = .005; % slot width


- h = .05; % slot height wd = .0005; % depression width hd = .002; % depression height sig = 5.81e7; % IASC muzero = pi*4e-7; om = 2*pi*f; % frequency in radians/second s = logspace(-3,0,500); % use this range of slip


x2r = .2*x2z; % ’remainder’ part of x2 x2n = .8*x2z; % normalize part of x2 r2n = r2; xm = xmz; V=600/sqrt(3);

% get low frequency part of slot impedance r20 = 1/(sig*h*w); % resistance x20 = s .* om*muzero*(hd/wd+h/(3*w)); % reactance % now to get the slot parameters delt = sqrt(2 ./ (s .* om*sig*muzero)); % skin depth

- z_s = ((1+j) ./(sig*w .*delt)) .* coth(h*(1+j) ./ delt);
- z_t = z_s + j*muzero*(hd/wd)*om .* s;


- x2 = x2r + imag(z_t) .* x2n/x20; r2 = real(z_t) .* r2n/r20; % rotor resistance


Zr = j*x2 + r2 ./ s; % rotor impedance Zm = j*xm*Rc/(j*xm + Rc); % magnetizing element impedance Zag = Zr .* Zm ./ (Zr + Zm); % air-gap impedance Zt = j*x1z + r1 + Zag; % terminal impedance

it = V ./ Zt; % terminal current

- i2 = it .* Zm ./ (Zm + Zr); % rotor current Pag = 3 .* abs(i2) .^2 .* r2 ./ s;% air-gap power T = (p/om) .* Pag; % this is torque omm = (om/p) .* (1 - s); % mechanical speed N = (60/(2*pi)) .* omm; % in RPM, for convenience


- figure(6) clf plot(N, T, N, Tz)


- title(’6.685 Problem Set 7, Problem 3’) ylabel(’Torque, N-m’) xlabel(’Speed, RPM’) legend(’Deep Bar’, ’Frequency Independent’) grid on


% Problem Set 7, Problem 3: deep bar

muzero = pi*4e-7; % muzero sig = 5.81e7; % IASC f = logspace(0,3,1000); % range of frequencies om = 2*pi .* f; % in radians/second w = .005; % slot width h = .05; % slot height wd = .0005; % depression width hd = .002; % depression height delt = sqrt(2 ./ (om .* sig*muzero)); % skin depth

- z_s = (((1+j)/(sig*w)) ./delt) .* coth(h*(1+j) ./ delt);
- z_t = z_s + j*muzero*hd/wd .* om;


- figure(1)

- subplot 211 loglog(f, abs(z_s), f, abs(z_t)) title(’Slot Impedance’) ylabel(’Ohms/meter’)
- subplot 212 semilogx(f, angle(z_s), f, angle(z_t)) ylabel(’radians’) xlabel(’Hz’) legend(’Bar’, ’Slot’)


x_f = om .* muzero*(hd/wd + h/(3*w)); r_f = ones(size(f)) ./(sig*h*w);

- figure(2) loglog(f, real(z_s), f, imag(z_s), f, imag(z_t),f,r_f,’--’, f, x_f,’--’) title(’Slot Impedance’) ylabel(’Ohms/meter’) xlabel(’Hz’) legend(’Resistance’, ’Bar Reactance’, ’Slot Reactance’, ’R, freq ind’, ’X, freq ind’)


MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

