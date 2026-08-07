---
topic: voynich-address-frequencies
title: "Do the addresses profile like a period alphabet? (the words-as-letters test)"
question: "Under the words-as-letters cipher hypothesis, the (mode, q, register, slot) address stream should carry a period language's letter statistics. Pre-registered: substitution-compatible with language L only if sorted-profile distance ≤1.5× the Latin–Italian scale AND unigram entropy within 0.3 bits AND repeat rate within 2×."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [derive_reference.py, address_frequencies.py]
runs: [run-2026-08-07q.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "entropy/TV identities", "reference sanity: derived Latin top letters are the Vulgate's e,i,t,u,a,s (asserted)", "references derived from real corpora (christos-c/bible-corpus; 2.87M Latin letters, 3.00M Italian; sha256 recorded in reference-stats.json)"]
verdict: "INCOMPATIBLE WITH SIMPLE SUBSTITUTION — both languages fail the pre-registered criteria (Latin C1/C2/C3 all fail; Italian fails C1/C2): the address system has too many working symbols (78 distinct; 26 carry 95%), 0.85 bits MORE unigram entropy than letters (4.83 vs ~3.98), and less sequential structure (H(next|prev) 4.64 vs ~3.5). BUT the failure mode is itself informative: the profile HEAD is strikingly language-like (top-6 addr 0.121/0.114/0.081/0.066/0.061/0.060 vs Latin 0.125/0.117/0.089/0.082/0.081/0.076), the addresses sit much closer to languages (TV ≈0.10) than to Zipf (0.19) or uniform (0.23), and every deviation — symbol surplus, flattened tail, weakened sequence structure — points in the direction a HOMOPHONIC substitution produces (several symbols per letter: the technology documented in Simeone de Crema's 1401 cipher). Recorded strictly as a direction with the overfitting hazard stated: any merging search 78→21 will 'find' something; only held-out validation could make it evidence."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Do the addresses profile like a period alphabet?

## Question

voynich-index-structure found an alphabet-sized address inventory
(26 addresses = 95% of traffic). The earned question: if each word
encodes one plaintext letter via its address (the words-as-letters
family of cipher hypotheses), the address stream must carry a period
language's letter statistics. References were derived from real
corpora — no frequencies from memory — and the criteria pre-registered.

## Method

Every paragraph token symbolized to (marker, q, register, slot),
including valueless words (register "0"): 34,485 symbols, 78 distinct.
References: Vulgate Latin and Italian bible letter streams (lowercase
a–z, spaces stripped to match the continuous-plaintext reading;
derive_reference.py records URLs and sha256). Criteria: C1
sorted-top-21 renormalized profile TV ≤ 1.5 × TV(Latin, Italian);
C2 |ΔH₁| ≤ 0.3 bits; C3 repeat rate within 2×. Baselines: Zipf(1)
and uniform.

## Key results

| Measure | Addresses | Latin | Italian |
|---|---|---|---|
| Sorted-profile TV to addresses | — | 0.1039 | 0.1024 |
| (scale: Latin↔Italian 0.0554; bar 0.0831 · addr↔Zipf 0.190 · addr↔uniform 0.231) | | | |
| Unigram entropy (bits) | **4.834** | 3.990 | 3.978 |
| Repeat rate (lag-1) | 0.0698 | 0.0258 | 0.0455 |
| H(next\|prev) (bits) | **4.640** | 3.521 | 3.433 |
| Verdict | | **INCOMPATIBLE** (C1,C2,C3 fail) | **INCOMPATIBLE** (C1,C2 fail) |

Profile heads: addr 0.121 / 0.114 / 0.081 / 0.066 / 0.061 / 0.060 ·
Latin 0.125 / 0.117 / 0.089 / 0.082 / 0.081 / 0.076.

## Interpretation

**Simple substitution at the address level is closed.** One address =
one letter fails all three ways: too many working symbols, too much
unigram entropy (+0.85 bits), too little sequential structure. This
is the honest headline, and it extends the program's long streak of
nulls protecting against wishful reading.

**The failure mode, however, is not generic.** The addresses are far
closer to language profiles than to power-law or uniform baselines,
and the head of the curve tracks Latin nearly value for value — the
mismatch lives in the tail (too many mid-frequency symbols). Symbol
surplus + flattened tail + weakened bigram structure is precisely the
signature of **homophonic substitution** — several cipher symbols per
plaintext letter, deployed by chanceries from Simeone de Crema (1401)
onward, exactly the manuscript's era. It is also producible by
non-linguistic generation, so it licenses a next question, not a
conclusion.

**The hazard, stated for the record**: a search over merges (78
addresses → ~21 classes) that "recovers" language statistics WILL
succeed by overfitting — that is the graveyard where a century of
Voynich decipherments lies. If attempted, it must be fit on half the
corpus and validated blind on the other half, with the validation
criteria pre-registered here first.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-address-frequencies/address_frequencies.py
# reference-stats.json is committed; to re-derive it:
#   python3 derive_reference.py Latin.xml Italian.xml  (URLs in script)
```
