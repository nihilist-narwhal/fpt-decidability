# Route A bridge: resolution / local uniformization ⇒ (R4), UKP ⇒ decidability of Th(F_p((t)), t)

> **Dependency update.** Arguments below invoking arbitrary-arity purely transcendental immediate transfer from Popescu require a replacement input. The supplied v9 statement and the obstruction in its one-generator proof are audited separately. [Source check and scope](POPESCU_V9_SOURCE_CHECK.md)

*Status: working memo, 2026-12-08. I wrote it as an outside reader of the campaign repo and the cited sources. Nothing here is audited. I edited no existing repo file and committed nothing.*

**Epistemic tags used throughout.**
- **[read]**: I checked this by reading the source text (repo file, arXiv PDF, or Bhatt–Kollár PDF).
- **[inferred]**: my own argument or reading. It needs checking by Sylvy and Mariana.

**Link labels** (one per arrow):
- **[Published]**: a refereed or arXiv result, with the exact number.
- **[Campaign-audited]**: a campaign file and label. I give the audit status as stated in the repo. I did not re-audit.
- **[Lean-claimed]**: claimed by the Bhatt–Kollár-hosted Lean release. The printed proofs are conditional.
- **[Open]**: no proof is known to me.

---

## 0. Summary verdict

Route A splits in two. **Pillar 2, the coarsening step (R4)_D for every D, follows from resolution over F-finite fields.** That gives (R4) restricted to fields of p-degree ≤ 1, via ADF Prop. 2.3 and Lemma 2.2. It also follows from the campaign's own short argument in THREE_TRANSFER_ROUTES §3. So Pillar 2 is **Lean-claimed**, conditional in print on PF_F and SC_F. The same input gives, through ADF Cor. 1.6, an algorithm for the existential theory of (F_p((t)), t). **Pillar 1, the cofinal step, does not follow from absolute LU over F_p, from resolution over F-finite fields, or from the Knaf–Kuhlmann criterion.** Pillar 1 is H_D^{plain,cof}, equivalently all-degree UKP_n via HP-3(2). It is K_1 ≼_∃ K_2 for cofinal extensions of models of T_imp, where the valuation is nontrivial on the base, O_{K_1} is non-noetherian, and the rank is ≥ 2 for nonstandard models. All three results above are about places trivial on the base, or about regularity over F_p, which is not smoothness over O_{K_1}. What Pillar 1 needs is an arithmetic, relative, defect-sensitive statement. Examples are Néron/Popescu-type ind-smoothness or Artin approximation for O_{K_1} → O_{K_2}. In char p this is known only in special cases: immediate *purely transcendental* extensions (Popescu), and the excellent DVR base F_p(t)^h (ADF Thm 4.12 / Artin approximation). Given both pillars, I get decidability of Th(F_p((t)), t) by a short standard argument [inferred]: Robinson gives model completeness of T_imp, then combine with ADF ∃-decidability. **This argument does not need F_p(t)^h ⊨ T_imp or completeness of T_imp**, which P18(4) does use. **"Resolution ⇒ decidability of the full theory Th(F_p((t)), t)" is not a published theorem anywhere that I could find.** The published results conditional on resolution cover only the existential and universal fragments (Denef–Schoutens, ADF; Macintyre–Schoutens as reported by Kuhlmann).

---

## 1. Definitions used (from the campaign) [read]

- **T_imp** = (A1)+(A2)+(A3)+(A4)+(A5). Source: CORE_SPINE_T1_TO_T16.md §0; README.
  - (A1) T_df^imp: henselian, defectless, imperfect, residue field F_p, value group a Z-group with v(t) = 1, [K:K^p] = p.
  - (A2) fine-ball extremality.
  - (A3) Farkas additive box/valuation duality.
  - (A4) exact Cohen–Schmid–Witt reciprocity.
  - (A5) Artin–Winters curve scheme T_AW^imp, used only on the lower field K_1.
  - The campaign claims T_imp is r.e. and true in F_p((t)) and in F_p(t)^h.
