# A degree descent for Artin–Schreier surfaces in every characteristic

Let $K$ be a field of characteristic $p>0$, let $q=p^k$ with $k\ge1$, and let $N=p^m$ with $m\ge0$. Write $\wp(Y)=Y^p-Y$. Suppose $a,b,C$ are nonzero elements of a perfect subfield of $K$. More generally it suffices that the finitely many roots used below belong to $K$. For **any** $d\in K$ consider

$$
 \wp(Y)=a H^{q+1}+b W^N H+C W+d.                        \tag{1}
$$

Every point is recoverable over at most two of its transformed scalar coordinates, by rational formulas over $K$. On a dense open these coordinates give a rational parametrization. In particular the assertion allows both original parameters to be hidden under reduction. The proof uses no valuation. It applies with $q$ and $N$ growing independently.

## Dividing the exponent by $q^2$

Replacing a term $D^{p^i}$ by $D$ on the right changes the ordinate by subtracting $D+D^p+\cdots+D^{p^{i-1}}$. Every such change has a polynomial inverse when the other coordinates are retained.

When $N\ge q$, put $H=S+\eta W^{N/q}$ with $\eta^q=-b/a$. The terms of degrees $N$ in $W$ times $S$, and the pure terms of degree $N+N/q$, cancel. What remains is

$$
 aS^{q+1}+a\eta W^{N/q}S^q+C W+d .
$$

* If $N\ge q^2$, remove $k$ Frobenius powers from the middle term. It becomes $(a\eta)^{1/q}W^{N/q^2} S$. This is (1) again with $N$ divided by $q^2$, and the new coefficient still belongs to the perfect subfield.
* If $q\le N<q^2$, put $e=N/q$. Then $e\mid q$. Removing the $e$-th power from the same term gives
  $$
     aS^{q+1}+\big((a\eta)^{1/e} S^{q/e}+C\big)W+d .
  $$
  Retain $S$ and the shifted ordinate to recover $W$ by division. If its coefficient vanishes, $S$ is the unique $q/e$-th root of a known lower constant and belongs to $K$. Retain $W$ and the ordinate there.
* If $N<q$, start directly from (1). Write $W=V+\theta H^{q/N}$ with $\theta^N=-a/b$. The two terms of degree $q+1$ in $H$ cancel. Replace $C\theta H^{q/N}$ by $(C\theta)^{N/q}H$. The result is
  $$
       \big(b V^N+(C\theta)^{N/q}\big)H + C V+d .
  $$
  Retain $V$ and the shifted ordinate. At a zero of the coefficient of $H$, the unique possible $V$ is in $K$, and one retains $H$ and the ordinate.

The integer $m$ decreases by $2k$ per reset. After exactly $\lfloor m/(2k)\rfloor$ resets one of the two terminal cases applies. All changes transport the actual point and thus preserve any side conditions on the original coordinates.

## Application to a family of varying surfaces

Use the project's fine-immediate henselian setup with coarse valuation $w$, coarse residue fields inside $\mathbb F_p((t))$, the lower curve-transfer input and compatible base monomials. Let $b$ be a negative-value monomial with $B=-w(b)>0$, let $N=p^m$ with $m\ge1$, and let $c\in K$ be coarse integral. Consider

$$
 \wp(y)=b\left(z^{q+1}-z+U^N z^{p+1}\right)+c.              \tag{2}
$$

**Positive-parameter theorem.** At every affine point with $u=w(U)>0$, finite mixed tests transfer if

$$
                  Nu\ \ge\ \frac{q}{q+p}B .                  \tag{3}
$$

At any $u>0$ the same conclusion holds whenever $h=z-1$ is coarse integral and $Nu+p w(h)\ge B$, allowing $h=0$. In characteristic two, $q=4$ gives the project's quintic for every $N=2^m$. The construction uses neither a residue transcendence hypothesis nor a bound on $q$. For $q>p$ the generic fiber over $U$ has genus $(p-1)q/2$ by its unique pole of order $q+1$. The argument concerns this specified family of surfaces.

