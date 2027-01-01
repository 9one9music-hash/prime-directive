# Preliminary note: antipodal symmetry of full-reptend remainder embeddings and candidate toroidal field modulation

## Abstract
For a decimal full-reptend prime p, construct an embedding of the nonzero modular remainder sequence in a standard torus. The half-cycle involution induced by multiplication by −1 becomes central spatial inversion. The same modular symmetry makes a normalized digit signal anti-periodic. We discuss a solenoidal azimuthal magnetic-field ansatz modulated by that signal as a starting point for comparisons with conventional excitation. The arithmetic and embedding are exact; electromagnetic performance has not been established.

## Derivation
Let L=p−1 and k=L/2. Let r_i=10^i mod p in {1,...,p−1}, and d_i=floor(10r_i/p). Since 10 has order L, 10^k≡−1 mod p. Therefore r_(i+k)=p−r_i. Since p is coprime to 10 and r_i is nonzero, 10r_i/p is nonintegral and d_(i+k)=9−d_i.

Define phi_i=2πi/L and theta_i=2πr_i/p. Embed each state as X_i=((R+a cos theta_i)cos phi_i,(R+a cos theta_i)sin phi_i,a sin theta_i), for R>a>0. At i+k, phi shifts by π and theta transforms to −theta modulo 2π. Thus X_(i+k)=−X_i exactly. This embedding is a chosen construction; it does not establish that a torus is generated in physical space by prime numbers. A Möbius strip and a torus are not topologically equivalent.

Let s_i=(2d_i−9)/9. Then s_(i+k)=−s_i and the sum over one period is zero. The discrete Fourier transform has zero even-index bins, including DC, because each paired term is multiplied by 1−exp(−πim). This holds for any half-wave antisymmetric sequence and is not unique to full-reptend primes.

## Candidate physical model
In cylindrical coordinates (rho,phi,z), choose B=B0 s(t) f(rho,z) e_phi, with an axisymmetric smooth profile regular at rho=0 (e.g. f=rho/R times exp(−((rho−R)^2+z^2)/a^2)). Its divergence is zero because only the azimuthal component is present and independent of phi. This is a kinematic ansatz, not a complete solution. Discrete transitions in s must be smoothed or modeled with finite bandwidth. Faraday induction, Ampère–Maxwell, boundary conditions, source currents, losses and stress-energy remain to be evaluated. There is no demonstrated link to antigravity, reactionless propulsion, cloaking or UAP.

## Proposed independent tests
1. Compare discrete Fourier spectra of all 20 sequences against matched sinusoidal, square-wave, pseudorandom and non-FRP half-wave anti-periodic controls. Match RMS, waveform bandwidth and observation duration; choose common sample rate or common fundamental explicitly.
2. Compute induced electric fields and required currents for a specified coil geometry using Maxwell equations. Compare heating, energy, impedance and field uniformity against controls.
3. Test optical signatures using calibrated, low-energy laboratory models; report null results and uncertainties. Do not infer gravitational lensing from ordinary optical refraction.
4. Check prior art and mathematical literature before asserting novelty; share code/data and seek independent review.

## References and context
- Midy's theorem: https://mathworld.wolfram.com/MidysTheorem.html
- Decimal expansion and full periods: https://mathworld.wolfram.com/DecimalExpansion.html
- Princeton Plasma Physics Laboratory, introductory tokamak magnetic fields: https://suli.pppl.gov/2022/course/Wilks_SULI22_Tokamaks.pdf
- Bobrick and Martire, Introducing physical warp drives, Classical and Quantum Gravity 38 (2021), DOI: 10.1088/1361-6382/abdf6e. Cited as speculative relativistic context, not validation of the present model.
