---
title: "Ultrasound image formation"
date: ""
---

## Transmit and receive

A piezoelectric element converts an electrical pulse into a mechanical disturbance. Returning pressure waves produce an electrical signal.

The same array can transmit and receive, with electronics switching between the two operations.

The transducer's bandwidth, aperture, and element timing determine the pulse and beam.

::: notes
65-minute plan: instrumentation and scan geometry 0–8; pulse and pulse-echo chain 8–18; modes and receive focusing 18–24; resolution and artifacts 24–33; notebook 33–58; interpretation and exposure 58–65. The explicit receive beamformer equation, sampling calculation, and frame-rate example are optional reference slides when the notebook needs more time. Ordering broadly follows Prince and Links 2e, chapter 11; the course keeps related image-quality topics together and leaves the guided notebook intact.
:::

## Transducer construction

![Simplified cross-section of an ultrasound transducer](figures/11_transducer.pdf){height=108mm}

::: notes
Original schematic; dimensions not to scale. Backing damps ringing, usually sacrificing some sensitivity to broaden bandwidth. Matching layer improves transfer to the load; gel removes air gaps. Electrodes and transmit/receive electronics are indicated conceptually. Array elements are repeated across the aperture.
:::

## Probe and scan geometry

![Linear and sector scan geometry in a two-dimensional slice](figures/12_scan_geometry.pdf){height=109mm}

::: notes
Prince and Links 2e, 11.2.2 and 11.4. Original schematic. A linear array commonly produces translated lines; a phased array can steer a sector through a smaller acoustic window. These examples do not imply that every probe uses just one scan geometry. Fan lines are illustrative beam directions, not CT projections. Axial distance is along a beam; lateral position varies across beams. Elevation is out of this diagram's plane. Mechanical scanning is an alternative to electronic steering.
:::

## Pulse duration and bandwidth

A finite pulse contains a range of frequencies around center frequency $f_0$.

- More ringing produces a longer pulse and narrower bandwidth.
- Stronger damping can shorten the pulse and broaden bandwidth.
- A short pulse helps separate echoes arriving close together.

For a rough $N$-cycle pulse,

$$\tau\approx\frac{N}{f_0},\qquad
\mathrm{SPL}=c\tau\approx N\lambda.$$

SPL is **spatial pulse length**, the distance occupied by the pulse.

## Numerical example: pulse length

At $f_0=5$ MHz, a three-cycle pulse in tissue with $c=1540$ m/s has

$$\tau=\frac{3}{5\times10^6}=0.60~\mu\mathrm{s},$$

$$\mathrm{SPL}=c\tau=0.924~\mathrm{mm}.$$

Two axial reflectors need roughly $\mathrm{SPL}/2=0.462$ mm separation for their returned pulses to separate.

This is a pulse-length estimate, not a universal resolution criterion.

## Information used to form an image

- **Echo time:** estimates distance along the propagation path.
- **Beam direction and focus:** determine where echoes are assigned laterally.
- **Echo envelope:** controls displayed brightness after gain and compression.
- **Pulse-to-pulse phase change:** provides Doppler information about motion.

An ultrasound image depends on both tissue and instrument settings.

::: notes
:::

## Echo time and depth

The scanner commonly assumes a single speed $c_0=1540$ m/s:

$$z_{\rm displayed}=\frac{c_0 t}{2}.$$

For a uniform layer with true speed $c$ and true depth $z$,

$$z_{\rm displayed}=z\frac{c_0}{c}.$$

If $z=30$ mm and $c=1450$ m/s, the interface appears at $31.9$ mm.

::: notes
For multiple layers, time is 2 sum(d_l/c_l) for straight normal paths. Refraction complicates both coordinates. The notebook deliberately fixes c=1540 m/s while varying effective impedances to isolate reflection from speed error.
:::

## The imaging chain

Transmit pulse $\rightarrow$ propagation and scattering $\rightarrow$ received element voltages.

Then:

1. Delay and sum across receiver elements.
2. Estimate the echo envelope.
3. Apply gain and logarithmic compression.
4. Assign samples to positions and display brightness.

The MHz oscillations are not displayed directly as alternating bright and dark tissue.

## A-mode, M-mode, and B-mode

- **A-mode:** echo amplitude versus time or estimated depth on one line.
- **M-mode:** repeat one beam and display its depth profile over time to show motion.
- **B-mode:** brightness represents echo envelope; many lines form a cross-section.

A fluid region can appear dark because it produces little internal backscatter, even if it transmits sound well.

## A synthetic B-mode image

![Original simulated scattering object and its compressed echo-envelope image](figures/12_bmode.pdf){height=111mm}