- **UKP_n.** For K_1 ⊆ K_2 ⊨ T_imp, P ∈ O_{K_1}[X_1..X_n], m ∈ Γ_{K_1,≥0}:
  (∃x ∈ O_{K_2}^n, v(P(x)) > m) ⇒ (∃x ∈ O_{K_1}^n, v(P(x)) > m).
- **H_D^{plain}.** A smooth geometrically integral K_1-variety of dim ≤ D with a K_2-point has a K_1-point.
  - "cof" means K_1 ⊆ K_2 cofinal. "gen" means arbitrary embeddings.
  - Source: SURFACE_TRANSFER_AND_A5_DIM2.md §0.
- **(R4)_D = BQ-w** (SURFACE …, S2).
  - w is the coarsening of v_2 with O_w = {x : v_2(x) ≥ γ for some γ ∈ Γ_1}. It is trivial on K_1.
  - E = K_2w, with its induced fine valuation.
  - Statement: if Y is smooth geometrically integral over K_1, dim ≤ D, and Y(K_2) ≠ ∅, then Y(E) ≠ ∅.
  - Supporting facts: S2(1) says E/K_1 is regular. F4 says E ⊨ (A1)–(A4). S2(3) says BQ-w is tautological when the embedding is cofinal (then w is trivial).
- **ADF's (R4)** (ADF §2) [read]. Every large field K is existentially closed in every extension F/K that carries a valuation trivial on K with Fv = K.

---

## 2. Dependency graph

```mermaid
flowchart TD
  LEANF["Lean-claimed: resolution over F-finite fields (res-F-finite Thm 1.1/1.2; overview Thm C, Thm M). Printed proof assumes PF_F, SC_F"]
  LEANLU["Lean-claimed: absolute LU / resolution over F_p and QE schemes (res-local-uniformization Thm A, Cor B: PF; res-quasi-excellent Cor E: PF_F, SC_F, Temkin input I0 in residue char 0)"]
  R1["(R1) restricted to base fields of p-degree at most 1"]
  R4ADF["ADF (R4) restricted to large fields of p-degree at most 1 (ADF Prop 2.3, Lemma 2.2, Fehm Lemma 9)"]
  KK["Knaf-Kuhlmann 2606.01310 Thm 5: large K, rational place trivial on K: K e.c. in F iff LU"]
  R4C["Campaign Pillar 2: (R4)_D = BQ-w for all D"]
  ROUTES["Campaign THREE_TRANSFER_ROUTES section 3: proper regular model plus largeness gives BQ-w"]
  ADF46["ADF Cor 4.6 + Rem 4.18 with (K,v)=(K_2,w), C=K_1, Kv=E"]
  EXI["ADF Cor 1.6 / Thm 4.12: Th_exists(F_p((t)), F_p(t)) decidable"]
  P1["OPEN Pillar 1: H_D plain cof for all D, i.e. K_1 e.c. in E for cofinal extensions of models"]
  REL["OPEN: relative uniformization / ind-smoothness / Artin approximation over non-noetherian O_K1 (char p, immediate and value-group parts)"]
  POP["Published partial: Popescu (pure transcendental immediate, char p); ADF Thm 4.12 for excellent DVR base"]
  S2["Campaign Thm S2(2): (R4)_D gives H gen iff H cof"]
  HP3["Campaign Thm HP-3(2): H_n plain cof + (R4)_n gives all-degree UKP_n"]
  GEN["H_D plain gen for all D"]
  EC["K_1 e.c. in K_2 for all models K_1 in K_2 (direct locus argument)"]
  MC["T_imp model complete (Robinson test)"]
  P18["Campaign P18(4): all UKP_n + (A2) gives model complete, complete, decidable (audit pending)"]
  DEC["Th(F_p((t)), t) decidable"]
  SOUND["Campaign claim: T_imp r.e. and true in F_p((t))"]

  LEANF --> R1 --> R4ADF
  R4ADF --> ADF46 --> R4C
  LEANF --> ROUTES --> R4C
  KK -.-> R4ADF
  R4ADF --> EXI
  LEANLU -. "does not give" .-> P1
  REL --> P1
  POP -.-> REL
  R4C --> S2
  P1 --> S2 --> GEN --> EC --> MC
  P1 --> HP3
  R4C --> HP3 --> P18
  MC --> DEC
  EXI --> DEC
  SOUND --> DEC
  P18 --> DEC
```

