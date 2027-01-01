# Full-Reptend Toroidal Field Study v0.1
**Creator credit:** Sydardta | **Date:** 2027-01-01 | **Status:** preliminary independent mathematical/physics exploration (not peer reviewed).

This release proposes an explicit embedding of modular remainder cycles in a torus and treats the complementary decimal digits as a candidate normalized bipolar control sequence. It does not claim discovery of a propulsion mechanism, gravity control, physical resonance, or experimental confirmation.

## Package
- The 24-second silent MP4 illustrates modular antipodes, the first twenty normalized sequences, and an axisymmetric toroidal field ansatz.
- `verify.py` regenerates the data and independently checks the exact arithmetic and numerical coordinate identities.
- `reptend_states.csv` contains every state, with the bipolar signal represented exactly as a rational numerator and denominator.
- `render_video.py` regenerates the visualization; `RESEARCH_NOTE.md` states the mathematical result, limits, and proposed tests.
- `LICENSE` is MIT; the proposed release applies its permissions to original code, data, documentation and accompanying animation insofar as copyright applies. Review this scope and credited name before public release.

## Reproduce
Python 3.10+ is sufficient for verification: run `python verify.py` from this directory. Rendering additionally requires NumPy, Pillow, FFmpeg with libx264 and DejaVu Sans fonts. The renderer uses the standard Linux DejaVu font paths; adjust those paths if necessary. Run `python render_video.py` from this directory. The renderer overwrites the local video. No network access or third-party media are required.

The waveform panels each use one normalized cycle, not a common sampling frequency. The field illustration is not a numerical solution to Maxwell's equations. The animation's moving markers are representational, not simulated particles.

## Suggested citation
Sydardta (2027), *Full-Reptend Toroidal Field Study*, v0.1, independent research software and preliminary note. DOI to be assigned only if deposited; no journal acceptance or peer review claimed.