::: notes
Original idealized simulation, fixed seed 31304. Random signed scatterer amplitudes and a low-scattering circular inclusion; Gaussian-modulated axial pulse and Gaussian lateral PSF, Hilbert envelope, -50 to 0 dB display relative to global maximum. No patient data, no calibrated scanner or detailed beam propagation. The right panel illustrates formation and texture, not a quantitative impedance map. Source script includes model parameters.
:::

## Receive beamforming

Each element receives a slightly different waveform because paths differ.

For a trial image position $\mathbf r$, calculate its travel time to each element, align the corresponding samples, and add them.

Signals consistent with that position add coherently. Other positions usually add less strongly.

Receive delays can change with depth: **dynamic receive focusing**.

::: notes
A receive sample time includes transmit propagation plus return distance/c. Avoid implying that receive delays alone undo transmit path variation. The next deck gives an explicit delay-and-sum expression. Real systems apply element weights and dynamic apertures.
:::

## Receive delay and sum

Let $u_m(t)$ be the signal from receiver element $m$ at position $\mathbf r_m$.

For a trial point $\mathbf r$, a simple beamformer evaluates

$$b(\mathbf r)=\sum_m w_m\,
 u_m\!\left(t_{\rm tx}(\mathbf r)+\frac{|\mathbf r-\mathbf r_m|}{c_0}\right).$$

$t_{\rm tx}$ is the modeled transmit travel time. $w_m$ are element weights.

The correct position aligns echoes across elements before summation.

::: notes
No need to implement this in the fundamentals notebook. The expression evaluates the sample appropriate to a trial location. It includes both transmit and receive travel times. A focused transmit field is more complex than one point-source path; t_tx denotes the modeled pulse arrival time. RF signal b is signed; subsequent envelope detection removes carrier phase.
:::

## Axial and lateral resolution

**Axial:** along the beam, governed strongly by pulse duration and bandwidth.

$$\Delta z\sim\frac{c\tau}{2}\approx\frac{N\lambda}{2}.$$

**Lateral:** across the beam, governed strongly by aperture, wavelength, and focus.

**Elevational:** out of the image plane; finite slice thickness mixes echoes from a volume.

Resolution can vary with depth and direction.

## Numerical example: axial separation

Two interfaces are 0.50 mm apart. Use $f_0=5$ MHz and $c=1540$ m/s.

Their echo-time separation is

$$\Delta t=\frac{2(0.50)}{1.54}=0.649~\mu\mathrm{s}.$$

A two-cycle pulse lasts $0.40~\mu$s; a five-cycle pulse lasts $1.00~\mu$s.

Which is more likely to separate these echoes? What will changing pulse duration leave unchanged about their arrival times?

::: notes
Two-cycle pulse is more likely to separate them. Pulse duration affects overlap, not geometric travel time. Pulse envelopes and chosen resolution criterion matter; do not promise exact resolution from a hard duration rule. Notebook uses Gaussian pulses and defines envelope FWHM explicitly.
:::

## Pulse overlap and axial resolution

![Two reflectors with the same separation but different Gaussian pulse-envelope widths](figures/12_pulse_overlap.pdf){height=110mm}

::: notes
Original coherent RF simulation with two equal positive reflectors at 30.0 and 30.5 mm; c=1.54 mm/us, f0=5 MHz. Gaussian pressure-envelope FWHM is 0.4 vs 1.0 us. Envelope is abs(hilbert(RF)). Arrival times do not move when the pulse broadens. Dashed vertical lines identify actual boundaries. Individual echoes interfere when overlapping. This figure uses the same pulse convention as the notebook; envelope FWHM is not a hard cutoff duration. Supports the previous numerical example without promising an exact two-point resolution threshold.
:::

## Sampling is separate from acoustic resolution

The RF digitizer samples a MHz electrical waveform. Its rate must accommodate the signal bandwidth.

Display depth spacing follows the chosen time-sample spacing:

$$\Delta z=\frac{c_0\Delta t_s}{2}.$$

A smaller displayed pixel does not shorten the pulse or narrow the acoustic beam.

Doppler PRF samples pulse-to-pulse variation; it is a different sampling rate.

## Numerical example: frame rate

Use maximum depth 80 mm and 128 scan lines. Assume one pulse per line, sequential acquisition, and no overhead.

$$t_{\rm line}\geq\frac{2(0.080)}{1540}=104~\mu\mathrm{s},$$

$$\mathrm{frame\ rate}\leq\frac{1}{128t_{\rm line}}
\approx75~\mathrm{frames/s}.$$

More lines or multiple transmit focal zones reduce this conventional frame-rate limit.

::: notes
This bound is for sequential focused-line imaging. Plane-wave and parallel-receive methods differ. Doppler ensembles take multiple pulses at a line and also consume time. Do not claim 75 fps as a general scanner maximum.
:::

## Gain and logarithmic display

**Time-gain compensation (TGC)** increases receiver gain for later echoes to compensate approximately for propagation loss.

