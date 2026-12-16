import CFC.Deps

/-!
# Background-field model: formal core (E20 line, tasks F1, F3, N1)

Finite, elementary formalisation. Probability laws are weight functions on finite
types; nothing here uses measure theory. Every theorem is checked by Lean.
-/

open Finset BigOperators

namespace CFC

/-! ## 0. Finite laws -/

/-- Expectation of `f` under weights `w`. -/
def E {α : Type*} [Fintype α] (w : α → ℝ) (f : α → ℝ) : ℝ := ∑ a, w a * f a

/-- Covariance under weights `w` (assumed to sum to one). -/
def Cov {α : Type*} [Fintype α] (w : α → ℝ) (f g : α → ℝ) : ℝ :=
  E w (fun a => f a * g a) - E w f * E w g

/-! ## 1. F1: closure makes the field invisible

Receivers see `o = f x ω` (physical state `x`, field value `ω`). Under closure plus a
filter that depends only on the physical state (A1+A2), the law of the outputs does
not depend on the law of the field at all. -/

/-- Law of the output when physics `px` and field `pω` are independent. -/
def lawO {X Ω O : Type*} [Fintype X] [Fintype Ω] [DecidableEq O]
    (px : X → ℝ) (pω : Ω → ℝ) (f : X → Ω → O) (o : O) : ℝ :=
  ∑ x, ∑ ω, px x * pω ω * (if f x ω = o then 1 else 0)

