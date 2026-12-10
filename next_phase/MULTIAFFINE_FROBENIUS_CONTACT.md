# Simultaneous mixed corrections with separated Frobenius powers

Consider a single polynomial over a henselian valued field of characteristic $p$ with residue field $\mathbb F_p$, value group a $\mathbb Z$-group and named uniformizer $t$. Normalize $v(t)=1$. Suppose the lower field is extremal on integral boxes in the number of variables in use. The upper field for soundness only needs the same characteristic, residue field and a $\mathbb Z$-group with the same uniformizer. This includes pairs of models of the Laurent field theory.

## Statement

Let $q_i=p^{e_i}>1$, and let $A_i$ have value $a_i$ with $0\le a_i<q_i$. Require the arithmetic progressions $a_i+q_i\mathbb Z$ to be pairwise disjoint. They may have gaps. Set
$$
 P(X)=\sum_i A_i X_i^{q_i}+M(X),
$$
where $M$ has degree at most one **in each variable separately**. Every product of distinct variables can occur, with independent coefficients. For each fixed list of exponents and weights, omission of $c$ from the affine image of $P$ has a finite existential valued-field certificate, uniform in $A_i,M,c$. The same holds for the integral-box image when $M$ and $c$ are integral. Consequently bare point existence in each of these domains transfers downwards for this family. No resolution of singularities is used here.

The number of variables, the Frobenius degrees, and the number of simultaneously active mixed terms are unbounded across the theorem. Equal powers $q$ and distinct weights from $0,\ldots,q-1$ are the simplest instance. A heterogeneous example has powers $(2,4,8,8)$ and weights $(0,1,3,7)$. The theorem concerns one equation in the displayed coordinates. It does not supply those coordinates for a general hypersurface or establish transfer with arbitrary extra guards.

## Ordered boxes and the certificate

At a center $x$ write $r=c-P(x)$, $\gamma=v(r)$ and expand
$$
 P(x+d)-P(x)=\sum_i A_i d_i^{q_i}+\sum_{\varnothing\ne I} C_I\prod_{i\in I}d_i .
$$
The coefficients $C_I$ are polynomials in the center and input coefficients. Put $Q=\max_i q_i$ and define
$$
 b_i(k)=\left\lceil (k-a_i)/q_i\right\rceil,\quad
 B_k=\{d:v(d_i)\ge b_i(k)\},\quad
 s_I(k)=v(C_I)+\sum_{i\in I}b_i(k).
$$
Ignore zero coefficients. Each $B_k$ admits at most one pure term of value exactly $k$, on the axis $j$ for which $k\equiv a_j\pmod {q_j}$. The term can have this value when the scaled coordinate is a unit. Disjointness gives $w_I:=\sum_{i\in I}Q/q_i\le Q$ by counting residues modulo $Q$. Thus
$$ s_I(k+Q)=s_I(k)+w_I. $$
On each residue class the difference $s_I(k)-k$ can only decrease as $k$ increases. This comparison also holds across **nonstandard** distances: for $k'=k+Qd$ the exact change is $(w_I-Q)d$ in the value group.

The certificate is a center in the chosen domain with $r\ne0$, satisfying both conditions below. In the integral case require $k\ge0$ in the preceding-shell checks; $\gamma\ge0$ there.

1. At the $Q$ preceding levels $k=\gamma-Q,\ldots,\gamma-1$, every $s_I(k)>k$. By the comparison this gives the same inequality at every earlier relevant level.
2. At $k=\gamma$ all $s_I(\gamma)\ge\gamma$. Scale each increment by a lower element of value $b_i(\gamma)$ and divide the Taylor difference by $r$. Its reduction is zero **as a function** on $\mathbb F_p^n$.

These are finite existential conditions. For each required $k$, witness the scales $u_i\ne0$ by $k\le a_i+q_i v(u_i)<k+q_i$. Use products to test $s_I(k)$. Condition 2 evaluates the divided polynomial at the finitely many prime-field tuples, asking for positive value each time. There is no quantification over a ball, varying length digit string, or nonstandard exponent. If desired, reduce the residue test symbolically using $U_i^{q_i}=U_i$ on the prime field.

**Soundness.** Any possible nonzero increment has a smallest pure value $m=\min_i(a_i+q_iv(d_i))$, attained uniquely. If $m<\gamma$, condition 1 makes every correction on $B_m$ higher than $m$. The Taylor difference has value $m$. If $m\ge\gamma$, the increment belongs to $B_\gamma$, and condition 2 makes the difference have value greater than $\gamma$. Neither difference equals $r$. The argument holds upstairs, including for increments with values outside the lower group. In the integral case increments between integral tuples have $m\ge0$.

## Why a finite optimum has this certificate