---

## 3. Links and labels

| # | Link | Label | Notes (read / inferred) |
|---|---|---|---|
| L1 | Resolution of every integral separated finite-type X over an F-finite field k by one blowup with W regular | **[Lean-claimed]** res-F-finite.pdf **Theorem 1.1** (log resolution, "Theorem L_F") and **Theorem 1.2**. Overview **Thm C** (row "field of char p with [k:k^p] < ∞"), **Thm M** (`logResolutionOfFiniteFrobenius`). | [read] Printed Thms 1.1–1.2 are "proved here assuming PF_F and SC_F". The open inputs of the series are PF_F, SC_F, SC; Part 2b needs only PF_F, SC_F (res-F-finite §1.3). The overview says the Lean build has no axiom, sorry or opaque. I did **not** build or audit it (Lean 4.33.1, Mathlib 0df444a3…). Appendix A/B marks some proofs as code **N** ("printed proof is [1a]'s, formalization not read to confirm"). [inferred] The Temkin-derived **Theorem I0** (res-quasi-excellent §1.2) concerns quasi-excellent local **Q**-algebras. It is **not** used for char-p varieties, so it does not enter this chain. |
| L2 | L1 ⇒ (R0)/(R1) restricted to base fields K with [K:K^p] ≤ p, hence to every field ≡ a model of (A1) or to E | **[Published]** definitional, via ADF **Def. 2.1**, **Lemma 2.2(1)**. | [read] ADF "resolution" means proper birational Y → X with Y *regular* (not smooth). That matches L1. Base fields: models of (A1) and E have p-degree 1 (F4 for E), so they are F-finite. Elementary extensions also have p-degree 1. |
| L3 | (R1)\|_K ⇒ (R2)\|_K ⇒ (R3)\|_K ⇒ (R4)\|_K for each fixed base K | **[Published]** ADF **Prop. 2.3**; ingredients **Lemma 2.2(2),(3)**; Fehm, manuscripta math. 134 (2011) **Lemma 9**; Kuhlmann Adv. Math. 188 (2004) Thm 13 (proof flagged as flawed by Knaf–Kuhlmann). | [read the proofs] Each implication is proved one base field at a time. The (R3) ⇒ (R4) step uses the completion ≅ K((t)) (ADF Prop. 4.2) and largeness of K. [inferred] So "(R4) restricted to large fields of p-degree ≤ 1" follows from L1. A rational regular point is smooth, which supplies the separability ADF need. |
| L3' | Same conclusion via LU of the rational place | **[Published]** Knaf–Kuhlmann arXiv 2606.01310 **Thm 5**: K arbitrary **large** field, F/K algebraic function field, place trivial on K with FP = K. Then F/K has such a place admitting LU ⇔ K ≼_∃ F. Also **Thm 2** (after a finite purely inseparable constant extension), **Cor 10** (K ≼_∃ F^{p^n}K). | [read] Not arithmetic: the place is trivial on K. Gives Pillar 2 only. |
| L4a | (R4)\|_{fields ≡ E} ⇒ campaign (R4)_D for all D | **[Published]** ADF **Cor. 4.6** + **Remark 4.18** ("suffices that (R4) holds restricted to elementary extensions of Kv"), applied with (K, v) = (K_2, w), C = K_1, Kv = E. Uses campaign **S2(1)** (E/K_1 separable) and **F4**. | [inferred application] E is large: it has a henselian nontrivial valuation with v(t) = 1, by F4 (Ershov). Cor. 4.6 then gives Th_∃(K_2, K_1) = Th_∃(E, K_1). That is stronger than BQ-w. Hypotheses of 4.6: equichar henselian, Kv large, v trivial on C, Kv/C separable. All are satisfied if (K_2, w) is henselian; a coarsening of a henselian valuation is henselian. |
| L4b | L1 over K_1 ⇒ BQ-w directly | **[Campaign, audit status not checked]** phase4_r4_cf_engine/THREE_TRANSFER_ROUTES.md **§3**, paragraph "If a smooth geometrically integral W admits a proper regular birational model V …". | [read; I find it correct] Steps: W(K_2) is Zariski-dense because K_2 is large, so V(K_2) has points in the birational open. Properness for w gives V(E). V_E is regular because E/K_1 is separable. A regular E-rational point is smooth. E is large, so you return to the open. The campaign says this covers D ≤ 3 unconditionally (Cossart–Piltant). With L1 it covers **all D**, conditional on Lean. |
| L5 | (R4) ⇒ Th_∃(F_p((t)), t) (parameters from F_p(t)) decidable, and axiomatized by henselian + uniformizer + residue ⊨ Th_∃(F_p) | **[Published]** ADF **Thm 1.5 / Thm 4.12 / Cor. 1.6** (ANT 17 (2023)). Rem. 4.17: (R4) is necessary for their axiomatization. Rem. 4.18: only (R4) restricted to extensions of C = F_p(t) is needed. | [read] Covers only the **existential/universal** fragment. [inferred] Extensions of F_p(t) that occur as residue fields of coarsenings of models have p-degree ≤ 1, so L1 suffices. **This is the one unconditional-modulo-Lean output of Route A.** |
| L6 | Absolute LU / resolution over F_p (or QE schemes) ⇒ Pillar 1 (H^{plain,cof}, or UKP_n) | **[Open]** — the link does **not** go through. | [inferred] See §4, gap G1. Absolute LU yields a model **regular over F_p** at the centre. Pillar 1 needs **smoothness relative to O_{K_1}**, or an Artin-approximation property, for a valuation **nontrivial on K_1**. The base is non-noetherian and of rank ≥ 2 for nonstandard K_1. The Lean QE results (res-quasi-excellent **Cor E**, LU) require noetherian quasi-excellent schemes, so O_{K_1} is excluded. |
| L7 | Relative statement ⇒ Pillar 1 | **[Open]** in general; **[Published]** partial results. | [inferred] Sufficient: O_{K_1} → O_{K_2} is a filtered colimit of smooth O_{K_1}-algebras. Then a solution in O_{K_2} gives an F_p-point of a smooth O_{K_1}-algebra (residue fields both F_p), which lifts by Hensel. Ind-smoothness can fail when the value group grows (Popescu 1910.09123: dim-1 trivial-residue criterion). So one needs a weaker Artin-approximation formulation, or the AKE split into immediate plus value-group steps. Known: char 0 immediate ⇒ ind-smooth (Popescu 1910.09123 Thm 2). Char p: immediate **purely transcendental** extensions are filtered unions of smooth subalgebras (Popescu 2206.00472, Manuscripta Math. 2025, Thm 4; henselian solvability, 2507.06743 Cor 15). General immediate char p: only complete-intersection results (Popescu 2305.00178), and smoothness fails in general per Popescu's cited examples. Base F_p(t)^h: covered by ADF Thm 4.12 with C = F_p(t)^h (O_u excellent DVR) [inferred application], or by Kuhlmann 2016 (survey Thm 10). |
| L8 | (R4)_D ⇒ (H^{guarded,gen} ⇔ H^{plain,cof}); guard elimination H^{guarded} ⇔ H^{plain} | **[Campaign]** SURFACE_TRANSFER_AND_A5_DIM2.md **Thm S2(2)**, **Thm S1** (labelled "[Proved here]", python verifier notes/verify_surface_transfer_a5_dim2.py). | [read statements] Independent audit status of S1 and S2 not established by me. [inferred] The plain version H^{plain,gen} ⇐ H^{plain,cof}(K_1, E) + BQ-w is immediate. It uses K_1 ⊆ E cofinal and E ⊨ (A1)–(A4) (F4). So Pillar 1 must be proved for upper fields satisfying only (A1)–(A4). |
| L9 | H_n^{plain,cof} + (R4)_n ⇒ all-degree guarded UKP_n | **[Campaign]** HALF_PREC_T1_AND_ALLN_BRIDGE.md **Thm HP-3(2)** ("[Proved here]"; verifier notes/verify_p1_half_prec_alln.py). | [read] Note: README paraphrases HP-3 as "H_D^cof ⇔ UKP_{D+1}". The theorem as written is a one-way implication with the same n. HP-3(1) gives interior Regime-4 examples with UKP true but the hypersurface empty, so the converse fails pointwise. |
| L10 | ∀D H_D^{plain,gen} ⇒ K_1 ≼_∃ K_2 for all models K_1 ⊆ K_2 of T_imp | **[inferred]** (the campaign uses the same argument in THREE_TRANSFER_ROUTES §3, first paragraph) | Take the locus W over K_1 of a witness. K_2/K_1 is separable (t is a p-basis of both). K_1 is relatively algebraically closed in K_2 (defectless, residue F_p, pure value group); this needs a check. So W is geometrically integral and the witness lies in W^{sm} ∩ {g ≠ 0}. **UKP_n and (A2) are not needed on this route.** |
| L11 | K_1 ≼_∃ K_2 for all models ⇒ T_imp model complete | **[Published]** Robinson's model-completeness test (standard textbook result, e.g. Marker, *Model Theory: An Introduction*, §3.4 area; exact number not checked). | Standard. |
| L12 | T r.e., T ⊆ Th(F_p((t)), t), T model complete, Th_∃(F_p((t)), t) decidable ⇒ Th(F_p((t)), t) decidable | **[inferred]** (standard argument) | Given φ, search T-proofs of φ ↔ ψ with ψ existential. Model completeness makes the search terminate. Then decide ψ with L5. Needs: the language with t only, not parameters from F_p(t) beyond those named; T ⊆ Th(F_p((t)), t); r.e.-ness of T. **No need for completeness of T_imp or for F_p(t)^h ⊨ T_imp.** |
| L13 | ∀n UKP_n + (A2) ⇒ T_imp model complete, complete, decidable | **[Campaign, pending audit]** ADDENDUM_L4_P17_P18.md **P18(4)** ("pending independent @auditor-w4 hostile audit"; locally verified only). | [read] Completeness uses F_p(t)^h ↪ every model and F_p(t)^h ⊨ T_imp. Together with model completeness that would answer Kuhlmann's **Open Problem 6** (F_p(t)^h ≼ F_p((t))) as a by-product. L12 bypasses this. |
| L14 | T_imp r.e. and T_imp ⊆ Th(F_p((t)), t) | **[Campaign]** CORE_SPINE_T1_TO_T16.md §0 (claims for (A1)–(A5)); T16 marked pending audit. | (A1) truth is classical. (A2): AKP, Proc. AMS 140 (2012), give corrected extremality for F_p((t)). The campaign's "fine-ball" variant needs checking against it. (A3)–(A5) truth is campaign-claimed; I did not verify it. |
| L15 | "resolution ⇒ decidability of Th(F_p((t)), t)" as a single published theorem | **[Open / not found]** | [read] Kuhlmann survey arXiv 2512.06386 lists decidability of F_p((t)) as **Open problem 8**. Published resolution-conditional results: Denef–Schoutens ((R0) ⇒ ∃-decidability), ADF ((R4) ⇒ ∃/∀ axiomatization and decidability). Kuhlmann's slides also attribute "resolution ⇒ universal theory decidable" to Macintyre–Schoutens (not checked at source). |