Indeed, after $z=1+h$, expanding (2) and removing the displayed pure powers gives

$$
 b h^{q+1}+(bU^N+b^{1/q})h+b^{1/N}U
  + b U^N h^{p+1}+b^{1/p}U^{N/p}h+c.                         \tag{4}
$$

The powers removed were $b h^q, b U^N h^p, b U^N$. When $w(h)\ge0$ and $Nu+p w(h)\ge B$, the last two variable summands in (4) are coarse integral. Their sum $R$ is a function of the two coordinates. Choose $c_0\in\mathbb F_p[t,t^{-1}]$ matching the nonpositive $t$-digits of its coarse residue, so $R-c_0$ is fine-positive or zero. Remove it by the unique fine-positive Artin–Schreier correction, taking zero for zero error. Set $W=U+\xi$, where $\xi^N=b^{1/q-1}$. The remaining equation is exactly (1) with $a=b, C=b^{1/N}$, and additive constant $c+c_0-C\xi$. The two-scalar charts recover $U,h$ and the corrected ordinate. Their fine henselization then contains the original correction and $y$. The [two-scalar transfer input](IMMEDIATE_BALLS_AND_PROJECTIVE_TRANSFER.md) applies to every joint test.

For completeness, under (3) a point outside the integral-error region also transfers. For $z=0$ or $U=0$ there are at most two scalars already. If $w(z)<0$, the normalized term of degree $q+1$ uniquely leads in $z$, even at $q=p$, since $u>0$. At $w(z)>0$ the linear term leads. At $w(z)=0$ and $\bar z\ne1$, the reduced derivative is $\bar z^q-1\ne0$. In these cases the [simple-root observation](PRIME_POWER_DESCENT.md) recovers $z$ over $U,y$.

Otherwise $v_0=w(h)>0$. If $Nu+p v_0<B$, (3) gives

$$
   q v_0<q(B-Nu)/p\le Nu,\qquad
   qv_0<qB/(q+p)\le (1-1/q)B .
$$

Among the $h$-dependent terms of (4), $b h^{q+1}$ is uniquely lowest. The $bU^Nh$ term is higher by the first comparison, and $b^{1/q}h$ by the second. The other two terms are above $bU^Nh$ since $Nu<B$ and $v_0>0$. Move all $h$-independent terms to the ordinate side, divide by the leading monomial scale, and lift the simple root in the normalized $h$. This also proves the closed endpoint in (3).

## Allowing an arbitrary polynomial in the varying term

Replace $z^{p+1}$ in (2) by any $g(z)\in K[z]$ of degree at most $q+1$ with coarse-integral coefficients. Assume $g_0=g(1)$ and $g_1=g'(1)$ are units in the perfect subfield containing the monomials. Write

$$
 g(1+h)=g_0+g_1h+h^r A(h),\qquad r\ge2,
$$

where $A$ has coarse-integral coefficients. For a nonaffine polynomial take $r$ to be the first nonzero order beyond one. **All witnesses with $Nu\ge qB/(q+r)$ transfer.** On the collision chart the pointwise sufficient condition becomes $w(h)\ge0$ and $Nu+r w(h)\ge B$. For an affine $g$ every point has a rational chart, without a valuation restriction.

Indeed the new tail is the single expression $bU^N h^r A(h)$. When integral it can be removed by the same correction. The remaining linear coefficient of $h$ is $b g_1 U^N+b^{1/q}$. Set $W=U+\xi$ with $\xi^N=b^{1/q}/(b g_1)$. Peeling the constant power $b g_0U^N$ gives $C U$, $C=(b g_0)^{1/N}$. This is (1) with mixed coefficient $b g_1$ and a known additive constant. For affine $g$ these identities are exact without any correction. At $w(h)>0$ with $Nu+r w(h)<B$, the threshold gives $q w(h)<Nu$ and $q w(h)<qB/(q+r)\le (1-1/q)B$. The tail is strictly above $b g_1 U^N h$, even if several of its terms cancel. Thus the simple $(q+1)$-power recovers $h$. For coarse units away from one the original derivative is unchanged on reduction. At $w(z)<0$ the degree bound on $g$ makes $b z^{q+1}$ uniquely leading after collecting like terms. At $w(z)>0$ first move $bU^N g(0)$ to the known side and use the linear term. This proves the global value-range claim.

