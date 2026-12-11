# When an entire family of unary gates can simulate arbitrary circuits

Let $K=\mathbb F_p((t))$, with named $t$ and valuation ring $O$. Fix a bounded-degree polynomial family $f_\theta\in O[X]$. Its allowed coefficient tuples have an effective existential presentation over $\mathbb F_p(t)$. The parameter of a gate is visible in the circuit's input. A hidden integral variable appears at only one leaf. Allow ordinary affine operations and multiplication of independent subtrees. The positive theorem permits any number of those multiplications. The hardness construction uses just one. Constant polynomial members may be treated separately. All nonconstant unary gates are evaluated on integral inputs.

There is an effective dichotomy under the standing resolution hypothesis for this circuit model.

* With bounded derivative loss over all members and all integral disks, the possible scalar outputs have uniform descriptions by valuations and finitely many leading digits of differences from finitely many centers. In particular omission of a target, including with a specified tolerance, admits effective existential formulas in the visible parameters.
* With unbounded loss, effective parameter-preserving omission for these circuits would give effective complements of arbitrary existential field predicates, hence full decidability under resolution. In this direction it is enough to use the same polynomial member at all gates if known nonzero parameter scalars may be inverted. There is also a version using only integral affine coefficients, with one member permitted per level of the tree.

The sides describe the power of this circuit model. The hardness implication is a reduction and does not assert that any of these problems is undecidable. Under resolution one can decide which loss condition a given existentially specified coefficient family satisfies. If bounded, one can compute a sufficient digit budget. [Loss criterion and recognition](BOUNDED_DERIVATIVE_LOSS_AND_UNARY_IMAGES.md) · [Full value spectra](EXISTENTIAL_VALUE_SPECTRA_AND_GAUSS_DERIVATIVE_LOSS.md)

## Bounded loss composes

Write $f(c+Z)-f(c)=\sum_{i\ge1} a_i(c)Z^i$. On a disk about $c\in O$ of finite integer radius exponent $r\ge0$, put
$$
  \Delta=\min_{p\nmid i}\{v(a_i(c))+ir\}
            -\min_{i\ge1}\{v(a_i(c))+ir\}.
$$
The first minimum is infinite when all its coefficients vanish. For nonconstant $f$ the second minimum is finite. With $\Delta\le C$ uniformly, the cited unary theorem takes a source guard inspecting $D$ leading digits to an output description using at most $\max(2C+1,D+C)$ leading digits. A certificate for the centers is uniform in the target and can be chosen once for the entire output set.