---

## 4. Open gaps, ranked by severity

**G1 (critical, mathematical).** Pillar 1: cofinal existential closedness K_1 ≼_∃ E for K_1 ⊨ T_imp, E ⊨ (A1)–(A4), Γ_1 cofinal in Γ_E. In campaign terms this is ∀D H_D^{plain,cof}, which by HP-3(2) gives all-degree UKP_n.
- *Why LU does not give it* [inferred]:
  (a) The valuation is nontrivial on the base. ADF (R4), Knaf–Kuhlmann and Fehm all need places trivial on the base field.
  (b) Absolute LU gives regularity over F_p. That says nothing about smoothness over, or approximation in, O_{K_1}.
  (c) O_{K_1} is non-noetherian, with value group a nonstandard Z-group (rank ≥ 2). The Lean QE results need noetherian quasi-excellent schemes.
  (d) The defect / immediate-extension phenomena Kuhlmann exhibits are invisible to geometry over F_p. Survey Thm 11 / Prop 12: a henselian defectless field of residue F_p and Z-group value group that is *not* ∃-closed in its maximal immediate extension. Kuhlmann's L has trdeg 1 over F_p((t)), so it presumably has p-degree p^2 and does not obviously model (A1). I therefore do **not** claim Pillar 1 fails for (A1)-models. But it signals that (A2)–(A5) must be used, and those are additive-polynomial axioms, not geometric ones.