The same calculation gives a relative reduction in any dimension. Allow the coefficients of $A$ to be rational functions of additional scalars $P_1,\ldots,P_e$, regular and coarse integral at the point, keeping $g_0,g_1$ fixed. On the integral-tail chart retain these $e$ scalars together with the two terminal coordinates. They recover the original tuple in their fine henselization, including the tail correction. The equation therefore reduces a guarded problem on $e+3$ scalars to one on $e+2$. Turning this into unconditional guarded transfer for $e>0$ would require the corresponding lower-arity theorem.

## A local test when an exact coefficient power is unavailable

The final calculation in the [small transition chart](QUINTIC_TRANSITION_SMALL_X.md) suggests the following independent sufficient test. It applies in any characteristic. Let $Q=p^j>1$ and let $n>Q$ be prime to $p$. Suppose a chart with $e$ integral parameters $\mathbf P$ and a fiber coordinate $z$ of positive value has equation

$$
 \wp(y)=a\big(Uz^n+Cz^Q\big)+bG+E .
$$

Here $\alpha=w(a)<\beta=w(b)<0$, $a$ has a $Q$th root in the base, and $\alpha/Q\ge\beta$. All coefficient functions are integral and regular on the chart, with denominators that are units on reduction. Allow auxiliary coordinates determined by simple residual equations with invertible auxiliary Jacobian. The following assumptions are identities or divisibilities in these coordinates, so they persist when taking residual derivatives.

* $E/b$ is zero on reduction. There is an available regular $C_0$ on the chart with
  $C=C_0^Q+z^{\,n-Q}C_1+\theta C_2$, where $w(\theta)\ge\beta-\alpha$ and $C_1,C_2$ are regular integral functions.
* $U+C_1$ is a unit at the witness. On the residual coefficient chart at $z=0$, the reduction of $G$ has a nonzero derivative in one parameter direction after solving the auxiliary equations.

Then the original point lies in the fine henselization of at most $e+1$ scalars. Indeed remove the $Q$th power $(a^{1/Q}C_0z)^Q$ by the ordinate shift. Its replacement has value strictly above $\beta$. The term $a\theta C_2z^Q$ is also strictly above $\beta$. If $z\ne0$, put $v=w(z)$. When $\alpha+nv\le\beta$, keep $\mathbf P$ and the shifted ordinate. After scaling $z$ to a unit the term with exponent $n$ has a simple derivative. At equality the other possible term reduces to $G$ at $z=0$, independently of the normalized fiber variable. When $\alpha+nv>\beta$, keep $z$, the shifted ordinate and the other $e-1$ parameters. After scaling by $b$, the indicated derivative of $G$ recovers the last parameter by Hensel. The latter argument also handles $z=0$. The auxiliary equations recover their actual roots in either projection.

This criterion allows arbitrarily large contact order $n$ and any number of coefficient parameters. Its substantive hypothesis is the indicated approximation of $C$ by a power *on the chart*, together with a nonvanishing derivative in the next residual coefficient. A value estimate only at one point does not suffice for that derivative argument. Several of the quintic calculations above construct such approximations from new coordinates. The criterion itself supplies no procedure for producing them at an arbitrary singularity.

The decreasing integer belongs to (1). In (2) it becomes available after the error in (4) can be removed. For $q=4,N=16$ in the original characteristic-two quintic, further changes of variables now treat all those points. At other exponents a uniform argument for negative error remains open. [Complete quintic proof](QUINTIC_PROGRESS_CHECKPOINT.md). [Positive collision calculations](QUINTIC_COLLISION_CHART.md) · [Exact finite-field polynomial checks](scripts/power_plus_one_checks.py)