The [independent sum and product rules](READ_ONCE_ARITHMETIC_AND_A_TAME_POWER.md) continue to work when the first $L$ digits of the normalized unit are observed. For completeness, when eliminating $x$ from affine forms, divide by nonzero slopes, and either take $x$ equal to a center or choose a closest center $c$, the value $r=v(x-c)$ and the $L$ leading digits of $x-c$. For another center $c'$, the value of $x-c'$ is the minimum of $r$ and $v(c-c')$. At equality the leading residues must not cancel because $c$ is closest. To compute $L$ digits of their sum, discard either summand whose value exceeds the minimum by at least $L$. In all remaining cases its offset is one of finitely many integers, and its normalized digits are added in $O/t^L O$. Every permitted phase occurs by taking $x-c$ to be a pure power of $t$ times the specified unit representative in the proof. Presburger elimination and the finite digit predicates in the cited results turn the result and its negation into field formulas. No cross-section appears in those formulas. After eliminating a child of a sum or product all remaining centers are affine in the outgoing wire, with parameter-only slopes. An input restriction to $O$ can be imposed before a unary gate even when an earlier affine operation had unbounded output. Induction on the finite tree proves the positive statement.

## Unbounded loss produces a certifiable Frobenius approximation

For any nonzero precision $a\in tO$ and $p$-power $q>1$ up to the degree bound, consider the following test on a family member, $c\in O$ and $0\ne h\in O$. Put $d=a_q(c) h^q$. Require $d\ne0$ and
$$
                     a_i(c) h^i\in daO\qquad(1\le i\le\deg f,\ i\ne q).
$$
These are finite field tests with parameters. They certify that the unary expression
$$
          T(W)=\frac{f(c+hW)-f(c)}{d}
$$
takes integral values throughout $O$ and is congruent to $W^q$ modulo $aO$ there.

Suppose losses have no finite upper bound, including the case of a nonconstant polynomial with zero derivative. Take a sequence of members and disks with losses tending to infinity. Translate each disk to zero, rescale it to $O$, subtract its constant, and divide by a coefficient of least valuation in this rescaled polynomial. The resulting polynomials $g_j$ have bounded degree and integral coefficients, with at least one nonconstant unit coefficient and zero constant. On a subsequence the same index is a unit. Compactness gives coefficientwise convergence to a nonconstant $g$. Every coefficient at an index prime to $p$ vanishes in $g$. Consequently
$$
                   g(X)=P(X^q),\qquad P'\ne0,
$$
where $q>1$ is the greatest common power of $p$ dividing all exponents that occur. This factors the exponents only and requires no roots of field coefficients.

Choose $u\in O$ with $P'(u^q)\ne0$, possible over the infinite field. In $g(u+Z)-g(u)$ the first nonzero term is of degree $q$. After the substitution $Z=\epsilon W$ for sufficiently small nonzero $\epsilon\in O$, all higher terms are in $aO$ times the nonzero degree-$q$ coefficient. The coefficient conditions persist on some neighborhood in coefficient space, since membership of a ratio in $aO$ is clopen and the denominator stays nonzero. Thus an actual $g_j$ passes the same test. Undoing its normalization produces an actual $f_\theta$ with the displayed certificate. One fixed $q$ therefore works at **every** precision. Moreover $h$ can be required to have arbitrarily large valuation for each precision: make $\epsilon$ sufficiently small first and note that the original disk scale was integral.

Conversely, if one such $q>1$ has certified approximations at arbitrarily fine precisions, the Gauss derivative loss on each certifying disk is at least $v(a)$. The normalized degree-$q$ coefficient has value zero, and every exponent prime to $p$ has coefficient in $aO$. This proves the equivalence. It describes the local degeneration constructively enough that a guessed calibration can always be checked over the actual field. The limiting coefficients never enter the decision formula.

## From one approximation to the full omission question

Use the [single-product tree packing](ONE_MIXED_GATE_ON_A_TREE.md). At original precision $s\in tO\setminus\{0\}$ it asks a single congruence modulo $a=s^Q$ between a product of two sums of independent $Q$th powers and an affine sum of other independent $Q$th powers. The explicit positional slots enforce every original multiplication and affine compatibility. The source coefficients and tolerances remain free.

Choose $Q=p^k$ sufficiently large for the circuit, taking $k$ a multiple of every $e\ge1$ with $p^e$ at most the unary degree bound. Some $q=p^e$ from this finite list has a calibration at $a$. Iterate its calibrated unary expression $k/e$ times on each leaf. Each iterate stays integral and agrees with the corresponding iterated Frobenius modulo $aO$, since $x\mapsto x^q$ preserves that congruence. Thus the calibrated circuit has exactly the correct answer. The denominator $d$ is a visible scalar; all uses of $d^{-1}$ are on the guaranteed domain. The same calibrated member may be reused at every occurrence.

For an existential omission formula at the original inputs, disjoin over the finite list of $q$. In each case existentially guess the family member, its membership witnesses and calibration data and apply the alleged parameter-uniform omission formula to the resulting circuit. At least one calibration exists and every valid one preserves the answer. This justifies existential choice even for the negative answer. A different algorithm for each externally chosen coefficient tuple could fail to provide the required uniform formula. The [finite-precision and proper-replacement argument](SHARP_HENSEL_PRECISION_FOR_NONLINEAR_WITNESSES.md#every-diverging-additive-allowance-for-uniform-omission) converts omission of arbitrary integral circuit systems to the full field conclusion.

To restrict all affine coefficients to $O$, choose fresh calibrations at successive levels, shared by all leaves at that level. Begin with $d_0=1$. At level $i$ impose $v(h_i)\ge v(d_{i-1})$, possible for the same $q$ by the deep-disk assertion. Use the integral gate
$$
 Y\longmapsto f_i\big(c_i+(h_i/d_{i-1})Y\big)-f_i(c_i)
$$
and keep $d_i=a_q(c_i)h_i^q$. If $Y=d_{i-1}(W^{q^{i-1}}+a z)$ with $z\in O$, its new value belongs to $d_i(W^{q^i}+aO)$. At the last level each leaf therefore represents a $Q$th power with the same multiplier $d_*$ and relative precision $a$. Scale all constants in the two product factors by $d_*$, and multiply the similarly scaled third linear expression by $d_*$. Testing at precision $d_*^2a$ gives the same answer by cancellation in the field. This version allows one visible member of the family per level. The search for calibrations is finite in length and remains existential.

For a single fixed polynomial over $\mathbb F_p(t)$ this puts both sides in familiar terms. If all integral local multiplicities are prime to $p$, the [fixed-polynomial phase theorem](TAME_PHASES_AND_UNBOUNDED_CENTERS.md#exact-existence-criterion-for-a-fixed-polynomial-on-the-integral-disk) applies on all disks with a fixed output-center budget; the converse direction of the bounded-loss image theorem then gives bounded loss. If the local multiplicity at one integral point is divisible by $p$, the smallest-order Taylor term there has index divisible by $p$, giving unbounded loss on shrinking disks. In the hard case it is enough to keep all coefficients of the original polynomial fixed. What remains for general decidability is uniform omission even in this second case, where a single independent multiplication can compare the packed Frobenius data.