- *What is needed*: a relative Néron/Popescu desingularization or Artin-approximation statement for O_{K_1} → O_{K_2} over non-noetherian henselian valuation rings of char p, with residue F_p, uniform enough for nonstandard models. Candidate sub-steps:
  - (i) value-group-only extensions;
  - (ii) immediate extensions under (A2)–(A4). This is Kuhlmann's Open problem 9 specialised.
- *Known*: excellent DVR base (F_p(t)^h ≼_∃ any henselian extension with uniformizer t and residue F_p: ADF Thm 4.12, Kuhlmann 2016); char-p immediate *purely transcendental* (Popescu).
- *Lean*: no target exists, since this is open.

**G2 (high, trust).** The Pillar 2 input L1 rests on the Lean release.
- The printed proofs are conditional on PF_F and SC_F.
- The overview claims the formal closure.
- Not yet done: independent build and axiom check (`#print axioms` on `logResolutionOfFiniteFrobenius` / `ResolutionOver` for F-finite fields); a statement-fidelity check that the Lean "regular" and "F-finite field" match ADF Def. 2.1; the port 4.33.1 → current toolchain.
- res-F-finite marks several "[1a]'s proof, formalization not read" (code N) items.
- Without Lean, Pillar 2 is known for D ≤ 3 (Cossart–Piltant) and over perfect or PAC bases. That is not enough: the campaign's bases have p-degree 1. Temkin's inseparable LU only gives (R2) up to a purely inseparable extension of F (ADF Rem. 2.4).

