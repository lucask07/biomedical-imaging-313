---
title: "Ultrasound Doppler and beams"
date: ""
---

## The Doppler effect

Motion changes the frequency measured by an observer.

For an echo scattered by a moving target with speed much smaller than $c$ the Doppler shift (change in frequency) is,

$$f_D\approx\frac{2f_0v\cos\theta}{c}.$$

- $\theta$ is the angle between the beam axis pointing **toward the probe** and the velocity vector.
- Positive $v\cos\theta$ means motion toward the probe; $f_D>0$.
- The factor of two comes from the out and back of ultrasound echoes.

::: notes
65-minute plan: Doppler geometry and derivation 0–12; numerical example and angle error 12–22; pulsed Doppler and aliasing 22–35; beam pattern and diffraction 35–45; focusing, delay calculation, and steering 45–60; synthesis 60–65. Ordering follows Prince and Links 2e, 10.4 then 10.5. Instrumentation is deferred to the next deck.
Source: https://www.bmus.org/education-and-cpd/doppler-ultrasound-and-blood-flow-measurement/ . Signed convention defined explicitly. Only the velocity component along the beam is measured. For drawing convenience define a toward-probe unit vector; if using the outward transmit direction instead, the sign changes. Formula first order in v/c; used for blood scattering, not a literal rigid mirror requirement.
:::

## Doppler angle geometry

![Only the velocity component toward the probe contributes to the modeled Doppler shift](figures/11_doppler_angle.pdf){height=111mm}

::: notes
Original geometry using the same toward-probe sign convention as the Doppler equation. Same speed, three angles: 0, 60, 90 degrees. Component is v cos(theta); at 90 degrees a moving scatterer has zero axial Doppler shift in this ideal model. Diagrams are velocity vectors rather than physical ray tracing. Supports the numerical example and angle-sensitivity slide.
:::

## Example: Doppler shift

Use $f_0=5$ MHz, speed $v=0.40$ m/s, $\theta=60^\circ$, and $c=1540$ m/s.

$$f_D=\frac{2(5\times10^6)(0.40)\cos60^\circ}{1540}
\approx1.30~\mathrm{kHz}.$$

What happens at $90^\circ$? 

::: notes
No Doppler shift 
:::

## Angle sensitivity

Estimating the speed requires knowing the angle

$$v=\frac{c f_D}{2f_0\cos\theta}.$$

If the true angle is $60^\circ$ but your calculation uses $50^\circ$,

$$v_{\rm estimated}=v_{\rm true}
\frac{\cos60^\circ}{\cos50^\circ}
\approx0.778v_{\rm true}.$$

Near $90^\circ$ the errors are amplified, a small angle error causes a large speed error.

## Continuous and pulsed Doppler

**Continuous-wave Doppler:** transmit and receive continuously (not pulses). Can measure large frequency shifts but does not isolate one depth using echo arrival time.

**Pulsed-wave Doppler:** repeatedly sample echoes from a selected depth range.

The pulse repetition frequency (PRF) is the frequency of transmitted pulses.

::: notes
PRF is distinct from MHz carrier frequency and RF digitizer sampling frequency. CW generally uses distinct transmitting and receiving elements. A range gate is a finite depth interval, not a mathematical point. Spectral estimates use an ensemble of repeated pulses.
:::

## Pulsed Doppler and aliasing

For an ideal complex sampled Doppler signal,

$$|f_D|<\frac{\mathrm{PRF}}{2}.$$

To prevent aliasing. 

At PRF $=2.0$ kHz, the unaliased interval is $-1.0$ to $+1.0$ kHz.

For example, a true shift of $+1.30$ kHz can appear (incorrectly) as approximately

$$f_{\rm alias} = f_{\rm true} - f_{\rm sample} = 1.30-2.00=-0.70~\mathrm{kHz}.$$

## Depth and PRF

For simple pulse-echo ranging, the next pulse must wait for the deepest echo:

$$\mathrm{PRF}_{\max}\lesssim\frac{c}{2z_{\max}}.$$

At $z_{\max}=80$ mm and $c=1540$ m/s,

$$\mathrm{PRF}_{\max}\approx9.63~\mathrm{kHz}.$$

Deeper range gates constrain the PRF and can make Doppler aliasing harder to avoid.

::: notes
Single-beam conventional pulse sequence, ignoring dead time and special high-PRF ambiguity handling. Real sequencing and multiple lines can reduce effective pulse repetition at a particular range gate.
:::

## Beams

## A finite aperture produces a beam

An **aperture** is the active transmitting or receiving area.

Waves from different points on that aperture interfere.

- Constructive interference concentrates sound in some directions.
- Destructive interference reduces sound in others.
- A finite aperture cannot make a beam of zero width.

This is diffraction, analogous to finite optical apertures and antennas.

## Aperture and angular pattern

For a uniformly excited rectangular aperture of width $D$, a far-field model gives

$$A(\theta)\propto\operatorname{sinc}\!\left(\frac{D\sin\theta}{\lambda}\right),
\qquad \operatorname{sinc}(q)=\frac{\sin(\pi q)}{\pi q}.$$

![One-way normalized intensity patterns for two aperture widths](figures/11_aperture.pdf){height=78mm}

::: notes
One-way intensity is |A|^2. Assumes a continuous rectangular aperture, uniform excitation, homogeneous medium, and far field. The first null has sin(theta)=lambda/D. A circular piston gives a Bessel rather than sinc pattern. These patterns are not automatically the complete pulse-echo PSF.
:::

## Focusing

For a desired focus at $(0,F)$, the distance from probe element position $x_m$ is

