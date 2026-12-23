import numpy as np
rng = np.random.default_rng(23)
# mu-tau reflection matrix S: swaps generations 2,3
S = np.array([[1,0,0],[0,0,1],[0,1,0]], dtype=complex)
# Route A defining data acting on generation space: all proportional to identity
I3 = np.eye(3, dtype=complex)
parity = -I3            # orbifold parity eigenvalue (same all generations)
z4_phase = np.exp(2j*np.pi/4) * I3  # Z4^{3(B-L)} charge phase, generation-blind
gs_coeff = 3/4          # scalar GS coefficient (N_gen/4), no flavor matrix
print("parity is scalar x I:", np.allclose(parity, -I3))
print("Z4 action is scalar x I:", np.allclose(z4_phase, 1j*I3))
print("S is not scalar x I:", not np.allclose(S, S[0,0]*I3))
# Counterexample: generic Dirac Yukawa (form2) violating mu-tau reflection,
# while all Route A constraints (reps, N_gen=3, parity, GS coeffs) unchanged,
# since they depend only on representation content and generation count.
Ynu = rng.normal(size=(3,3)) + 1j*rng.normal(size=(3,3))
Ye  = np.diag([0.001, 0.02, 0.3]).astype(complex)  # diagonal charged leptons
# mu-tau reflection condition for Dirac: S Ynu S = Ynu^* (in Ye-diagonal basis)
viol = np.linalg.norm(S @ Ynu @ S - Ynu.conj())
print("reflection violation norm (generic Ynu):", round(float(viol),4))
# A reflection-symmetric Ynu exists but is a measure-zero subspace:
Ysym = np.array([[1, .2+.1j, .2-.1j],[.3-.2j, .5+.4j, .6],[.3+.2j, .6, .5-.4j]])
print("symmetric example violation:", round(float(np.linalg.norm(S@Ysym@S - Ysym.conj())),12))
# Flavor rotation of L,E,N species preserves all defining constraints but
# generically destroys the reflection condition -> constraints cannot imply it.
U = np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
Yrot = U.conj().T @ Ysym @ U
print("after generic flavor rotation, violation:", round(float(np.linalg.norm(S@Yrot@S - Yrot.conj())),4))