**G3 (medium, campaign).** S1, S2(2), HP-3(2), F4 and S2(1) are "[Proved here]" with verifier scripts. T16 and P18(4) are explicitly "pending independent audit". I did not find or check audit records for S1/S2/HP-3. P18(4)'s completeness step needs F_p(t)^h ⊨ T_imp, which is unverified and would settle Kuhlmann's Open Problem 6. Recommend replacing it with L12.

**G4 (medium, soundness).** T_imp ⊆ Th(F_p((t)), t) and T_imp r.e.: campaign-claimed. In particular, (A2) "fine-ball" must be matched to the AKP / Anscombe–Kuhlmann extremality theorem, and (A3)–(A5) checked.

**G5 (low, small lemma).** L10 needs "K_1 relatively algebraically closed in K_2" for all models K_1 ⊆ K_2. The campaign cites A1 for this. It should be written out. Defectless + residue F_p + pure value-group inclusion; is Γ_1 pure in Γ_2 automatically for Z-groups with v(t) = 1? Z-groups are pure in Z-group extensions sharing the minimal positive element: [inferred, check].

**G6 (low, formalization).** ADF Lemma 2.2 / Prop 2.3 and the BQ-w argument are not in Lean or Mathlib. They need Cohen structure theory and largeness.

---

## 5. Answers to the four key questions