First work at a global best center, with finite residual. Existence is addressed below. Call $k$ a contact when some $s_I(k)\le k$. If there is any contact up to $\gamma$, let $h$ be the first relevant one. Existence of this first element requires a bound on the left in the affine case, established below. Within each residue class modulo $Q$ the inequalities are linear in the group variable, hence admit a first solution whenever bounded on the left (division with remainder by fixed positive integers in a $\mathbb Z$-group). Take the least of the finitely many candidates. This avoids induction from a distant valuation.

At $h$ every $s_I(h)\ge h$ and some equals $h$. Indeed $s_I$ is nondecreasing and $s_I(h-1)>h-1$; at the initial integral level $h=0$ use integrality. Choose scales for $B_h$ and a denominator of value $h$. The normalized Taylor reduction has the form
$$
 R(U)=aU_j^{q_j}+g(U)
$$
where the pure term is omitted if its class is absent, and $g$ is a nonzero multiaffine polynomial with zero constant. Different subsets give different monomials, so a term at contact survives formally.

* If $g$ depends on $U_i$ off the active axis (any $i$ if the pure term is absent), its coefficient as a polynomial in $U_i$ is a nonzero multiaffine polynomial in the other variables. Such a polynomial is nonzero at some prime-field tuple, by interpolation even on $\{0,1\}^{n-1}$. Fix those residues. The reduction in $U_i$ is a linear polynomial with nonzero slope. Every residue target then has a simple preimage. Lifting in that one coordinate by Hensel represents **every** residual of value at least $h$ on $B_h$, contradicting a finite optimum.
* Otherwise $g=bU_j$ with $b\ne0$. Its derivative in $R$ is $b$, and its residue function is $(a+b)U_j$. If $a+b\ne0$ every residue lifts. If $a+b=0$ the zero residue lifts by Hensel at zero, so a finite optimum requires $\gamma=h$ and the entire reduced function vanishes. This is precisely condition 2.

If there is no contact through $\gamma$, the matching pure axis, when present, matches the leading residue of $r$ and improves the optimum. If that axis is absent, every term on $B_\gamma$ has value greater than $\gamma$, again certifying condition 2. In each case all earlier levels are free of contact.

**The global box.** The integral domain is the initial box $B_0$, where extremality directly gives a best center. For the whole field consider the expansion at zero. Terms with $w_I<Q$ satisfy $s_I(k)>k$ for all sufficiently small $k$, by the explicit linear comparison on finitely many residue classes. A support with $w_I=Q$ can exist only for a full cover by the progressions and $I$ the full set of coordinates. In that case $\sum_i b_i(k)=k$: it holds on the standard residues $0,\ldots,Q-1$ since exactly one coordinate bound rises at each step from zero, and on every translate by the exact $Q$-shift. The difference $s_I(k)-k$ for the full product is its coefficient value independent of $k$ and of center.

If the full product is absent or has positive coefficient value, sufficiently far left all corrections are strictly higher. Outside some lower box even the smallest pure value is strictly below $v(c-P(0))$, so no point there improves zero (if $c=P(0)$ we are done). Extremality after scaling this box gives a global best center. The same left bound argument applies to its Taylor coefficients for finding $h$.

If the full product has value $v(C)\le0$, the affine image is the entire field. Choose a lower level $k$ sufficiently negative that every smaller support in the expansion at zero has $s_I(k)>k$ and $k+v(C)\le v(c-P(0))$. On $B_k$, divide by an element of value $k+v(C)$. The reduction is a nonzero full product, possibly plus the one active pure power when $v(C)=0$. A full cover here has at least two variables. Fixing all variables other than one off the active axis to residue one gives a nonzero slope, and Hensel solves the affine equation. This last argument uses large boxes only for affine points.

## A tie that survives affine changes

Take $p=2$, eight variables with $q_i=8$, $A_i=t^i$ indexed from $0$, and
$$ M=X_0+X_0X_1+X_2X_3. $$
At center zero the first contact is $0$: at $-1,\ldots,-8$ the stated inequalities follow from the ceilings above. Modulo $t$ the function is $u_0u_1+u_2u_3$. Every individual axis gives zero; both mixed products are nonzero and cancel at $(1,1,1,1)$. Their polar bilinear form has rank four, invariant under invertible affine coordinate changes. A single product of two linear forms has polar rank at most two, and additive terms contribute no polarization. Hence a shear cannot turn this example into a single quadratic product plus additive terms. Nevertheless, fixing $u_0=1,u_2=u_3=0$ makes $u_1$ a simple lifting direction for either target. The entire integral target ball is represented.

## A wall one monomial away

