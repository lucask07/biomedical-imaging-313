---
title: "Ultrasound waves and interfaces"
date: ""
---

## Ultrasound imaging

:::: {.columns}
::: {.column width="48%"}
A probe sends a short sound pulse into tissue and listens for an **echo**.

- **Acoustic impedance** relates sound pressure to the motion of particles in a material.
- **Reflection:** some sound returns when the pulse meets a change in impedance.
- **Echo time:** a deeper boundary gives a longer delay before the echo returns.
:::
::: {.column width="50%"}
![](figures/10_ultrasound_intro.pdf){height=106mm}
:::
::::

::: notes
Use this opening as a qualitative introduction before the equations. The probe converts an electrical pulse into sound and returning sound into an electrical signal. An echo is reflected or backscattered sound received by the probe. Here the sketch uses a flat boundary at normal incidence. Acoustic impedance is a material-dependent relationship between traveling-wave pressure and particle velocity; define Z=rho c quantitatively later. Echo time includes both the outward and return paths, assuming the same sound speed. Offset arrows distinguish the two directions schematically, rather than showing two actual angled rays. The original introductory content follows on the next slide.
:::

## Information in an echo

- Echo **arrival time** provides distance along the beam.
- Echo **amplitude** depends on interfaces, scattering, attenuation, and the beam.
- Scanning the beam can produce an image of tissue structure.

::: notes

:::

## Medical uses

- **Echocardiography:** moving heart walls, valves, and blood flow.
- **Abdominal and obstetric imaging:** soft-tissue boundaries and fluid spaces.
- **Vascular imaging:** vessel structure and flow velocity along the beam.
- **Procedure guidance:** real-time needle and instrument location.

Sound travels poorly across an air gap. Bone and gas can limit the acoustic window.

::: notes
Source: https://www.nibib.nih.gov/sites/default/files/2022-05/Fact-Sheet-Ultrasound.pdf . These examples exploit real-time imaging and echoes from soft-tissue structure. Do not imply that all parts of lung or bone are entirely inaccessible; their interfaces themselves are useful in particular applications.
:::

## Pressure and particle motion

Let $p(z,t)$ be the small pressure change about equilibrium, in Pa. Pascal is a unit of pressure. 

Let $v(z,t)$ be the local **particle velocity**, in m/s.

- Tissue particles oscillate about their equilibrium positions.
- The disturbance (sound wave) travels at sound speed $c$.
- Particle velocity is not the propagation speed.

We begin with small-amplitude longitudinal waves in a uniform, fluid-like medium.

::: notes
Longitudinal wave means that the particle moves in the same direction that the wave propagates. 
:::

## Electrical analogs 

```{=latex}
\begingroup
\renewcommand{\arraystretch}{1.35}
```

| **Acoustic Concept** | **Symbol & Unit** | **Electrical Equivalent** | **Symbol & Unit** |
|---|---|---|---|
| **Acoustic pressure** | $p$ — Pa | **Voltage** | $V$ — V |
| **Particle velocity** | $v$ — m/s | **Current** | $i$ — A |
| **Specific acoustic impedance** | $Z=\rho c$ — Pa·s/m, or rayl | **Characteristic impedance** | $Z_0$ — $\Omega$ |

```{=latex}
\endgroup
```

## Acoustic properties: definitions

- **Acoustic pressure**: Pressure differences drive particle motion, analogous to voltage differences driving current.
- **Particle velocity**: Describes the local oscillatory motion of the medium’s particles, analogous to electrical current. It is *not* the sound speed $c$.
- **Specific acoustic impedance**: Relates pressure to particle velocity for a traveling plane wave: $Z=p/v$, analogous to $Z_0=V/i$ (transmission line).

## Three-dimensional waves

In a homogeneous, lossless fluid-like medium,

$$\nabla^2p=\frac{1}{c^2}\frac{\partial^2p}{\partial t^2},
\qquad \nabla^2=\frac{\partial^2}{\partial x^2}
+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}.$$

A plane wave varies along one direction, reducing this to the one-dimensional wave equation.

An outgoing spherical solution is

$$p(r,t)=\frac{A}{r}\cos(\omega t-kr),\qquad r>0.$$

::: notes
Prince and Links 2e, sections 10.2.1–10.2.3. For the spherical solution, A has units Pa m; do not interpret it as the pressure at the singular source r=0. Source-free equation is used away from the source. A small region of a spherical wavefront can be approximated as planar far from the source. The original first-lecture wave equation derivation remains unchanged.
:::

## The one-dimensional wave equation

Linear momentum conservation and compressibility give

