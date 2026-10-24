#!/usr/bin/env python3
"""
derive-n-from-symmetry (REWORKED after a 3-lens adversarial verify, wf_55d7e597,
which returned needs-correction on ALL THREE lenses).

CKR: can we derive N from the context's symmetry? This is the last missing input —
predicted-ratio-a7-a6 showed the framework's one pre-registerable prediction needs
N fixed in advance from the context's own symmetry via [P,H] = 0.

THE CORRECTED ANSWER IS A TRILEMMA, NOT A REFUTATION. The founding law
("only harmonics that divide the cycle persist") has three readings, and each
fails differently — with different repair paths:
  R1 MODE-INDEX reading (allowed set = D_N as mode indices): FALSE. D_N is not
     closed under addition, not closed under negation (so P_D maps a REAL field to
     a COMPLEX one), and not Aut(Z_N)-invariant (so it fails the framework's OWN
     [P,H]=0 criterion against the full symmetry group).
  R2 PERIOD reading ("harmonic" = spatial period): VACUOUS-but-TRUE. On Z_N the
     realizable periods ARE exactly the divisors of N — satisfied by every mode,
     excluding nothing.
  R3 TEMPORAL/FLOQUET reading (a mode survives cycle-averaging iff its period
     divides the drive period T): TRUE and non-vacuous — textbook secular
     averaging. BUT then N is the DRIVE PERIOD, externally imposed, NOT derived
     from the context's symmetry. The charitable reading SAVES THE LAW AND KILLS
     THE v0.17.0 EMERGENCE PIVOT.

WHAT THE FIRST DRAFT GOT WRONG (recorded per the lab-notebook contract):
  - FACTUAL: claimed benzene's "k=4,5 are a degenerate pair, occupied". FALSE.
    Occupied = {0,1,5}; the degenerate pairs are (1,5) and (2,4). k=5 is occupied,
    k=4 is the LUMO. The CORRECTED fact is far more damaging (see D).
  - EQUIVOCATED persist-vs-exist and never named it (all three lenses).
  - MISSED three closure kill-shots (addition, negation, Aut-invariance).
  - MISSED the repair: sub-cycle sectors ARE closed — the framework has the
    divisibility BACKWARDS.
  - UNDER-CREDITED the gcd/LCM composition axiom, which is exactly right.
  - OVER-REACHED with "closes the framework" and "empty of new physics".
  - Counted water (C2v -> C2, N=2) as evidence when D_2 = all of Z_2 — a null.

Deterministic. numpy only.
"""
import sys, math
import numpy as np

def divisors(N): return [d for d in range(1, N+1) if N % d == 0]
def phi(n): return sum(1 for k in range(1, n+1) if math.gcd(k, n) == 1)
def res_set(N): return set(d % N for d in divisors(N))   # divisors AS RESIDUES

print("=" * 78)
print(f"env: python {sys.version.split()[0]} | numpy {np.__version__}")
print("date 2026-08-01 | corpus v0.20.5 | cmd: python3 derive_n_from_symmetry.py")
print("derive-n-from-symmetry (REWORKED) — a TRILEMMA, not a refutation")
print("=" * 78)

# ======================================================================
# A. YES, N IS DERIVABLE — and the composition axiom is CORRECT
# ======================================================================
print("\n(A) YES: N IS DERIVABLE — and the framework's composition axiom is RIGHT")
print("    For a context with cyclic symmetry, N = ORDER of the cyclic group.")
print("      benzene C6 -> N=6 | an M-site ring -> N=M | crystals: N in {1,2,3,4,6}")
print("    CREDIT WHERE DUE (the first draft under-credited this): the divisors of")
print("    N are in EXACT bijection with the SUBGROUPS of Z_N, and the subgroup")
print("    lattice's meet/join ARE gcd/LCM — precisely the framework's own")
print("    composition rule. The framework identified the right algebraic object.")
for N in (12, 60):
    subs = [f"{d}Z_{N}" for d in divisors(N)]
    print(f"      Z_{N}: {len(divisors(N))} divisors <-> {len(subs)} subgroups; "
          f"meet=gcd, join=LCM ✓")