1. **Does (R4) (Pillar 2) follow from F-finite resolution?** Yes, conditionally on L1, by two independent short routes: L2 → L3 → L4a, or L4b. All base fields involved have p-degree ≤ 1. Status: [Lean-claimed] input + [Published] reductions + my application (L4a/L4b), which should be checked.
2. **Does UKP_n (Pillar 1) follow from absolute LU over F_p?** No known reduction. The missing step is passing from data over a non-noetherian, nonstandard, rank ≥ 2 valuation ring O_{K_1}, with a valuation nontrivial on K_1, to finitely generated F_p-data in a way that preserves *relative* smoothness or approximation. Reducing to f.g. F_p-subalgebras is easy. The problem is that LU then yields regularity over F_p, not over the image of O_{K_1}, and the immediate (defect) part of K_2/K_1 is untouched. Partial known results: Popescu (char p, pure transcendental immediate) and the excellent DVR case.
3. **Is "resolution ⇒ decidability of Th(F_p((t)), t)" published?** Not that I found. Only ∃/∀ fragments are published. Full decidability is Kuhlmann's Open problem 8 (survey 2512.06386).
4. **Minimal Lean statement making the chain formally checkable (Pillar 2 part):**
   - (a) From the library: `∀ (k) [Field k] [CharP k p] (hF : FiniteDimensional (frobeniusImage k) k)`, every integral separated finite-type k-scheme X has a proper birational Y → X with Y regular (res-F-finite Thm 1.2 / overview Thm C, M), with `#print axioms` clean.
   - (b) New (Fehm Lemma 9 form): for F/k f.g. and v on F trivial on k with Fv = k centred at a regular point of a model, there is a k-embedding F ↪ k⸨t⸩.
   - (c) New, purely algebraic, no model theory needed: **BQ-w statement.** Let K_1 be a field of char p with [K_1:K_1^p] = p, (K_2, w) henselian valued, w trivial on K_1, residue E ⊇ K_1 separable over K_1, E and K_2 large (algebraic definition). Then every smooth geometrically integral K_1-variety W with W(K_2) ≠ ∅ has W(E) ≠ ∅.
   - Pillar 1, L10–L12 and decidability have no Lean target until G1 is solved. Formalizing L12 would also need computability and first-order syntax in Mathlib's `ModelTheory`.

---

## 6. Questions for Sylvy

1. Is the application of ADF **Cor. 4.6 + Rem. 4.18** with C = K_1 a *nonstandard* model, (K, v) = (K_2, w), Kv = E correct as stated (L4a)? In particular: is henselianity of w automatic, and is Rem. 4.18 enough for elementary extensions of E?
2. Do you know any formulation of **relative uniformization / Artin approximation for henselian valuation rings with nontrivial valuation on the base** that is (i) known in char p beyond Popescu's pure-transcendental immediate case, or (ii) expected to follow from LU of *arithmetic* schemes (Lean res-quasi-excellent Cor E) by a limit argument? Our obstacle is non-noetherianity plus defect.
3. Does Kuhlmann's 2001 incompleteness example have p-degree p^2? Is there a known p-degree-1 variant? A p-degree-1 variant would tell us whether Pillar 1 can hold for (A1)-models alone, or whether (A2)–(A4) are essential.
4. Is the Macintyre–Schoutens result (resolution ⇒ universal theory decidable) published, and where?
5. Is there a reason to prefer P18(4) (completeness of T_imp) over L12 (model completeness + ADF ∃-decidability)? L12 avoids Open Problem 6.
6. Would you accept "Lean-claimed resolution over F-finite fields" as the hypothesis for a paper stating "(R4)|_{p-degree ≤ 1}, hence Th_∃(F_p((t)), t) decidable", pending community verification?