$$\rho_0\frac{\partial v}{\partial t}=-\frac{\partial p}{\partial z},
\qquad \frac{\partial p}{\partial t}=-K\frac{\partial v}{\partial z}.$$

Combining them gives

$$\frac{\partial^2p}{\partial z^2}
=\frac{1}{c^2}\frac{\partial^2p}{\partial t^2},
\qquad c=\sqrt{\frac{K}{\rho_0}}.$$

$\rho_0$: equilibrium density (kg/m$^3$); $K$: bulk modulus (Pa).

::: notes
Differentiate the first equation in z and the second in t, eliminate the mixed derivative of v. Homogeneous medium, no viscosity, small perturbations. K is the adiabatic bulk modulus. This fluid model omits shear waves; bone is not fully described by it.
:::

## Traveling waves

A wave moving in the $+z$ direction can be written

$$p(z,t)=P\cos(\omega t-kz),\qquad
k=\frac{\omega}{c},\qquad \lambda=\frac{c}{f}.$$

A short pulse can be written $p(z,t)=g(t-z/c)$.

Here $f$ is temporal frequency (Hz), $k$ is angular spatial frequency (rad/m), and $\lambda$ is wavelength (m).

We use the phasor convention $e^{j\omega t}$, with forward propagation $e^{-jkz}$.

## Numerical example: wavelength

Use $c=1540$ m/s and $f=5.0$ MHz.

Find the wavelength and the time for a pulse to travel 30 mm one way.

. . .

$$\lambda=\frac{1540}{5.0\times10^6}
=0.308~\mathrm{mm},$$

$$t=\frac{0.030}{1540}=19.5~\mu\mathrm{s}.$$

An echo from that depth returns in approximately $39.0~\mu\mathrm{s}$.

## Plane waves and spherical waves and spreading

![Plane and spherical wavefronts (a surface of constant phase), and geometric spreading away from a compact source](figures/10_spreading.pdf){height=100mm}

For a lossless outgoing spherical wave, pressure amplitude falls as $1/r$ and intensity as $1/r^2$. This is geometric spreading, not absorption.

::: notes
Prince and Links 2e, 10.2.3 and 10.3.1. Original schematic and analytic curves. Assumes a compact source radiating into a homogeneous lossless 3D medium, outside the source region. At r=2r0, pressure is half and intensity is one quarter. A focused finite-aperture beam does not follow a simple 1/r law everywhere. Notebook explicitly uses plane waves and omits this effect. Pressure fronts in the geometry schematic are drawn at arbitrary equal radial increments, not at tissue-scale wavelength.
:::

## Wave velocity and acoustic impedance

For a plane wave traveling forward ($\rho$ is density),

$$Z=\rho_0 c,\qquad v_+=\frac{p_+}{Z}.$$

For a backward wave, $v_-=-p_-/Z$ when velocity is measured along $+z$.

$Z$ is the **specific acoustic impedance**, in rayl:

$$1~\mathrm{rayl}=1~\mathrm{Pa\,s/m}
=1~\mathrm{kg/(m^2s)}.$$

$1$ MRayl $=10^6$ rayl. Pressure and particle velocity play roles similar to voltage and current on a transmission line.

## Acoustic energy and intensity

For a forward sinusoidal plane wave with peak pressure $P$,

$$I=\langle pv\rangle=\frac{P^2}{2Z}
\quad(\mathrm{W/m^2}),\qquad Z=\rho_0c.$$

Intensity is the time-averaged acoustic power crossing unit area normal to propagation.

Doubling pressure amplitude multiplies intensity by four in the same medium.

A backward wave transports energy in the opposite direction. Its intensity magnitude remains nonnegative.

::: notes
Prince and Links 2e, section 10.3.1. Average a cosine squared over one cycle to obtain the factor 1/2 for peak rather than RMS pressure. The intensity vector points in the direction of propagation. The reflection fractions later compare positive intensity magnitudes.
:::

## Reflection and refraction: Snell's Law

:::: {.columns}
::: {.column width="40%"}
At an oblique interface, angles are measured with respect to the **normal**:

Reflected and incident angles are equal:
$$\theta_r=\theta_i,$$

Angle of transmission depends on velocity in each medium:
$$\frac{\sin\theta_i}{c_1}=\frac{\sin\theta_t}{c_2}.$$
:::
::: {.column width="58%"}
![Angles measured from the normal](figures/10_refraction.pdf){height=110mm}
:::
::::

::: notes
Phase must match along the interface. Tangential wavenumber is continuous, giving k1 sin(theta_i)=k2 sin(theta_t). Do not apply the normal-incidence amplitude coefficient blindly at an angle. Fluid-like longitudinal waves only in this diagram.
:::

## Refraction example