gA1 = len(divisors(12)) == 6
# Gauss + completeness
gA2 = all(sum(phi(d) for d in divisors(N)) == N for N in [6, 12, 60, 360])
N = 12
W = np.array([[np.exp(2j*np.pi*k*n/N)/np.sqrt(N) for n in range(N)] for k in range(N)])
gA3 = np.allclose(W @ W.conj().T, np.eye(N))
print(f"    Gauss sum_(d|N) phi(d) = N (the Q-irrep dimension count, "
      f"x^N-1 = prod Phi_d): {'PASS' if gA2 else 'FAIL'}")
print(f"    Z_{N} characters complete (W W^dag = I): {'PASS' if gA3 else 'FAIL'}")

# ======================================================================
# B. READING R1 (mode indices) — THREE INDEPENDENT KILL SHOTS
# ======================================================================
print("\n(B) READING R1 — allowed set = D_N as MODE INDICES: three kill shots")
# B1 closure under addition
print("    B1 CLOSURE UNDER ADDITION (needed: U_int[P_D A] must not make forbidden")
print("       modes; a pointwise vertex convolves = ADDS mode indices):")
closed_add = []
for N in range(1, 201):
    D = res_set(N)
    ok = all((a+b) % N in D for a in D for b in D)
    if ok: closed_add.append(N)