$$L_m=\sqrt{F^2+x_m^2}.$$

If we can separately excite the outside and inside of the probe, choose firing delays

$$\tau_m=\frac{L_{\max}-L_m}{c}.$$

Then $\tau_m+L_m/c=L_{\max}/c$ so that all contributions arrive together.

Outer elements fire earlier than the central elements for an on-axis focus.

## Focused field

![Calculated one-way array intensity with an on-axis focus](figures/11_focus.pdf){height=90mm}

The element delays are set to compensate for different path lengths and focus at 30 mm so that the waves arrive in phase at the focus. Interference away from the focal point determines the beam pattern.

64 elements, spacing $\lambda/2$, f=3 MHz, c=1540 m/s

::: notes
Original scalar 2D monochromatic point-source array model, not a calibrated medical beam. 64 elements, spacing lambda/2, f=3 MHz, c=1540 m/s, focus at 30 mm. Equal element amplitudes with 1/sqrt(distance) cylindrical spreading. Fixed global dB reference. Receiving beam and finite pulse duration are omitted. Use this figure to show narrow waist and changing width with depth, not precise device resolution.
:::

## Example: focusing delay

Use aperture width $D=12$ mm, focal depth $F=30$ mm, and $c=1.54$ mm/$\mu$s.

How much later should the center fire than the aperture edge?

. . .

$$\Delta\tau=\frac{\sqrt{30^2+6^2}-30}{1.54}
=0.386~\mu\mathrm{s}.$$

The longer path from the edge is compensated by earlier firing.

## Focal width and depth

The focal number is $F_\#=F/D$.

For a continuous, uniformly excited rectangular aperture, an approximate **one-way half-intensity full width** at focus is

$$w\approx0.886\,\lambda\frac{F}{D}.$$

At 5 MHz, $\lambda=0.308$ mm. With $F=30$ mm and $D=12$ mm, $w\approx0.68$ mm.

A narrower waist generally comes with a shorter depth range over which the beam remains narrow.

::: notes
Half-intensity corresponds to -3 dB of intensity. Coefficient follows sinc-squared pattern near focus, small angles, uniform rectangular aperture. Real clinical lateral resolution is a two-way PSF criterion with apodization, bandwidth, and dynamic aperture; do not present 0.886 as universal.
:::

## References

- Prince and Links, *Medical Imaging: Signals and Systems*, 2nd ed.: 10.4–10.5.
- [BMUS: Ultrasound Physics and Equipment](https://www.bmus.org/education-and-cpd/ultrasound-physics-and-equipment/).
- [BMUS: Doppler Ultrasound and Blood Flow Measurement](https://www.bmus.org/education-and-cpd/doppler-ultrasound-and-blood-flow-measurement/).

## Backup 

## Why the Doppler shift has a factor of two

Let $v_{\parallel}=v\cos\theta$ be the target velocity toward the probe.

The target encounters the incident wave at an increased rate:

$$f_{\rm target}=f_0\left(1+\frac{v_{\parallel}}{c}\right).$$

Returning wavefronts from the approaching target are compressed again:

$$f_{\rm received}=f_0\frac{c+v_{\parallel}}{c-v_{\parallel}}
\approx f_0\left(1+\frac{2v_{\parallel}}{c}\right).$$

Thus $f_D=f_{\rm received}-f_0\approx2f_0v_{\parallel}/c$.

::: notes
First-order Doppler explanation using the along-beam component and monostatic backscatter. For collinear approach, the frequency-ratio expression is the moving-observer/moving-source result. For general oblique motion we retain only first order in v/c; the displayed projected-velocity ratio is a teaching approximation beyond first order. Assume stationary medium and low flow speed. The target does not need to be an active sound source; its scattered wave carries the encountered frequency in its own rest frame.
:::

## Doppler samples and aliasing

![Positive and negative Doppler shifts producing identical complex samples at 2 kHz PRF](figures/11_doppler_alias.pdf){height=110mm}

::: notes
Original analytic plot. True frequency is 1298.7012987 Hz, from the numerical problem; alias is -701.2987013 Hz. PRF=2000 Hz. Both real and imaginary parts of exp(j2pi f t) are plotted so that signed frequencies are distinguished. Black dots coincide for both curves at the sampling instants. The plots depict demodulated slow-time data, not the MHz carrier or RF digitizer samples.
:::

## Steering and sidelobes

(this is too much detail and will be covered in ENGR 342 with phased array antennas!)

- A delay gradient steers the focus of a beam away from the array normal.
- **Sidelobes** are secondary responses away from the main beam.
- Repeated, widely spaced elements can create **grating lobes**, strong extra beams.
- Element spacing no greater than $\lambda/2$ is a conservative choice for broad steering in a simple array model.

Reducing edge weights (**apodization**) lowers sidelobes but broadens the main beam.

::: notes
The exact grating-lobe condition depends on steering range and element response. Half-wavelength is sufficient for full visible-angle scanning in a basic uniform linear array; it is not required for every restricted scan. Compare to spatial sampling from module 1.
:::

## Engineering choices

A small vessel must be imaged deep below the skin.

- What does higher carrier frequency improve, and what does it worsen?
- How would a larger aperture affect beam width?
- Why is the beam-flow angle important for velocity estimation?
- How can the required depth constrain Doppler measurement?

::: notes
Synthesis. Expected links: wavelength and axial resolution if pulse cycles held fixed; attenuation; focal width; angle error and axial velocity; depth vs PRF. Hold number of cycles fixed when comparing axial pulse length.
:::