Over $\mathbb F_2((t))$ take
$$ F=x^4+t y^4+t^2 z^4+t^3 w^4+xy+y^2 . $$
At depth zero its residue **function** is $x+xy+y$, zero only when $x=y=0$ in the residue field. All residue zeros have vanishing formal gradient. In particular $F=t$ has no integral point: a solution would have $x,y\in t\mathcal O$, making every term divisible by $t^2$. No affine point outside the integral box solves it either. For $m=\min(4v(x),1+4v(y),2+4v(z),3+4v(w))<0$, the unique smallest pure term dominates: $v(y^2)\ge(m-1)/2$ and $v(xy)\ge(2m-1)/4$, both strictly above $m$ for $m<-1$; at $m=-1$ both $x,y$ are integral. Thus zero is a best center for target $t$, with optimal value $1$ strictly beyond the first contact $0$.

The integral image is exactly $\mathcal O\setminus t\mathcal O^\times$. Units lift at $(x,y)=(0,1)$ via the $x$ derivative. For a target in $t^2\mathcal O$ substitute $x=tX,y=tY$, divide by $t^2$, and obtain $t^2 X^4+t^3Y^4+z^4+t w^4+XY+Y^2$. Set $Y=1,z=w=0$; the residue equation in $X$ is linear with unit derivative. This gives an exact second step. The extra square is additive in characteristic two, but is a *lower* Frobenius power on an already occupied axis. Multiaffinity of the correction cannot simply be relaxed to allow lower additive powers. A general rule for progressing after such an all-singular contact remains open.

## What an all-singular residue fiber can encode

There is a precise description in characteristic two if lower additive powers are allowed. Suppose a normalized Taylor reduction is a sum of a multiaffine polynomial and univariate additive polynomials. Write $f:\mathbb F_2^n\to\mathbb F_2$ for its residue function. Let $a_i$ be the sum in $\mathbb F_2$ of the coefficients of the powers $U_i^{2^e}$ with $e\ge1$ in this reduction. For each standard unit vector $e_i$ one has, at every residue tuple,
$$
 \partial_i R(u)= f(u+e_i)+f(u)+a_i.
$$
Indeed the finite difference is the derivative for multiaffine terms and for linear terms, while higher additive powers have derivative zero and finite difference their coefficient.

It follows that a zero fiber is entirely singular exactly when it is invariant under toggling each coordinate with $a_i=0$ and has no pair of zeros differing only in a coordinate with $a_i=1$. Equivalently, after dropping the free coordinates, its zeros form an independent set of vertices in the Boolean cube (no shared edge). Every such independent set actually occurs. Given an independent set $Z$ in $n$ coordinates, take $q=2^e>n$, weights $1,\dots,n$, and the polynomial
$$
 \sum_{i=1}^n t^i X_i^q + \sum_{i=1}^n X_i^2 + g(X).
$$
Choose $g$ as the unique multiaffine representative of the Boolean function $\mathbf 1_{u\notin Z}+\sum u_i$. On the integral box the reduction has zero set $Z$, and $a_i=1$ for every coordinate. The derivative formula proves all zeros singular. One can choose $0\in Z$ to make this a Taylor contact at the origin with constant zero. This realizes arbitrarily complicated residue branching with separated *top* powers. The construction by itself gives no lower bound on the complexity of all possible certificates.

**Unbounded depth with an exact jump.** On the integral box take
$$ T=t x^4+t^2 y^4+x^2+xy+y^2. $$
For any nonzero pair put $d=\min(v(x),v(y))\ge0$. The quadratic has value $2d$: its reduction has no nonzero zero in $\mathbb F_2^2$. The quartics have strictly larger value. Every nonzero integral value therefore has even valuation. Conversely, for $v(c)=2d$ take a lower element $s$ of value $d$, substitute $(x,y)=s(X,Y)$ and divide by $s^2$. The unit target has a simple residue preimage $(1,0)$ via the $Y$ derivative, so every such target occurs. At $c=t^{2D+1}$ for a standard $D\ge0$, the zero center has optimal residual $2D+1$; at each of the scales $0,\ldots,D$ the zero residue forces both next coordinates to vanish. Thus checking successive singular fibers one digit at a time takes unboundedly many steps even for a fixed two-variable quartic. The parity proof also covers odd nonstandard target valuations directly. This example isolates the need for a rule that recognizes repeated homogeneous behavior or proves descent when the normalized equation changes.

[Independent finite quotient checks](../lab/check_multiaffine_contact.py) compare direct integral images with the certificate at every center. They include characteristic two and three, incomplete and complete covers, unequal exponents, and a full product with unit coefficient. Across 560 coefficient choices and 4,456 targets there were 458 omissions, all certified. The script also checks the two explicit image examples, the Boolean fiber criterion, and the norm example at finite precision. The field statements above use the valuation and Hensel arguments.