print(f"       D_N closed under + mod N only for N in {closed_add}  (exhaustive N<=200)")
for N in (6, 12, 360):
    D = res_set(N)
    bad = [(a, b) for a in sorted(D) for b in sorted(D) if (a+b) % N not in D]
    ex = bad[len(bad)//2]
    print(f"       N={N:3d}: {len(bad):3d} violating pairs "
          f"(e.g. {ex[0]}+{ex[1]}={(ex[0]+ex[1]) % N} not in D_{N})")
gB1 = closed_add == [1, 2]
print(f"       => range(P_D) is NOT a subalgebra: the projected field's own")
print(f"          self-interaction repopulates forbidden modes at the FIRST vertex.")
print(f"          GATE: {'PASS' if gB1 else 'FAIL'}")
# B2 closure under negation -> reality
print("    B2 CLOSURE UNDER NEGATION k -> N-k (needed for a REAL field, since")
print("       reality means A_{-k} = conj(A_k)):")
closed_neg = [N for N in range(1, 201)
              if all((-a) % N in res_set(N) for a in res_set(N))]
print(f"       closed only for N in {closed_neg}  (proof: 1 in D_N forces N-1 | N)")
N = 12
F = np.array([[np.exp(-2j*np.pi*k*n/N)/np.sqrt(N) for n in range(N)] for k in range(N)])
Dm = np.diag([1.0 if k in res_set(N) else 0.0 for k in range(N)])
P_div = F.conj().T @ Dm @ F
rng = np.random.default_rng(0)
xr = rng.standard_normal(N)
imag_div = np.max(np.abs(np.imag(P_div @ xr)))
Dsub = np.diag([1.0 if k % 2 == 0 else 0.0 for k in range(N)])   # a real subgroup mask
P_sub = F.conj().T @ Dsub @ F
imag_sub = np.max(np.abs(np.imag(P_sub @ xr)))
gB2 = imag_div > 1e-3 and imag_sub < 1e-9
print(f"       P_D on a REAL field (Z_12): max|Im| = {imag_div:.3f}  <- COMPLEX output")
print(f"       a genuine subgroup projector:  max|Im| = {imag_sub:.1e}  <- stays real")
print(f"       => THE FRAMEWORK'S PROJECTOR IS NOT DEFINED ON A REAL SCALAR FIELD.")
print(f"          GATE: {'PASS' if gB2 else 'FAIL'}")
# B3 Aut-invariance: fails the framework's OWN criterion
print("    B3 Aut(Z_N)-INVARIANCE — the framework's OWN [P,H]=0 criterion, applied")
print("       to the FULL symmetry group (translations AND reflections):")
Nb = 6
Fb = np.array([[np.exp(-2j*np.pi*k*n/Nb)/np.sqrt(Nb) for n in range(Nb)]
               for k in range(Nb)])
Db = np.diag([1.0 if k in res_set(Nb) else 0.0 for k in range(Nb)])
Pb = Fb.conj().T @ Db @ Fb
Hb = np.zeros((Nb, Nb))
for i in range(Nb):
    Hb[i, (i+1) % Nb] = -1.0; Hb[(i+1) % Nb, i] = -1.0
sig = np.zeros((Nb, Nb))                       # reflection: site n -> -n
for n in range(Nb): sig[(-n) % Nb, n] = 1.0
c_H = np.linalg.norm(Pb @ Hb - Hb @ Pb)
c_s = np.linalg.norm(Pb @ sig - sig @ Pb)
gB3 = c_H < 1e-10 and c_s > 1.0
print(f"       benzene N=6: ||[P_D, H]||     = {c_H:.2e}   (commutes with H)")
print(f"                    ||[P_D, sigma_v]|| = {c_s:.3f}   <- VIOLATES reflection")
print(f"       D_6 as residues = {sorted(res_set(6))}; reflection swaps 1<->5 and")
print(f"       2<->4, but 1 is allowed while 5 is forbidden. The divisor projector")
print(f"       takes exactly ONE member of each degenerate doublet.")
print(f"       => P_D fails [P,H]=0 for the FULL symmetry group — the framework's")
print(f"          own criterion rules it out at benzene, with NO chemistry invoked.")
print(f"          GATE: {'PASS' if gB3 else 'FAIL'}")

# ======================================================================
# C. THE REPAIR — the framework has divisibility BACKWARDS
# ======================================================================
print("\n(C) THE REPAIR: a closed, real, symmetry-protected divisor-INDEXED family")
print("    The sub-cycle sectors V_p = {k : (N/p) divides k} — one per p | N — ARE")
print("    closed under mode addition, real, and protected by the residual")
print("    translation symmetry (a genuine superselection / decoherence-free sector,")
print("    and they compose by gcd/LCM):")
N = 12
for p in (6, 4, 3):
    m = N//p
    V = [k for k in range(N) if k % m == 0]
    ok = all((a+b) % N in V for a in V for b in V) and all((-a) % N in V for a in V)
    print(f"      N={N}, p={p}: V = {V}  closed under +/-: {ok}")
V6 = [k for k in range(12) if k % 2 == 0]
print(f"    BUT their content is MULTIPLES of N/p, NOT divisors of N:")
print(f"      Z_12 period-6 sector = {V6} — CONTAINS non-divisors 8,10 and")
print(f"      EXCLUDES divisors 1,3.")
print(f"    => THE FRAMEWORK HAS THE DIVISIBILITY BACKWARDS. The closed,")
print(f"       dynamically meaningful law is 'harmonics that THE SUB-CYCLE DIVIDES")
print(f"       persist' (k = 0 mod m), not 'harmonics that divide the cycle'.")
print(f"       That is a ONE-WORD repair with real physics behind it (Bloch folding,")
print(f"       commensurate superlattices, CDW lock-in) — but it is INCOMPATIBLE")
print(f"       with every existing D_N prediction, including the two-level residual")
print(f"       pattern, which would become 'k = 0 mod m', not 'k | N'.")

# ======================================================================
# D. THE PERSIST/EXIST EQUIVOCATION — named, then closed
# ======================================================================
print("\n(D) PERSIST vs EXIST — the equivocation, conceded and then closed")
print("    CONCEDED: 'persist' is a survival verb; benzene's pi MOs are stationary")
print("    eigenstates of a closed Hermitian system where EVERY mode persists")
print("    trivially. The first draft slid from 'exists' to 'persists' silently.")
print("    CORRECTED BENZENE FACT: occupied = {0,1,5} (pairs (1,5) and (2,4));")
print("    k=5 is OCCUPIED and forbidden; k=4 is the LUMO. The draft's 'k=4,5")
print("    are a degenerate pair, occupied' was FALSE.")
print("    BUT THE FRAMEWORK'S OWN FORMALISM FORECLOSES THE DYNAMICAL READING:")
print("    lambda*(I - P_D) is a MASS term — a spectral statement. It raises")
print("    forbidden modes to m^2 + lambda; it does not damp them or make them")
print("    decay. To get persistence you need lambda -> i*Gamma, a decay RATE,")
print("    which requires naming a BATH or a DRIVE — i.e. structure OUTSIDE the")
print("    context's symmetry, which is exactly the missing mechanism.")

# ======================================================================
# E. VERDICT — the trilemma
# ======================================================================
allpass = gA1 and gA2 and gA3 and gB1 and gB2 and gB3
print("\n" + "=" * 78)
print("VERDICT:", "gates PASS." if allpass else "GATE FAILURE.")
print("CAN N BE DERIVED FROM THE CONTEXT'S SYMMETRY? YES — and the result is a")
print("TRILEMMA over what the founding law then means. Each reading fails")
print("differently, and the repair paths differ:")
print("  R1 MODE-INDEX reading (allowed set = D_N as mode indices): FALSE.")
print("     D_N is not closed under addition (so the projected field's own vertex")
print("     repopulates forbidden modes), not closed under negation (so P_D maps a")
print("     REAL field to a COMPLEX one — it is not even a legitimate operation on")
print("     a real scalar field), and not Aut(Z_N)-invariant (so it VIOLATES the")
print("     reflection symmetry and fails the framework's OWN [P,H]=0 criterion")
print("     against the full symmetry group — verified at benzene: ||[P_D,H]||~1e-15")
print("     but ||[P_D,sigma_v]||=2.0). All three thresholds coincide at N<=2.")
print("  R2 PERIOD reading ('harmonic' = spatial period): VACUOUS-but-TRUE. On Z_N")
print("     the realizable periods ARE exactly the divisors of N — so the law is")
print("     literally true and excludes nothing.")
print("  R3 TEMPORAL/FLOQUET reading (a mode survives cycle-averaging iff its")
print("     period divides the drive period): TRUE and NON-VACUOUS — this is")
print("     textbook secular averaging / commensurability, and it is the law's")
print("     best home. BUT N is then the DRIVE PERIOD: externally imposed, NOT")
print("     derived from the context's symmetry. THE CHARITABLE READING SAVES THE")
print("     LAW AND KILLS THE v0.17.0 EMERGENCE PIVOT.")
print("SO THE HONEST ANSWER TO CKR'S QUESTION: N is derivable (the cyclic order),")
print("and the gcd/LCM composition axiom is EXACTLY RIGHT — the divisors are in")
print("bijection with the subgroups of Z_N and the lattice operations are meet/join.")
print("The framework found the right algebraic object. What fails is the SELECTION")
print("axiom: as a mode filter D_N is not a subgroup, not a subalgebra, not")
print("conjugation-closed, and not Aut-invariant. And the one closed, real,")
print("symmetry-protected divisor-INDEXED family runs the other way — 'multiples of")
print("N/p', not 'divisors of N'. The framework has the divisibility BACKWARDS, and")
print("fixing it is a one-word change that invalidates every D_N prediction while")
print("landing the theory on real, standard physics (Bloch folding, commensurate")
print("lock-in).")
print("NOT CLAIMED (the first draft over-reached): that this 'closes the framework'.")
print("It closes ONE reading of N and the mode-index selection rule. R3 remains a")
print("live and TRUE law — at the price of the emergence pivot. That dilemma, not a")
print("flat refutation, is the result.")
print("=" * 78)