A ray travels from $c_1=1450$ m/s into $c_2=1540$ m/s at $\theta_i=30^\circ$.

$$\sin\theta_t=\frac{1540}{1450}\sin30^\circ,$$

so $\theta_t\approx32.1^\circ$: the ray bends away from the normal.
The velocity is faster in the second medium so the ray bends at a greater angle.

## Critical angle 

$$\frac{\sin\theta_i}{c_1}=\frac{\sin\theta_t}{c_2}.$$

If $c_2>c_1$, the transmitted propagating ray disappears above a critical incident angle since $\sin\theta \leq 1$ always.

$$\theta_c=\sin^{-1}(c_1/c_2).$$

This is referred to as **total internal reflection**. 

## Boundary conditions at normal incidence

At **normal incidence**, the wave travels perpendicular to the boundary. Total pressure and particle velocity must match on both sides:

$$p_i+p_r=p_t,\qquad
\frac{p_i-p_r}{Z_1}=\frac{p_t}{Z_2}.$$

Subscripts $i$, $r$, and $t$ identify the incident, reflected, and transmitted waves.

Solving for the **pressure amplitude coefficients** gives

$$r_p=\frac{p_r}{p_i}=\frac{Z_2-Z_1}{Z_2+Z_1},
\qquad t_p=\frac{p_t}{p_i}=\frac{2Z_2}{Z_1+Z_2}=1+r_p.$$

::: notes
Reflection is set by impedance contrast. Pressure phase reverses when Z2 < Z1. These equations are normal-incidence plane-wave results for real positive impedances. Oblique incidence needs angle-dependent normal impedances, and solids can support mode conversion.
:::

## Pressure and intensity coefficients

The reflected and transmitted **intensity fractions** are

$$R=|r_p|^2,\qquad
T=\frac{Z_1}{Z_2}|t_p|^2
=\frac{4Z_1Z_2}{(Z_1+Z_2)^2}.$$

For a lossless interface, $R+T=1$.

## Pressure reflection at an interface

![Signed pressure amplitudes and intensity fractions at a normal-incidence interface](figures/10_interface_sign.pdf){height=110mm}

::: notes
Original diagram for Z1=1.63 and Z2=1.38 MRayl, equal to the numerical example. The incident pressure phasor is chosen real and positive. Negative reflected pressure amplitude denotes phase reversal; reflected energy propagates back toward the source. Arrows indicate propagation direction, not particle displacement. Labels give both pressure amplitudes and intensity fractions. Normal-incidence lossless plane-wave model.
:::

## Example: a tissue interface

With example values $Z_1=1.63$ MRayl and $Z_2=1.38$ MRayl.

Calculate $r_p$, $R$, and $T$. Does reflected pressure change sign?

Recall that lower case is pressure and UPPER case is intensity.

. . .

$$r_p=\frac{1.38-1.63}{1.38+1.63}=-0.0831,$$

$$R=0.00690=0.690\%,\qquad T=99.31\%.$$

The reflected pressure changes sign. A small fraction of incident intensity returns from this interface.

::: notes
These rounded impedances are pedagogical soft-tissue-like values, not patient-specific constants. The notebook uses the same values as a preset. The sign affects the radiofrequency waveform; an envelope image discards it.
:::

## Impedance mismatch

![Normal-incidence intensity reflection versus impedance ratio](figures/10_impedance.pdf){height=105mm}

::: notes
Original analytic figure: R=((q-1)/(q+1))^2, q=Z2/Z1. Both very large and very small ratios reflect strongly. Example tissue-air pair: Z1=1.63 MRayl, Z2=0.0004 MRayl gives R=0.999019. Values are rounded teaching parameters.
:::

## Coupling gel and matching layers

- **Gel** removes air gaps between the probe and skin.
- A **matching layer** helps transfer sound between a high-impedance transducer and tissue. Otherwise the sound is completely reflected! 
- A quarter-wave layer can match impedances of $Z_1$ to $Z_2$ when 

$$Z_m=\sqrt{Z_1Z_2},\qquad d_m=\frac{\lambda_m}{4}.$$

This is a frequency-dependent interference effect.

::: notes
Optional extension; about 2 minutes if time permits. A single quarter-wave layer is an ideal normal-incidence narrowband design, not a broadband perfect match. Finite bandwidth, attenuation, and fabrication constrain actual matching layers. Formula follows the same impedance-transformer derivation as a lossless transmission line.
:::

## Attenuation

As sound propagates, absorption and scattering remove energy from the forward beam.

For pressure amplitude attenuation coefficient $\alpha_{\rm Np}$ and wave traveling along $z$,

$$P(z)=P(0)e^{-\alpha_{\rm Np}z},\qquad
I(z)=I(0)e^{-2\alpha_{\rm Np}z}.$$

