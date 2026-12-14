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
