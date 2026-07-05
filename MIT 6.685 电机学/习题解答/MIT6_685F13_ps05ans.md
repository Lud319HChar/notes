## Massachusetts Institute of Technology

Department of Electrical Engineering and Computer Science 6.685 Electric Machines Problem Set 5 Solutions October 14, 2013

- Problem 1: The six slot, two pole winding pattern is shown in cartoon form in Figure 1. If a given current in Phase A produces a peak flux density of one unit (whatever that unit might be), that implies a ’jump’ of flux density of two of that unit across the location of Phase A (angle of zero). If the winding is driven by a balanced current set, at time t = 0, Ia = I, Ib = Ic = −I/2. Thus we expect to see a flux density distribution with ’jumps’ of +2, +1, -1,


-2, -1, +1, +2,... at angles of 0, π/3, 2π/3, π, 4π/3, 5π/3, 2π, ... This is shown in Figure 2.

B

C’

A A’

B’ C

Figure 1: Cartoon of One Slot/Pole/Phase Winding

Br 1

θ 2π

π π 3

- 2π
- 3


4π 3

5π 3

−1

Figure 2: Expected Flux Density Pattern

To reconstruct this pattern as a Fourier Series, see that we can write the patterns for each of the three phases as:

4

Ba = sin(nθ)Ia n nπ

![image 1](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile1.png>)

4 2π

- Bb = nπ

sin n(theta −

3

) Ib n

4 2π

- Bc = nπ


![image 2](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile2.png>)

![image 3](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile3.png>)

) Ic n