A common envelope display uses

$$B=20\log_{10}\left(\frac{A_{\rm envelope}}{A_{\rm reference}}\right),$$

then clips the values to a chosen display range.

Gain can brighten a deep echo and also amplify noise. It cannot restore an echo that was not measured.

## Acoustic shadowing and enhancement

**Shadowing:** less sound reaches or returns from tissue beyond a strongly attenuating or reflecting structure.

**Posterior enhancement:** echoes beyond a low-loss region can appear brighter than comparable echoes along neighboring paths.

Both patterns can provide information, but neither is simply a map of local tissue brightness.

::: notes
Fluid spaces often have relatively low attenuation and low internal backscatter. Distinguish a boundary reflector, propagation attenuation, and intrinsic scattering of deeper tissue. Gain assumptions also affect visible artifacts.
:::

## Reverberation and refraction artifacts

- A pulse can bounce repeatedly between strong interfaces.
- The scanner may assign each later echo to a deeper reflector using $z=c_0t/2$.
- Refraction can make the assumed straight path incorrect.
- Sidelobes can assign off-axis echoes to the main beam.

Which artifact can produce regularly spaced extra echoes even when no additional interfaces exist?

::: notes
Reverberation. The notebook's optional reverberation model includes a finite number of internal bounces in one planar layer; it omits transducer-surface multiple reflections and 3D beam effects. Specular returns depend on angle, not only tissue impedance.
:::

## Notebook: interfaces and echoes

Open **04_ultrasound_interfaces.ipynb** and run all cells.

1. Compare pressure and intensity reflection at an interface.
2. Predict the sign of the reflected pressure before changing impedance.
3. Locate two layer boundaries using echo arrival times.
4. Change pulse duration and attenuation separately.
5. Explain what changes in the displayed depth strip.

::: notes
Guided activity. About 8 min for interface explorer, 12 min for layered echo explorer, 5 min to compare interpretations. Students do not implement the wave equation. They test analytic coefficients and travel times, then connect them to waveforms. Notebook includes a matched-impedance case and optional internal reverberation. Keep a static figure available if widgets fail.
:::

## Layered echo model

![Primary echo paths for the notebook's planar layer](figures/12_echo_paths.pdf){height=104mm}

::: notes
Original diagram. Medium 0 and medium 2 have the same impedance Z0. First interface at d, second at d+L, common speed c. Primary pressure returns are r01 at t1=2d/c and t01*r12*t10 at t2=2(d+L)/c before attenuation. The two transmission coefficients multiply for a deeper echo. This is why a deeper echo is not simply r12 times the launched pulse. Infinite planar interfaces and normal incidence; no geometric spreading.
:::

## Interpreting the notebook

- Why can a negative pressure reflection still produce a bright envelope pixel?
- Why can a matched-impedance boundary disappear even at a known depth?
- What changes when pulse duration increases but layer thickness stays fixed?
- Why do later reverberation echoes appear deeper than the actual layer?

Brightness alone cannot uniquely determine depth, impedance, attenuation, and beam geometry.

::: notes
Post-notebook interpretation. Envelope removes sign. No impedance contrast gives zero ideal normal reflection. Broader pulses overlap; travel times remain set by geometry and sound speed. Extra path length maps to apparent extra depth under a single-bounce assumption.
:::

## Acoustic exposure

Ultrasound does not use ionizing radiation, but it deposits energy in tissue.

- Absorption can produce heating.
- Pressure oscillations can produce mechanical effects.
- Thermal and mechanical indices help monitor exposure conditions.

Use appropriate settings and exposure duration for the imaging task.

::: notes
Exposure discussion. Source: https://www.fda.gov/radiation-emitting-products/medical-imaging/ultrasound-imaging . TI and MI are model-based indicators, not direct temperature or injury measurements. Avoid universal safety limits or clinical operating advice. This course's simulations do not estimate patient exposure.
:::

## References

- Prince and Links, *Medical Imaging: Signals and Systems*, 2nd ed.: chapter 11.
- [BMUS: Ultrasound Physics and Equipment](https://www.bmus.org/education-and-cpd/ultrasound-physics-and-equipment/).
- [NIBIB: Ultrasound](https://www.nibib.nih.gov/sites/default/files/2022-05/Fact-Sheet-Ultrasound.pdf).
- [FDA: Ultrasound Imaging](https://www.fda.gov/radiation-emitting-products/medical-imaging/ultrasound-imaging).

All figures in this deck are original simplified models.

::: notes
Textbook ordering checked against the [publisher’s second-edition table of contents](https://www.pearson.com/en-us/subject-catalog/p/medical-imaging-signals-and-systems/P200000003390/9780132145183). Section numbers refer to that edition; a different edition may use different page numbers.
:::