theorem F1_closure_invisible {X Ω O : Type*} [Fintype X] [Fintype Ω] [DecidableEq O]
    (px : X → ℝ) (pω pω' : Ω → ℝ) (h1 : ∑ ω, pω ω = 1) (h1' : ∑ ω, pω' ω = 1)
    (f : X → Ω → O) (hA2 : ∀ x ω ω', f x ω = f x ω') (o : O) :
    lawO px pω f o = lawO px pω' f o := by
  classical
  obtain ⟨ω0⟩ : Nonempty Ω := by
    by_contra h
    rw [not_nonempty_iff] at h
    simp at h1
  have key : ∀ (q : Ω → ℝ), ∑ ω, q ω = 1 →
      lawO px q f o = ∑ x, px x * (if f x ω0 = o then 1 else 0) := by
    intro q hq
    unfold lawO
    refine Finset.sum_congr rfl (fun x _ => ?_)
    have : ∀ ω, px x * q ω * (if f x ω = o then (1:ℝ) else 0)
        = q ω * (px x * (if f x ω0 = o then 1 else 0)) := by
      intro ω; rw [hA2 x ω ω0]; ring
    simp_rw [this, ← Finset.sum_mul, hq, one_mul]
  rw [key pω h1, key pω' h1']

/-- A constant field (A3+A4: a Dirac law at `ω0`) is observationally a field-free model
whose physics is `x ↦ f x ω0`. -/
theorem F1_constant_field_is_physics {X Ω O : Type*} [Fintype X] [Fintype Ω]
    [DecidableEq Ω] [DecidableEq O] (px : X → ℝ) (f : X → Ω → O) (ω0 : Ω) (o : O) :
    lawO px (fun ω => if ω = ω0 then 1 else 0) f o
      = ∑ x, px x * (if f x ω0 = o then 1 else 0) := by
  unfold lawO
  refine Finset.sum_congr rfl (fun x _ => ?_)
  rw [Finset.sum_eq_single ω0]
  · simp
  · intro b _ hb; simp [hb]
  · intro h; exact absurd (Finset.mem_univ ω0) h

/-! ## 2. Masking: a field acting on uniform noise is invisible in the outputs

`o = x + φ ω` in `ZMod n` with `x` uniform. The output is uniform whatever the field
does; with two receivers sharing the field, the joint output law is uniform on pairs.
This is why output-only RNG tests can be blind by construction. -/

theorem mask_count {n : ℕ} [NeZero n] (c o : ZMod n) :
    ∑ x : ZMod n, (if x + c = o then (1:ℝ) else 0) = 1 := by
  have h : ∀ x : ZMod n, (x + c = o) ↔ (x = o - c) := fun x => eq_sub_iff_add_eq.symm
  simp_rw [h]
  simp

/-- Two receivers, independent uniform noise, one shared field of any law and any
coupling maps `φ₁ φ₂`: the joint output law is exactly uniform on pairs. -/
theorem mask_two_receivers {n : ℕ} [NeZero n] {Ω : Type*} [Fintype Ω]
    (pω : Ω → ℝ) (h1 : ∑ ω, pω ω = 1) (φ₁ φ₂ : Ω → ZMod n) (o₁ o₂ : ZMod n) :
    ∑ ω, ∑ x₁ : ZMod n, ∑ x₂ : ZMod n,
        pω ω * (1 / (n:ℝ)) * (1 / (n:ℝ)) *
        ((if x₁ + φ₁ ω = o₁ then 1 else 0) * (if x₂ + φ₂ ω = o₂ then 1 else 0))
      = (1 / (n:ℝ)) * (1 / (n:ℝ)) := by
  have inner : ∀ ω, ∑ x₁ : ZMod n, ∑ x₂ : ZMod n,
        pω ω * (1 / (n:ℝ)) * (1 / (n:ℝ)) *
        ((if x₁ + φ₁ ω = o₁ then 1 else 0) * (if x₂ + φ₂ ω = o₂ then 1 else 0))
      = pω ω * ((1 / (n:ℝ)) * (1 / (n:ℝ))) := by
    intro ω
    simp only [← Finset.mul_sum, mask_count, mul_one]
    ring
  simp_rw [inner, ← Finset.sum_mul, h1, one_mul]

/-! ## 3. XOR masking of a biased bit source (GCP-type REG)

A bit with `P(1) = 1/2 + e`; the alternating mask inverts every other bit. Per pair of
bits the mean is exactly 1 whatever `e` is; the variance of every bit is `1/4 - e²`.
So a field acting as a bias disappears from the mean and survives only, at second
order, in the variance. -/

theorem bit_mean_pair (e : ℝ) : (1/2 + e) + (1 - (1/2 + e)) = 1 := by ring

theorem bit_var (e : ℝ) : (1/2 + e) * (1 - (1/2 + e)) = 1/4 - e^2 := by ring

theorem bit_var_masked (e : ℝ) :
    (1 - (1/2 + e)) * (1 - (1 - (1/2 + e))) = 1/4 - e^2 := by ring

/-- Trial of `m` masked pairs (`2m` bits): mean `m` independently of the bias. -/
theorem trial_mean (m : ℕ) (e : Fin m → ℝ) :
    ∑ k, ((1/2 + e k) + (1 - (1/2 + e k))) = m := by
  have h : ∀ k, (1/2 + e k) + (1 - (1/2 + e k)) = 1 := fun k => by ring
  simp_rw [h]
  simp

/-- Under independence the trial variance is the sum of bit variances:
`2m (1/4 - e²)` for a constant bias `e`. -/
theorem trial_var (m : ℕ) (e : ℝ) :
    ∑ _k : Fin m, ((1/2 + e) * (1 - (1/2 + e)) + (1 - (1/2 + e)) * (1 - (1 - (1/2 + e))))
      = 2 * m * (1/4 - e^2) := by
  simp only [bit_var, bit_var_masked, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul]
  ring

/-! ## 4. Shared field across two eggs: blind in the mean, visible in the variance

The field state `a : α` has law `w`. Given `a`, the two eggs are independent; their
conditional means are `μ₁ a`, `μ₂ a`. Then the covariance of the egg sums equals the
covariance of the conditional means (law of total covariance for conditionally
independent receivers, here taken as the model's definition of the joint moment). -/

theorem var_nonneg {α : Type*} [Fintype α] (w : α → ℝ) (hw : ∀ a, 0 ≤ w a)
    (h1 : ∑ a, w a = 1) (g : α → ℝ) : 0 ≤ Cov w g g := by
  have : Cov w g g = ∑ a, w a * (g a - E w g)^2 := by
    unfold Cov E
    have expand : ∀ a, w a * (g a - ∑ b, w b * g b)^2
        = w a * (g a * g a) - 2 * (∑ b, w b * g b) * (w a * g a)
          + (∑ b, w b * g b)^2 * w a := by intro a; ring
    simp_rw [expand, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, h1]
    ring
  rw [this]
  exact Finset.sum_nonneg (fun a _ => mul_nonneg (hw a) (sq_nonneg _))

/-- BG1 blindness: if one egg's conditional mean does not depend on the field state,
the cross-egg covariance (the BG1 statistic of E18) is exactly zero. -/
theorem bg1_blind {α : Type*} [Fintype α] (w : α → ℝ) (h1 : ∑ a, w a = 1)
    (μ₁ μ₂ : α → ℝ) (c : ℝ) (hc : ∀ a, μ₁ a = c) : Cov w μ₁ μ₂ = 0 := by
  unfold Cov E
  simp_rw [hc]
  have A : ∑ a, w a * (c * μ₂ a) = c * ∑ a, w a * μ₂ a := by
    rw [Finset.mul_sum]; exact Finset.sum_congr rfl (fun a _ => by ring)
  have B : ∑ a, w a * c = c := by rw [← Finset.sum_mul, h1, one_mul]
  rw [A, B]; ring

/-- Variance channel: the conditional variance of each egg is `2m (1/4 - e(a)²)`; the
cross-egg covariance of squared deviations is `(2m)²` times the variance of `e²`,
which is strictly positive as soon as `e²` takes two values with positive weight. -/
theorem variance_channel {α : Type*} [Fintype α] (w : α → ℝ) (h1 : ∑ a, w a = 1)
    (m : ℝ) (e : α → ℝ) :
    Cov w (fun a => 2 * m * (1/4 - e a ^ 2)) (fun a => 2 * m * (1/4 - e a ^ 2))
      = (2 * m)^2 * Cov w (fun a => e a ^ 2) (fun a => e a ^ 2) := by
  unfold Cov E
  have h3 : ∀ a, w a * (2 * m * (1/4 - e a ^ 2) * (2 * m * (1/4 - e a ^ 2)))
      = (2*m)^2 * (w a * (e a ^ 2 * e a ^ 2)) - (2*m)^2 * (1/2) * (w a * e a ^ 2)
        + (2*m)^2 * (1/16) * w a := by intro a; ring
  have h2 : ∀ a, w a * (2 * m * (1/4 - e a ^ 2))
      = (2*m) * (1/4) * w a - (2*m) * (w a * e a ^ 2) := by intro a; ring
  simp_rw [h3, h2, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, h1]
  ring

theorem var_pos_of_two_values {α : Type*} [Fintype α] (w : α → ℝ) (hw : ∀ a, 0 ≤ w a)
    (h1 : ∑ a, w a = 1) (g : α → ℝ) (a b : α) (ha : 0 < w a) (hb : 0 < w b)
    (hab : g a ≠ g b) : 0 < Cov w g g := by
  have rep : Cov w g g = ∑ x, w x * (g x - E w g)^2 := by
    unfold Cov E
    have expand : ∀ x, w x * (g x - ∑ y, w y * g y)^2
        = w x * (g x * g x) - 2 * (∑ y, w y * g y) * (w x * g x)
          + (∑ y, w y * g y)^2 * w x := by intro x; ring
    simp_rw [expand, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, h1]
    ring
  rw [rep]
  have hne : g a - E w g ≠ 0 ∨ g b - E w g ≠ 0 := by
    by_contra h
    push Not at h
    exact hab (by linarith [h.1, h.2])
  rcases hne with h | h
  · exact Finset.sum_pos' (fun x _ => mul_nonneg (hw x) (sq_nonneg _))
      ⟨a, Finset.mem_univ _, mul_pos ha (by positivity)⟩
  · exact Finset.sum_pos' (fun x _ => mul_nonneg (hw x) (sq_nonneg _))
      ⟨b, Finset.mem_univ _, mul_pos hb (by positivity)⟩

/-! ## 5. F3: background (N-invariant) versus local additive models (1 = 10)

`s N i` is the signal at receiver `i` when the set of receivers is `N`. -/

/-- Background axiom Ax2: the signal at a receiver does not depend on who else is there. -/
def NInvariant {ι : Type*} (s : Finset ι → ι → ℝ) : Prop :=
  ∀ N N' : Finset ι, ∀ i, i ∈ N → i ∈ N' → s N i = s N' i

/-- Local additive model: self term plus pairwise couplings summed over the others. -/
def Additive {ι : Type*} [DecidableEq ι] (s : Finset ι → ι → ℝ) (c : ι → ℝ)
    (k : ι → ι → ℝ) : Prop :=
  ∀ N i, i ∈ N → s N i = c i + ∑ j ∈ N.erase i, k j i

/-- No-go: a model that is both background (N-invariant) and additive has every
cross-coupling equal to zero. The two models share only the trivial case. -/
theorem F3_nogo {ι : Type*} [DecidableEq ι] (s : Finset ι → ι → ℝ) (c : ι → ℝ)
    (k : ι → ι → ℝ) (hN : NInvariant s) (hA : Additive s c k) (i j : ι) (hij : i ≠ j) :
    k j i = 0 := by
  have h1 := hA {i} i (by simp)
  have h2 := hA {i, j} i (by simp)
  have hinv := hN {i} {i, j} i (by simp) (by simp)
  have e1 : ({i} : Finset ι).erase i = ∅ := by simp
  have e2 : ({i, j} : Finset ι).erase i = {j} := by
    ext x; simp only [Finset.mem_erase, Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨hx, rfl | rfl⟩
      · exact absurd rfl hx
      · rfl
    · rintro rfl; exact ⟨fun h => hij h.symm, Or.inr rfl⟩
  rw [e1, Finset.sum_empty] at h1
  rw [e2, Finset.sum_singleton] at h2
  linarith

/-- In the additive model with positive coupling, adding a receiver strictly raises the
signal: the local model predicts "more minds, more effect". -/
theorem F3_additive_grows {ι : Type*} [DecidableEq ι] (s : Finset ι → ι → ℝ) (c : ι → ℝ)
    (k : ι → ι → ℝ) (hA : Additive s c k) (N : Finset ι) (i j : ι) (hi : i ∈ N)
    (hj : j ∉ N) (hpos : 0 < k j i) : s N i < s (insert j N) i := by
  have hij : j ≠ i := fun h => hj (h ▸ hi)
  rw [hA N i hi, hA (insert j N) i (Finset.mem_insert_of_mem hi),
    Finset.erase_insert_of_ne hij, Finset.sum_insert (fun h => hj (Finset.mem_of_mem_erase h))]
  linarith

/-! ## 6. N1: the axiom set is consistent and yields a new prediction

Concrete model: field state `a ∈ Bool`, equal weights; bias `e false = 0`, `e true = ε`.
Each egg's conditional mean is constant (`m`), so the BG1 statistic is zero (compatible
with the E18 null, Ax6), while the variance channel is strictly positive whenever
`ε ≠ 0` (non-triviality, Ax5). The signal at each egg depends only on the field state,
not on the other eggs (Ax2). -/

theorem N1_consistent_model (m ε : ℝ) (hm : m ≠ 0) (hε : ε ≠ 0) :
    let w : Bool → ℝ := fun _ => 1/2
    let e : Bool → ℝ := fun a => if a then ε else 0
    Cov w (fun _ => m) (fun _ => m) = 0 ∧
    0 < Cov w (fun a => 2 * m * (1/4 - e a ^ 2)) (fun a => 2 * m * (1/4 - e a ^ 2)) := by
  intro w e
  have hw : ∀ a, 0 ≤ w a := fun _ => by norm_num [w]
  have h1 : ∑ a, w a = 1 := by simp [w]
  refine ⟨bg1_blind w h1 _ _ m (fun _ => rfl), ?_⟩
  rw [variance_channel w h1]
  have hv : 0 < Cov w (fun a => e a ^ 2) (fun a => e a ^ 2) :=
    var_pos_of_two_values w hw h1 _ true false (by norm_num [w]) (by norm_num [w])
      (by simp [e]; exact hε)
  have : 0 < (2 * m)^2 := by positivity
  exact mul_pos this hv

end CFC

namespace CFC

/-! ## 7. Identifiability of E21 (rule 9: constructive identifiability)

Second-moment observables of a network: the cross-egg covariance of squared deviations
for every pair. Model F (background field, Ax1: no spatial index) gives the same value
`κ` for every pair. Model P (a shared *physical* modulation of the noise, e.g. a
technical common cause) can give exactly the same numbers: the detection statistic alone
does not identify a field. The degeneracy is broken only by the pair profile: a physical
cause indexed by distance (or device) with a non-constant profile differs from F on some
pair, while F is flat by construction. -/

/-- Pairwise second-moment profile of a model on pairs of eggs. -/
abbrev Profile (ι : Type*) := ι → ι → ℝ

/-- Model F: flat profile (globality). -/
def fieldProfile {ι : Type*} (κ : ℝ) : Profile ι := fun _ _ => κ

/-- Model P: profile through a pair feature (distance class, device-type match). -/
def physProfile {ι D : Type*} (κ : ℝ) (g : D → ℝ) (dist : ι → ι → D) : Profile ι :=
  fun i j => κ * g (dist i j)

/-- Degeneracy: if the physical profile is constant (g ≡ 1 on the features that occur),
the two models are observationally identical on every pair. -/
theorem e21_degenerate {ι D : Type*} (κ : ℝ) (g : D → ℝ) (dist : ι → ι → D)
    (hg : ∀ i j, g (dist i j) = 1) : physProfile κ g dist = fieldProfile κ := by
  funext i j; simp [physProfile, fieldProfile, hg]

/-- Breaking the degeneracy: if two pairs have features with different `g`, no flat
(field) profile equals the physical one, whatever `κ'` the field model uses. -/
theorem e21_identified {ι D : Type*} (κ κ' : ℝ) (hκ : κ ≠ 0) (g : D → ℝ)
    (dist : ι → ι → D) (i j k l : ι) (hne : g (dist i j) ≠ g (dist k l)) :
    physProfile κ g dist ≠ fieldProfile κ' := by
  intro h
  have h1 := congrFun (congrFun h i) j
  have h2 := congrFun (congrFun h k) l
  simp only [physProfile, fieldProfile] at h1 h2
  exact hne (mul_left_cancel₀ hκ (h1.trans h2.symm))

/-- The detection statistic of E21 is the pair average; it cannot separate F from a flat
physical profile with the same mean. -/
theorem e21_mean_only {ι : Type*} [Fintype ι] (κ : ℝ) (p : Profile ι)
    (hp : ∀ i j, p i j = κ) :
    (∑ i, ∑ j, p i j) = ∑ i, ∑ j, fieldProfile (ι := ι) κ i j := by
  simp [hp, fieldProfile]

end CFC

namespace CFC

/-! ## 8. F4: Φ-indexed collapse (dynamical relevance) — consistency region

Model (Chalmers-McQueen type, linear in an integration measure): a superposition of
states of a system with integration `Φ` collapses at rate `λ Φ`. Dynamical relevance for
a brain needs `λ Φb ≥ Γ` (Γ ≈ 1/(100 ms) = 10 s⁻¹). A tested system `s` that kept a
superposition with measured collapse-rate bound `B` needs `λ Φs ≤ B`. -/

/-- Exact consistency criterion (no rounding): an admissible coupling exists iff
`Γ Φs ≤ B Φb`. -/
theorem F4_consistent_iff (Γ B Φb Φs : ℝ) (hΦb : 0 < Φb) (hΦs : 0 < Φs) :
    (∃ k : ℝ, Γ ≤ k * Φb ∧ k * Φs ≤ B) ↔ Γ * Φs ≤ B * Φb := by
  constructor
  · rintro ⟨k, h1, h2⟩
    have := mul_le_mul_of_nonneg_right h1 hΦs.le
    have h3 := mul_le_mul_of_nonneg_right h2 hΦb.le
    nlinarith
  · intro h
    refine ⟨Γ / Φb, by rw [div_mul_cancel₀ _ hΦb.ne'], ?_⟩
    rw [div_mul_eq_mul_div, div_le_iff₀ hΦb]
    exact h

/-- Monotone no-go: if the rate is any monotone function of `Φ` and a tested system has
`Φs ≥ Φb`, the brain cannot be dynamically relevant unless the bound `B` already allows
rate `Γ` in that system. -/
theorem F4_monotone_nogo (r : ℝ → ℝ) (hr : Monotone r) (Γ B Φb Φs : ℝ)
    (hb : Γ ≤ r Φb) (hs : r Φs ≤ B) (hΦ : Φb ≤ Φs) : Γ ≤ B :=
  le_trans hb (le_trans (hr hΦ) hs)

end CFC

namespace CFC

/-! ## 9. F6: audit of the Markov-chain → decorated-permutation map
(Hoffman, Prakash & Prentner 2023, *Entropy* 25:129, Definitions 2-3)

The map uses only *which* transitions have positive probability (communicating classes,
recurrence), never the probabilities. We define it on the support relation, as in the
paper's Definition 3 for arbitrary graphs, and prove that kernels with the same support
get the same decorated permutation, while their stationary laws can differ. The map
therefore discards all quantitative dynamics; masses, rates or amplitudes cannot come
from it. -/

section Hoffman
variable {n : ℕ}

/-- Reachability in the support graph. -/
def reach (R : Fin n → Fin n → Prop) (a b : Fin n) : Prop := Relation.ReflTransGen R a b

/-- Mutual communication. -/
def comm (R : Fin n → Fin n → Prop) (a b : Fin n) : Prop := reach R a b ∧ reach R b a

/-- `c` lies in the cyclic window `a, a+1, …, a+k` (mod n). -/
def inWindow (a c : Fin n) (k : ℕ) : Prop := ∃ j ≤ k, (a.val + j) % n = c.val

open Classical in
/-- Decorated permutation (as a value in `ℕ`, `a ≤ σ a ≤ a + n`), defined from the support
relation only: transient states are fixed; for a recurrent state, the first offset whose
window contains its communicating class (offset `n` if none smaller works). -/
noncomputable def dpOfRel (R : Fin n → Fin n → Prop) (a : Fin n) : ℕ :=
  if (∀ b, reach R a b → reach R b a) then
    (if h : ∃ k, k < n ∧ ∀ c, comm R a c → inWindow a c k then a.val + Nat.find h
      else a.val + n)
  else a.val

/-- The map applied to a Markov kernel: through its support. -/
noncomputable def dpOfKernel (Q : Fin n → Fin n → ℝ) : Fin n → ℕ :=
  dpOfRel (fun a b => 0 < Q a b)

/-- Support invariance: same positive pattern ⇒ same decorated permutation. -/
theorem F6_support_invariance (Q Q' : Fin n → Fin n → ℝ)
    (h : ∀ a b, 0 < Q a b ↔ 0 < Q' a b) : dpOfKernel Q = dpOfKernel Q' := by
  have : (fun a b => 0 < Q a b) = (fun a b => 0 < Q' a b) := by
    funext a b; exact propext (h a b)
  unfold dpOfKernel; rw [this]

end Hoffman

/-- Two 2-state kernels with the same support (all entries positive) and different
stationary laws: uniform for `Q`, `(5/6, 1/6)` for `Q'`. The decorated permutation is
identical; the dynamics are not. -/
theorem F6_example :
    let Q : Fin 2 → Fin 2 → ℝ := fun _ _ => 1/2
    let Q' : Fin 2 → Fin 2 → ℝ := fun a b =>
      if a = 0 then (if b = 0 then 9/10 else 1/10) else (if b = 0 then 1/2 else 1/2)
    dpOfKernel Q = dpOfKernel Q' ∧
    -- π = (1/2, 1/2) is stationary for Q but not for Q'; (5/6, 1/6) is stationary for Q'
    ((1/2 : ℝ) * Q 0 0 + 1/2 * Q 1 0 = 1/2) ∧
    ((1/2 : ℝ) * Q' 0 0 + 1/2 * Q' 1 0 ≠ 1/2) ∧
    ((5/6 : ℝ) * Q' 0 0 + 1/6 * Q' 1 0 = 5/6) := by
  intro Q Q'
  refine ⟨F6_support_invariance Q Q' ?_, ?_, ?_, ?_⟩
  · intro a b; fin_cases a <;> fin_cases b <;> simp [Q, Q'] <;> norm_num
  · simp [Q]; norm_num
  · simp [Q']; norm_num
  · simp [Q']; norm_num

end CFC

namespace CFC

/-! ## 10. F8: correlator and CHSH bounds of a classical common-cause model with fixed marginals

Local model: hidden state `l : Λ` with weights `w`; outcomes `A₀ A₁ B₀ B₁ : Λ → ℝ` in `{-1, 1}`.
Marginals `α i = E A_i`, `β j = E B_j`; correlators `E A_i B_j`. For `±1` values,
`1 - AB = |A - B|` and `1 + AB = |A + B|` pointwise, which gives the Fréchet-Hoeffding
bounds `-1 + |α + β| ≤ E[AB] ≤ 1 - |α - β|`. CHSH (`S = E₀₀ - E₀₁ + E₁₀ + E₁₁`, the
convention of code/E8/chsh.py) stays in `[-2, 2]`. -/

/-- A value in `{-1, 1}`. -/
def Pm1 (x : ℝ) : Prop := x = 1 ∨ x = -1

theorem pm1_one_sub_mul {x y : ℝ} (hx : Pm1 x) (hy : Pm1 y) : 1 - x * y = |x - y| := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;> norm_num

theorem pm1_one_add_mul {x y : ℝ} (hx : Pm1 x) (hy : Pm1 y) : 1 + x * y = |x + y| := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;> norm_num

/-- Fréchet-Hoeffding upper bound for any common-cause model. -/
theorem F8_fh_upper {Λ : Type*} [Fintype Λ] (w : Λ → ℝ) (hw : ∀ l, 0 ≤ w l)
    (h1 : ∑ l, w l = 1) (A B : Λ → ℝ) (hA : ∀ l, Pm1 (A l)) (hB : ∀ l, Pm1 (B l)) :
    E w (fun l => A l * B l) ≤ 1 - |E w A - E w B| := by
  have key : 1 - E w (fun l => A l * B l) = ∑ l, w l * |A l - B l| := by
    unfold E
    have : ∀ l, w l * |A l - B l| = w l - w l * (A l * B l) := by
      intro l; rw [← pm1_one_sub_mul (hA l) (hB l)]; ring
    simp_rw [this, Finset.sum_sub_distrib, h1]
  have hab : E w A - E w B = ∑ l, w l * (A l - B l) := by
    unfold E; rw [← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl (fun l _ => by ring)
  have : |E w A - E w B| ≤ ∑ l, w l * |A l - B l| := by
    rw [hab]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
    exact Finset.sum_congr rfl (fun l _ => by rw [abs_mul, abs_of_nonneg (hw l)])
  linarith

/-- Fréchet-Hoeffding lower bound for any common-cause model. -/
theorem F8_fh_lower {Λ : Type*} [Fintype Λ] (w : Λ → ℝ) (hw : ∀ l, 0 ≤ w l)
    (h1 : ∑ l, w l = 1) (A B : Λ → ℝ) (hA : ∀ l, Pm1 (A l)) (hB : ∀ l, Pm1 (B l)) :
    -1 + |E w A + E w B| ≤ E w (fun l => A l * B l) := by
  have key : 1 + E w (fun l => A l * B l) = ∑ l, w l * |A l + B l| := by
    unfold E
    have : ∀ l, w l * |A l + B l| = w l + w l * (A l * B l) := by
      intro l; rw [← pm1_one_add_mul (hA l) (hB l)]; ring
    simp_rw [this, Finset.sum_add_distrib, h1]
  have hab : E w A + E w B = ∑ l, w l * (A l + B l) := by
    unfold E; rw [← Finset.sum_add_distrib]; exact Finset.sum_congr rfl (fun l _ => by ring)
  have : |E w A + E w B| ≤ ∑ l, w l * |A l + B l| := by
    rw [hab]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
    exact Finset.sum_congr rfl (fun l _ => by rw [abs_mul, abs_of_nonneg (hw l)])
  linarith

/-- The upper bound is attained: for any marginals in `[-1, 1]` there is a two-variable law
(four weights on `{±1}²`) with those marginals and correlator `1 - |α - β|`. -/
theorem F8_fh_upper_attained (α β : ℝ) (ha : |α| ≤ 1) (hb : |β| ≤ 1) :
    ∃ p₁₁ p₁₀ p₀₁ p₀₀ : ℝ, 0 ≤ p₁₁ ∧ 0 ≤ p₁₀ ∧ 0 ≤ p₀₁ ∧ 0 ≤ p₀₀ ∧
      p₁₁ + p₁₀ + p₀₁ + p₀₀ = 1 ∧ p₁₁ + p₁₀ - p₀₁ - p₀₀ = α ∧ p₁₁ + p₀₁ - p₁₀ - p₀₀ = β ∧
      p₁₁ + p₀₀ - p₁₀ - p₀₁ = 1 - |α - β| := by
  rw [abs_le] at ha hb
  rcases le_total β α with h | h
  · refine ⟨(1 + β)/2, (α - β)/2, 0, (1 - α)/2, by linarith, by linarith, le_refl _, by linarith,
      by ring, by ring, by ring, ?_⟩
    rw [abs_of_nonneg (by linarith)]; ring
  · refine ⟨(1 + α)/2, 0, (β - α)/2, (1 - β)/2, by linarith, le_refl _, by linarith, by linarith,
      by ring, by ring, by ring, ?_⟩
    rw [abs_of_nonpos (by linarith)]; ring

/-- CHSH for one deterministic strategy. -/
theorem chsh_det {a₀ a₁ b₀ b₁ : ℝ} (h0 : Pm1 a₀) (h1 : Pm1 a₁) (h2 : Pm1 b₀) (h3 : Pm1 b₁) :
    |a₀ * b₀ - a₀ * b₁ + a₁ * b₀ + a₁ * b₁| ≤ 2 := by
  rcases h0 with rfl | rfl <;> rcases h1 with rfl | rfl <;> rcases h2 with rfl | rfl <;>
    rcases h3 with rfl | rfl <;> norm_num

/-- CHSH for any common-cause model, combined with the fixed-marginal bound:
`S ≤ min(2, U₀₀ - L₀₁ + U₁₀ + U₁₁)` with `U = 1 - |α - β|`, `L = -1 + |α + β|`
(and symmetrically for the lower side). -/
theorem F8_chsh_fixed_marginals {Λ : Type*} [Fintype Λ] (w : Λ → ℝ) (hw : ∀ l, 0 ≤ w l)
    (h1 : ∑ l, w l = 1) (A₀ A₁ B₀ B₁ : Λ → ℝ) (hA₀ : ∀ l, Pm1 (A₀ l)) (hA₁ : ∀ l, Pm1 (A₁ l))
    (hB₀ : ∀ l, Pm1 (B₀ l)) (hB₁ : ∀ l, Pm1 (B₁ l)) :
    let S := E w (fun l => A₀ l * B₀ l) - E w (fun l => A₀ l * B₁ l)
      + E w (fun l => A₁ l * B₀ l) + E w (fun l => A₁ l * B₁ l)
    |S| ≤ 2 ∧
    S ≤ (1 - |E w A₀ - E w B₀|) - (-1 + |E w A₀ + E w B₁|)
      + (1 - |E w A₁ - E w B₀|) + (1 - |E w A₁ - E w B₁|) ∧
    (-1 + |E w A₀ + E w B₀|) - (1 - |E w A₀ - E w B₁|)
      + (-1 + |E w A₁ + E w B₀|) + (-1 + |E w A₁ + E w B₁|) ≤ S := by
  intro S
  refine ⟨?_, ?_, ?_⟩
  · have hS : S = ∑ l, w l * (A₀ l * B₀ l - A₀ l * B₁ l + A₁ l * B₀ l + A₁ l * B₁ l) := by
      simp only [S, E, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl (fun l _ => by ring)
    rw [hS]
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    calc ∑ l, |w l * (A₀ l * B₀ l - A₀ l * B₁ l + A₁ l * B₀ l + A₁ l * B₁ l)|
        ≤ ∑ l, w l * 2 := Finset.sum_le_sum (fun l _ => by
          rw [abs_mul, abs_of_nonneg (hw l)]
          exact mul_le_mul_of_nonneg_left (chsh_det (hA₀ l) (hA₁ l) (hB₀ l) (hB₁ l)) (hw l))
      _ = 2 := by rw [← Finset.sum_mul, h1, one_mul]
  · have := F8_fh_upper w hw h1 _ _ hA₀ hB₀
    have := F8_fh_lower w hw h1 _ _ hA₀ hB₁
    have := F8_fh_upper w hw h1 _ _ hA₁ hB₀
    have := F8_fh_upper w hw h1 _ _ hA₁ hB₁
    simp only [S]; linarith
  · have := F8_fh_lower w hw h1 _ _ hA₀ hB₀
    have := F8_fh_upper w hw h1 _ _ hA₀ hB₁
    have := F8_fh_lower w hw h1 _ _ hA₁ hB₀
    have := F8_fh_lower w hw h1 _ _ hA₁ hB₁
    simp only [S]; linarith

end CFC

namespace CFC

/-! ## 11. F7: identifiability map for background-field model classes

An observable family is any function of the joint output law. Two models with the same
joint output law cannot be told apart by any observable (`F7_obs_equiv`). Combined with
sections 1-4 and 7 this classifies the classes of docs/11 and the F2 table:

* constant field (A3+A4) and filter-only under closure (A2): output law equals that of a
  field-free physics (`F1_constant_field_is_physics`, `F1_closure_invisible`), so no
  observable of any order identifies them;
* field added to uniform noise: joint output law of two receivers is uniform whatever
  the field (`mask_two_receivers`), so it is unidentifiable from every family
  (`F7_masked_unidentifiable`);
* bias field behind an exactly alternating XOR mask: the law of each masked bit pair
  depends on the bias only through `e²` (`F7_pair_law`), so the sign is unidentifiable
  from every observable (`F7_sign_blind`), the mean channel is blind (`trial_mean`), and
  only the variance channel sees it, through `Var(e²)` (`variance_channel`);
* a lag-subtracted statistic (E21) is blind to field variation slower than its lag window
  (`F7_slow_blind`);
* in every class, a detection identifies a field (versus a shared physical cause) only
  through a non-flat pair profile (`e21_degenerate`, `e21_identified`). -/

/-- Observational equivalence: equal output laws give equal values of every observable. -/
theorem F7_obs_equiv {O : Type*} (L L' : O → ℝ) (h : L = L') (Φ : (O → ℝ) → ℝ) :
    Φ L = Φ L' := by rw [h]

/-- A field acting additively on uniform noise of two receivers is indistinguishable, by
any observable of the joint output law, from no field at all (zero coupling). -/
theorem F7_masked_unidentifiable {n : ℕ} [NeZero n] {Ω : Type*} [Fintype Ω]
    (pω : Ω → ℝ) (h1 : ∑ ω, pω ω = 1) (φ₁ φ₂ : Ω → ZMod n)
    (Φ : (ZMod n → ZMod n → ℝ) → ℝ) :
    Φ (fun o₁ o₂ => ∑ ω, ∑ x₁ : ZMod n, ∑ x₂ : ZMod n,
        pω ω * (1 / (n:ℝ)) * (1 / (n:ℝ)) *
        ((if x₁ + φ₁ ω = o₁ then 1 else 0) * (if x₂ + φ₂ ω = o₂ then 1 else 0)))
    = Φ (fun o₁ o₂ => ∑ ω, ∑ x₁ : ZMod n, ∑ x₂ : ZMod n,
        pω ω * (1 / (n:ℝ)) * (1 / (n:ℝ)) *
        ((if x₁ + (fun _ => (0 : ZMod n)) ω = o₁ then 1 else 0) *
         (if x₂ + (fun _ => (0 : ZMod n)) ω = o₂ then 1 else 0))) := by
  congr 1
  funext o₁ o₂
  rw [mask_two_receivers pω h1 φ₁ φ₂ o₁ o₂, mask_two_receivers pω h1 _ _ o₁ o₂]

/-- Law of one masked bit pair `s = b₁ + (1 - b₂)`, bits independent with `P(1) = 1/2 + e`:
`P(s = 0) = P(s = 2) = 1/4 - e²`, `P(s = 1) = 1/2 + 2e²`. -/
theorem F7_pair_law (e : ℝ) :
    (1 - (1/2 + e)) * (1/2 + e) = 1/4 - e^2 ∧
    (1/2 + e) * (1 - (1/2 + e)) = 1/4 - e^2 ∧
    (1/2 + e) * (1/2 + e) + (1 - (1/2 + e)) * (1 - (1/2 + e)) = 1/2 + 2 * e^2 := by
  refine ⟨by ring, by ring, by ring⟩

/-- Masked pair law as a function on `{0, 1, 2}`. -/
noncomputable def pairLaw (e : ℝ) : Fin 3 → ℝ := fun s =>
  if s = 0 then (1 - (1/2 + e)) * (1/2 + e)
  else if s = 1 then (1/2 + e) * (1/2 + e) + (1 - (1/2 + e)) * (1 - (1/2 + e))
  else (1/2 + e) * (1 - (1/2 + e))

/-- Sign blindness: biases `e` and `-e` give the same masked pair law, hence the same value
of every observable built from it (all moments, all orders). -/
theorem F7_sign_blind (e : ℝ) (Φ : (Fin 3 → ℝ) → ℝ) : Φ (pairLaw e) = Φ (pairLaw (-e)) := by
  congr 1
  funext s
  unfold pairLaw
  split_ifs <;> ring

/-- Slow-variation blindness of a lag-subtracted statistic: if the field state at the lag is
the same as at zero lag (variation slower than the window), the zero-lag minus lagged
covariance is exactly zero. -/
theorem F7_slow_blind {α β : Type*} [Fintype α] (w : α → ℝ) (g : β → ℝ)
    (a₀ aL : α → β) (hslow : ∀ x, aL x = a₀ x) :
    Cov w (fun x => g (a₀ x)) (fun x => g (a₀ x)) - Cov w (fun x => g (a₀ x)) (fun x => g (aL x))
      = 0 := by
  simp [hslow]

end CFC