sin n(theta +

![image 4](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile4.png>)

![image 5](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile5.png>)

3

where n = [1571113...] This has been programmed into a Matlab script which is attached, and it produces the picture of Figure 3.

Concentrated Winding, to 19 th harmonic 2.5

2

1.5

1

GapField,ArbitraryUnits

0.5

0

- −0.5
- −1

- −1.5
- −2


- −2.5 −1 0 1 2 3 4 5 6 7


Angle, Radians

Figure 3: Reconstructed and Expected Waveform

- Problem 2: The four variations on winding patterns are shown in Figure 4


For a 24 slot, two pole (p=1) machine, slot angle is γ = 12π = 15◦ . All variants of the ’ordinary’ winding will have the same breadth factor:

![image 6](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile6.png>)

sin(nmγ2 ) kbn = γ

![image 7](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile7.png>)

![image 8](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile8.png>)

msin(n2 ) For full-pitch, of course, the pitch factor is always one. For the fractional pitch windings, α = 56π or α = 23π and, of course:

![image 9](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile9.png>)

![image 10](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile10.png>)

![image 11](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile11.png>)

α kpn = sin n

![image 12](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile12.png>)

2

and kwn = kpnkbn. For the concentric winding, with coils of turns ratio 1, 2 and 3, the coil pitches are: 7, 9 and 11 slots, respectively. The winding factor can be described as:

'Nk=1coils Nc sin(nα 2n) kwn = 'Ncoils

![image 13](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile13.png>)

![image 14](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile14.png>)

k=1 Nc

![image 15](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile15.png>)

Figure 4: Winding Patterns

Here, this becomes:

1 7π 9π 11π kwn = sin(n ) + 2sin(n ) + 3sin(n ) 6 12 12 12

![image 16](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile16.png>)

![image 17](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile17.png>)

![image 18](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile18.png>)

![image 19](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile19.png>)

The attached Matlab script runs out the numbers, and here they are, reformatted:

Harmonic Orders n = 1 5 7 23 25 m=4 Breadth Factors kb = 0.9577 0.2053 -0.1576 -0.9577 -0.9577 5/6 pitch winding: pitch factor

- kpa = 0.9659 0.2588 0.2588 -0.9659 0.9659 Resulting Winding Factor

- kwa = 0.9250 0.0531 -0.0408 0.9250 -0.9250 2/3 pitch winding: pitch factor

kpb = 0.8660 -0.8660 0.8660 -0.8660 0.8660 Resulting Winding Factor

- kwb = 0.8294 -0.1778 -0.1365 0.8294 -0.8294 Winding Factor for Concentrated Winding
- kwc = 0.9359 0.1039 0.0253 0.9359 -0.9359




- Problem 3: 1. The number of ’slots per pole’ is 40/4 = 10, so if the winding is ’short pitched’


by one, the coil throw is 9. The electrical slot angle is γ = pN2π = 4π ≈ .314 radians or

![image 20](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile20.png>)

![image 21](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile21.png>)

s 40 18◦ . The coil throw angle is α = 180◦ − 18◦ = 162◦ .

- 2. The pitch factor is: 162◦

kp = sin ≈ .9877 2

Since the number of slots per pole per phase is m = 2, the breadth factor is: sin2 × 18◦ kb = 2 ≈ .9877

2 × sin 182 ◦ Then the space fundamental flux density is:

5 4 NI 5 4 150 × 50 Br = µ0 = µ0 × × × × .9877 × .9877 ≈ 1.482T 2 π 2pg 2 π 2 × 2 × .005

![image 22](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile22.png>)

![image 23](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile23.png>)

- 3. To Find the amplitudes and direction of rotation of each of the space harmonics through order 41, We will let MATLAB do the heavy lifting. The magnetic field intensity in the air-gap can be written in compact form as:


![image 24](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile24.png>)

![image 25](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile25.png>)

![image 26](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile26.png>)

![image 27](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile27.png>)

![image 28](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile28.png>)

![image 29](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile29.png>)

![image 30](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile30.png>)

![image 31](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile31.png>)

![image 32](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile32.png>)

4 4 NI 2π 2π Hr =

kpnkbn sinn pφ − k

cos ωt − k k=0 n(odd) 5

![image 33](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile33.png>)

![image 34](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile34.png>)

![image 35](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile35.png>)

![image 36](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile36.png>)

nπ 2pg

5

Note here we are summing all five phases using the index k. Working through this we find the important sum has many elements that cancel, leaving:

4 2π 2π sinn pφ − k cos ωt − k

p

![image 37](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile37.png>)

![image 38](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile38.png>)

k=0 5 5

- 4 1 2π 1 2π

= sin npφ + ωt − (n + 1) + sin npφ − ωt − (n − 1) k=0 2 5 2 5

- 5


![image 39](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile39.png>)

![image 40](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile40.png>)

![image 41](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile41.png>)

![image 42](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile42.png>)

= sin(npφ ∓ ωt) 2

![image 43](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile43.png>)

where the upper sign holds for n = 10 × integer + 1 and the lower sign holds for n =

- 10 × integer − 1. All of the harmonics for which n does not meet this condition add up to zero. A script that carries out these calculations and that does the plot (next part) is appended. Here are some of the answers provided by that script:

Harmonic, pitch, breadth, amplitude 1 0.9877 0.9877 1.463

- 11 0.1564 -0.1564 0.003 21 -0.9877 -0.9877 0.070 31 -0.1564 0.1564 0.001 41 0.9877 0.9877 0.036


9 0.1564 0.1564 0.004 19 0.9877 -0.9877 0.077 29 -0.1564 -0.1564 0.001 39 -0.9877 0.9877 0.038

![image 44](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile44.png>)

- 4. Adding up the field harmonics is just a little bit more than simply adding up a bunch of terms as indicated above, and the MATLAB script appended does this, but it is important to remember that, once we have included provision for the pitch factor, that

the Fourier Series includes an additional sign factor sin(n−1)π2 . If you forgot this factor, your plot will look wrong. A plot for this is shown in Figure 5.

6.685 Problem Set 5, Part 2: radial field 1.5

1

0.5

0

- −0.5
- −1


−1.5

Angle

Figure 5: Radial Flux Density from Armature at t = 0

- 5. Assuming the amplitude of the space fundamental flux wave (provided by the field winding) is 1.25 T, and that this is a 60 Hz machine, flux linked by the winding is, per


![image 45](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile45.png>)

Tesla

0 1 2 3 4 5 6 7

turn:

2RℓB1 Φ = kpkb ≈ 0.1219Wb

![image 46](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile46.png>)

p Then voltage is V = ωNΦ = 377× 150× 0.1219 ≈ 6725V peak. This is about 4755 Volts, RMS.

To get phase to phase voltage, note that for a five phase machine it is not just the square root of two times line-neutral. In fact, there are two different line-line voltages Since the phase spacing in a five phase system is ξ3605 = 72◦, we can calculate the adjacent phase voltage difference:

![image 47](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile47.png>)

ξ Vll(adjacent) = Vln2sin 2 ≈ 1.176Vln The second line-line voltage is for phases that are not adjacent, and it is: 2ξ

![image 48](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile48.png>)

Vll(non-adjacent) = Vln2sin 2 ≈ 1.902Vln These two line-line voltages are about 7,908 and 12,791 volts, peak, or 5,592 and 9,045 volts, RMS, respectively.

![image 49](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile49.png>)

![image 50](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile50.png>)

]

- 6. If the rated current of this machine is 100 A (peak), what is the per-unit synchronous reactance of this machine?


![image 51](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile51.png>)

With a peak value of 100 A, the stator would produce a (peak) flux density of Ba = 2 × 1.463 ≈ 2.926T, indicating a per-unit reactance of

2.926 xd = ≈ 2.34per-unit 1.25

![image 52](<e8cfa53e3645c56ab79ab56ee1b1c67b_MIT6_685F13_ps05ans_images/imageFile52.png>)

# 1 Appendix: Code

% 6.685 2013 Problem Set 5, Problem 1 % this is magnetic field of a concentrated stator

th = -.2*pi:pi/100:2.2*pi; % range of angle to be used n = [1]; % harmonics for k = 1:3;