---

## 7. References

- [ADF] S. Anscombe, P. Dittmann, A. Fehm, *Axiomatizing the existential theory of F_q((t))*, Algebra & Number Theory 17 (2023), arXiv:2205.05438v4. Def. 2.1, Lemma 2.2, Prop. 2.3, Rem. 2.4, Thm 1.5, Cor. 1.6, Cor. 4.6, Thm 4.12, Rem. 4.17, 4.18. [read]
- [KK26] H. Knaf, F.-V. Kuhlmann, arXiv:2606.01310 (May 2026). Thms 2, 5, Cor. 10, Lemma 3. [read]
- [Feh11] A. Fehm, *Subfields of ample fields. Rational maps and definability*, manuscripta math. 134 (2011). Lemma 9, Cor. 10. [cited via ADF / KK]
- [Kuh04] F.-V. Kuhlmann, *On places of algebraic function fields in arbitrary characteristic*, Adv. Math. 188 (2004). Thms 13, 17. [cited via ADF / KK]
- [Kuh01] F.-V. Kuhlmann, *Elementary properties of power series fields over finite fields*, J. Symbolic Logic 66 (2001). Thm 1.3. [cited via survey]
- [KuhS] F.-V. Kuhlmann, *Model theory of tame valued fields and beyond*, arXiv:2512.06386. Thm 10, Thms 11, 13, Prop. 12, Open problems 6, 8, 9. [read]
- [Kuh-LU] F.-V. Kuhlmann, *Valuation theoretic and model theoretic aspects of local uniformization*, arXiv:1003.5689. [not re-read]
- [AKP] S. Azgin, F.-V. Kuhlmann, F. Pop, *Characterization of extremal valued fields*, Proc. AMS 140 (2012). [cited via survey]
- [AK16] S. Anscombe, F.-V. Kuhlmann, *Notes on extremal and tame valued fields*, JSL 81 (2016), arXiv:1407.3759. [not re-read]
- [Tem13] M. Temkin, *Inseparable local uniformization*, J. Algebra 373 (2013). [cited via ADF]
- [CP] V. Cossart, O. Piltant, threefolds (J. Algebra 2008/2009; arithmetic J. Algebra 529 (2019)). [cited]
- [Pop] D. Popescu, arXiv:1910.09123 (Thm 2); arXiv:2206.00472 (Manuscripta Math. 2025, Thms 4, 6); arXiv:2305.00178 (Rev. Mat. Complut. 2024); arXiv:2507.06743 (Cor. 15). [read in part]
- [DS03] J. Denef, H. Schoutens, *On the decidability of the existential theory of F_p[[t]]*, Fields Inst. Commun. 33 (2003). [cited via ADF]
- [BK-Lean] Resolution of singularities release hosted at https://www.math.ias.edu/~bhatt/resolutions/: overview.pdf (Thms A, B(iv), C, L, M), res-local-uniformization.pdf (Part 1b: Thm A, Cor B, assuming PF), res-varieties.pdf (Part 1a: assuming LU and SC), res-F-finite.pdf (Part 2b: Thms 1.1, 1.2 assuming PF_F, SC_F; status §1.3), res-quasi-excellent.pdf (Thm A, Cor E assuming L_F, Lred_F, CLRmix and Temkin-derived I0 "match … remains to be confirmed"). Lean 4.33.1. [PDFs read in part; index page behind a bot check and not accessed]
- Campaign files: README.md; core_spine/CORE_SPINE_T1_TO_T16.md; core_spine/ADDENDUM_L4_P17_P18.md (P18(4)); phase2_ukp3/HALF_PREC_T1_AND_ALLN_BRIDGE.md (HP-3); phase2_ukp3/SURFACE_TRANSFER_AND_A5_DIM2.md (S1, S2, F4); phase4_r4_cf_engine/THREE_TRANSFER_ROUTES.md (§3). [read]