A common soft-tissue approximation is linear in frequency as

$$L_{\rm dB}=a f z,$$

where $a$ is in dB/(cm MHz), $f$ in MHz, and $z$ in cm.

::: notes
Homogeneous fixed-impedance medium. Pressure attenuation in Np/length differs by a factor of two from an intensity exponent coefficient. We use a=0.5 dB/(cm MHz) only as an illustrative soft-tissue approximation. Tissue-specific attenuation can follow other frequency laws. Definition of loss is positive.
:::

## Decibels and the return path

For positive loss $L_{\rm dB}$ in decibels, pressure and intensity are related by $\times 2$,

$$L_{\rm dB}=20\log_{10}\frac{P_{\rm in}}{P_{\rm out}}
=10\log_{10}\frac{I_{\rm in}}{I_{\rm out}}.$$

An echo from depth $z$ travels approximately $2z$:

$$L_{\rm echo}=2afz,\qquad
\frac{P_{\rm received}}{P_{\rm launched}}
\approx r_p\,10^{-L_{\rm echo}/20}.$$

Attenuation in dB increases linearly with length. Attenuation as a transmitted ratio depends exponentially on length.

## Example: an attenuated echo

Let $a=0.5$ dB/(cm MHz), $f=5$ MHz, and reflector depth $z=4$ cm.

Find the round-trip loss and pressure factor before reflection is included.

. . .

$$L_{\rm echo}=2(0.5)(5)(4)=20~\mathrm{dB},$$

$$P_{\rm out}/P_{\rm in}=10^{-20/20}=0.10.$$

The corresponding intensity factor is $0.01$ (square of pressure),

## Scattering and tissue texture

- **Specular reflection**: echo strength depends strongly on angle. Generated by large smooth boundaries. 
- **Isotropic scattering**: sound in all directions. Generabed by small structures and variations within tissue.
- Returning waves add with phase, producing **speckle**, a granular pattern.

A dark region can mean weak scattering, strong loss before the region, or a beam directed away by reflection.

::: notes
Source: BMUS Ultrasound Interactions, https://www.bmus.org/education-and-cpd/ultrasound-physics-and-equipment/ultrasound-interactions/ . Avoid claiming every speckle grain is an anatomical object or independent electronic noise. Scattering and absorption both contribute to attenuation; only scattering redirects energy.
:::

## Nonlinear propagation

The linear wave equation assumes that pressure changes are small enough for material response to be treated as constant.

At larger amplitudes, different parts of a pressure cycle can propagate at slightly different speeds. The waveform distorts and generates harmonics.

**Tissue harmonic imaging** can receive near $2f_0$ while transmitting near $f_0$, this creates an additional contrast mechanism. Imaging harmonics is sensitive to nonlinearities of the material's speed of sound. 

::: notes
Prince and Links 2e, section 10.3.6. Brief qualitative bridge, not a nonlinear PDE derivation or quantitative threshold. Weak nonlinear distortion accumulates with propagation and is distinct from harmonic distortion in the electronics. Tissue harmonic imaging trades bandwidth, penetration, and artifact behavior. Do not imply the linear impedance coefficients alone predict nonlinear propagation.
:::

## Material acoustic properties

:::: {.columns}
::: {.column width="60%"}
![Material acoustic properties](figures/10_acoustic_properties.jpg){height=130mm}
```{=latex}
{\centering\footnotesize\color{CourseGray}
Prince and Links, Medical Imaging\par}
```
:::
::: {.column width="40%"}

Note the dramatic differences of air. 

What body interfaces might produce considerable reflections? 

:::
::::



::: notes

:::



## Echo interpretation

A bright echo is observed at a tissue boundary.

- What does its arrival time tell us?
- What properties besides impedance contrast affect its amplitude?
- Would making the transmitted pulse stronger change $r_p$ in our linear model?
- Why does doubling frequency make a deep echo harder to detect?

::: notes
Synthesis. Time gives round-trip acoustic path under a speed assumption. Amplitude includes incidence angle, beam, attenuation, transmissions, and receiver gain. Linear reflection coefficient is independent of incident amplitude. Frequency increases attenuation in our model; next lecture balances wavelength and beam width against penetration.
:::

## References

- Prince and Links, *Medical Imaging: Signals and Systems*, 2nd ed.: 10.2–10.3.
- [BMUS: Ultrasound Physics and Equipment](https://www.bmus.org/education-and-cpd/ultrasound-physics-and-equipment/).
- [NIBIB: Ultrasound](https://www.nibib.nih.gov/sites/default/files/2022-05/Fact-Sheet-Ultrasound.pdf).