n = [n 6*k-1 6*k+1]; end

C1 = (4/pi)./ n; % phase A coefficients C2 = (-2/pi) ./ n; % phases B and C coefficients

B = zeros(size(th)); % space for the answer B1 = zeros(size(th));

for k = 1:length(n) B = B + C1(k) .* sin(n(k) .* th) + C2(k) .* sin(n(k) .* (th - 2*pi/3))...

+ C2(k) .* sin(n(k) .* (th + 2*pi/3)); end

% can we construct the actual?

- X = [min(th) 0 0 pi/3 pi/3 2*pi/3 2*pi/3 pi pi 4*pi/3 4*pi/3 5*pi/3 5*pi/3 2*pi 2*pi max(th)];
- Y = [-1 -1 1 1 2 2 1 1 -1 -1 -2 -2 -1 -1 1 1]; titext = sprintf(’Concentrated Winding, to %3.0f th harmonic’,max(n)); figure(1) plot(th, B, X, Y) title(titext) ylabel(’Gap Field, Arbitrary Units’) xlabel(’Angle, Radians’)


% 6.685 Fall 2013 Problem Set 5, Problem 2

%24 slot, p=1 winding n = [1 5 7 23 25]; % consider these orders gama = pi/12; % slot pitch

- m = 4; % slots/pole/phase fprintf(’Harmonic Orders\n’)
- n fprintf(’m=4 Breadth Factors\n’) kb = sin(n .* m*gama/2) ./ (m .* sin(n .* gama/2))


% now we must consider different windings % full pitch has pitch factor of one % 5/6 pitch: short two slots alf = pi-2*gama; fprintf(’5/6 pitch winding: pitch factor\n’)

- kpa = sin(n .* alf/2) fprintf(’Resulting Winding Factor\n’)

- kwa = kb .* kpa % now two thirds: short four slots alf = pi-4*gama; fprintf(’2/3 pitch winding: pitch factor\n’)

kpb = sin(n .* alf/2) fprintf(’Resulting Winding Factor\n’)

- kwb = kb .* kpb % now the concentrated winding:

- alf1 = 7*pi/12;
- alf2 = 9*pi/12;
- alf3 = 11*pi/12; fprintf(’Winding Factor for Concentrated Winding\n’)


- kwc = (sin(n .* alf1/2) + 2 .* sin(n .* alf2/2) + 3 .* sin(n .* alf3/2))./ 6




% 6.685 Problem Set 5, Problem 2, 2011

% This is a five phase machine

muzero = pi*4e-7; ns = 40; % number of stator slots p = 2; % number of pole pairs N_a = 150; % number of stator turns R = .2; % rotor radius l = .5; % active length nsp = 1; % short pitched by this amount m = 2; % did this by hand: slots/pole/phase g = .005; % magnetic gap I_p = 50; % peak amplitude of stator current

% First, find the useful harmonic orders

npos = 1:10:41; % these are the positive going harmonic orders nneg = 9:10:39; % and these are the negative going harmonic orders

gama = 2*pi*p/ns; % electrical angle between slots alfa = pi - nsp*gama; % electrical coil throw

kpp = sin(npos .* alfa/2); % pitch factors for positive going harmonics kpn = sin(nneg .* alfa/2); % same for reverse going harmonics

kbp = sin(npos .* m*gama/2) ./ (m .* sin(npos .* gama/2)); kbn = sin(nneg .* m*gama/2) ./ (m .* sin(nneg .* gama/2));

kwp = kpp .* kbp; % these are the winding factors kwn = kpn .* kbn;

% now to find the peak amplitudes of the space harmonic fields

Brp = muzero*(4/pi)*(5/2) * (N_a * I_p / (2*p*g)) .* sin(npos .* pi/2) .* kwp ./ npos; Brn = muzero*(4/pi)*(5/2) * (N_a * I_p / (2*p*g)) .* sin(nneg .* pi/2) .* kwn ./ nneg;

% now to generate the fields at t=0:

th = 0:pi/500:2*pi; Br = zeros(size(th));

fprintf(’Harmonic, pitch, breadth, amplitude\n’);

for k = 1:length(npos) Br = Br + Brp(k) .* sin(npos(k) .* th);

fprintf(’%4.0f %5.4f %5.4f %5.3f\n’, npos(k), kpp(k), kbp(k), Brp(k)); end

for k = 1:length(nneg) Br = Br + Brn(k) .* sin(nneg(k) .* th);

fprintf(’%4.0f %5.4f %5.4f %5.3f\n’, nneg(k), kpn(k), kbn(k), Brn(k)); end

% now we are all done: just need to plot

figure(1) plot(th, Br) title(’6.685 Problem Set 5, Part 2: radial field’) ylabel(’Tesla’) xlabel(’Angle’)

MIT OpenCourseWare http://ocw.mit.edu

6.685 Electric Machines

Fall 2013

For information about citing these materials or our Terms of Use, visit: http://ocw.mit.edu/terms.

