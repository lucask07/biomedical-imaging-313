# Medical Imaging lectures

These draft decks assume 65-minute classes. Each has an editable Markdown source and a compiled PDF. The slides introduce imaging vocabulary while reviewing familiar signals-and-systems concepts. The system-response deck includes 20 minutes of guided work in the sampling notebook.

| Topic | Source | Slides |
|---|---|---|
| Physical signals and imaging modalities | [Markdown](01_physical_signals_and_modalities.md) | [PDF](01_physical_signals_and_modalities.pdf) |
| Signal theory for images | [Markdown](02_signal_theory.md) | [PDF](02_signal_theory.pdf) |
| System response | [Markdown](03_system_response.md) | [PDF](03_system_response.pdf) |
| X-ray physics | [Markdown](04_xray_physics.md) | [PDF](04_xray_physics.pdf) |
| X-ray detection | [Markdown](05_xray_detection.md) | [PDF](05_xray_detection.pdf) |
| X-ray applications and CT | [Markdown](06_xray_applications_and_ct.md) | [PDF](06_xray_applications_and_ct.pdf) |
| Physics of nuclear medicine | [Markdown](07_nuclear_medicine_physics.md) | [PDF](07_nuclear_medicine_physics.pdf) |
| Planar scintigraphy | [Markdown](08_planar_scintigraphy.md) | [PDF](08_planar_scintigraphy.pdf) |
| Emission computed tomography | [Markdown](09_emission_computed_tomography.md) | [PDF](09_emission_computed_tomography.pdf) |
| Ultrasound waves and interfaces | [Markdown](10_ultrasound_waves_and_interfaces.md) | [PDF](10_ultrasound_waves_and_interfaces.pdf) |
| Ultrasound Doppler and beams | [Markdown](11_ultrasound_beams_and_doppler.md) | [PDF](11_ultrasound_beams_and_doppler.pdf) |
| Ultrasound image formation | [Markdown](12_ultrasound_image_formation.md) | [PDF](12_ultrasound_image_formation.pdf) |

[Instructor guide](instructor_guide.md) contains timing, discussion responses, and teaching-resource suggestions. Instructor notes also appear in the Markdown inside `::: notes` blocks; the student PDFs omit them. References appear at the end of each deck. Exact textbook sections can be assigned once the edition is specified.

## Preparation covered

The modality deck includes the imaging chain, free-space wavelength and photon energy, and introductory Poisson count statistics and SNR. The signal-theory deck adds angular spatial frequency, two-dimensional Fourier conventions, complex magnitude and phase, and rectangle/sinc and Gaussian transform pairs. The system-response deck connects spatial convolution to frequency multiplication, develops separable Gaussian responses and directional resolution, and explains DC normalization of MTF and finite-pixel contrast loss below Nyquist.

The instructor guide retains 65-minute teaching plans, including a 20-minute guided notebook block in system response. Some existing figures act as reference material when more time is needed for calculation or discussion.

## Radiography module

The physics deck begins with chest radiography, mammography, and fluoroscopy before developing the tube spectrum and the attenuation model. The detection deck reserves 20 minutes for the guided insert-visibility activity, with static image and profile comparisons ready to use in class. The CT deck follows one two-insert model through projections, a sinogram, and a visual comparison of backprojection and filtered backprojection. Each Markdown source includes a 65-minute plan in its instructor notes.

The externally sourced images are archived locally with [image credits and licenses](photos/credits.md). To regenerate the synthetic radiography and CT figures, run this from the repository root:

```bash
python lectures/generate_radiography_figures.py
```

The generated figures and the archived images are included for offline slide compilation.

## Edit and rebuild

Edit slide text in the relevant `.md` file. A `##` heading starts a slide. Ordinary Markdown, tables, and `$...$` / `$$...$$` equations compile through Pandoc and Beamer. Keep instructor guidance inside `::: notes` blocks.

Nested bullets use four spaces for each level of indentation:

```markdown
- **Physical signal:** definition.
    - Guiding question or example.
        - Further detail, if needed.
```

Beamer supports three bullet levels. Prefer one or two levels on teaching slides so the hierarchy remains easy to follow.

### Progressive reveals (slide builds)

A line containing three spaced dots, `. . .`, pauses a slide before revealing the following content:

```markdown
## A two-stage slide

First half of the content.

. . .

Second half of the content.
```

The PDF contains two consecutive pages: the first shows the first part, and the second adds the remaining content. Both retain the same slide number. Advance one PDF page to reveal the next build. This works for paragraphs, lists, figures, and equations. Add another pause for another reveal. Builds are opt-in; the current decks do not reveal content in stages unless a pause is added.

See [Pandoc's pause documentation](https://pandoc.org/MANUAL.html#inserting-pauses).

### Compilation

From the repository root, with the scientific Python environment active:

```bash
python lectures/build_slides.py
```

To rebuild one deck:

```bash
python lectures/build_slides.py 03_system_response.md
```

Requirements: Python packages from the repository's `requirements.txt`, Pandoc, and a TeX distribution with XeLaTeX, Beamer, fontspec, and TeX Gyre Heros. On macOS, Pandoc and MacTeX provide the document tools. The script reports missing commands rather than installing software.

`theme.tex` supplies the common 16:9 layout and footer: Medical Imaging on the left, UST ECE, ENGR 313 centered, and slide number on the right. Title pages omit dates and meeting numbers. Keep `date: ""` in the Markdown metadata to prevent automatic date insertion. `generate_figures.py` creates scientific simulation figures in `figures/`; it uses no patient data, network downloads, or randomness. These PDF figures are included for portable rebuilding. Logs, numerical verification, TeX intermediates, and review images belong in ignored `build/lectures/`.

The slides are original drafts informed by the linked teaching resources. External images used in the radiography module are credited with their individual licenses. The scientific figures are simplified models, not clinical images. No repository license has been selected.

## Ultrasound module

Three 65-minute decks follow the second-edition Prince and Links sequence: waves and propagation; Doppler followed by beam formation and focusing; then instrumentation and pulse-echo imaging. Each includes numerical examples. The third meeting reserves 25 minutes for the [interface and echo notebook](../notebooks/04_ultrasound_interfaces.ipynb). The [ultrasound instructor guide](ultrasound_instructor_guide.md) includes timing, model assumptions, numerical results, a textbook crosswalk, six added figure placements, and rebuilding instructions.

Regenerate the original ultrasound figures before building the decks:

```bash
python lectures/generate_ultrasound_figures.py
python lectures/build_slides.py 10_ultrasound_waves_and_interfaces.md 11_ultrasound_beams_and_doppler.md 12_ultrasound_image_formation.md
```
