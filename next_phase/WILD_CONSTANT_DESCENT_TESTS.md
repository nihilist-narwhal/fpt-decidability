# Wild descent and two genus-three tests

Three results distinguish possible routes to transferring rational points over an immediate extension. Constant descent data give an exact finite residue-field test in every dimension. A genus-three family exhibits arbitrarily deep wild ramification where this test succeeds. A second genus-three family shows that for general descent data, even the whole stable model with its Galois action, truncated at any fixed precision, can miss whether a point descends. The last example concerns bounded precision. It gives no counterexample to immediate transfer or decidability.

## A finite test for constant descent data

Let $(K,v)$ be henselian of equal characteristic $p$ with finite residue field $k$. Let $L/K$ be a finite defectless Galois extension with group $G$ and residue field $l$. Write $E/K$ for an immediate extension and use compatible valuations in a common overfield. Suppose a proper variety $X/K$ becomes isomorphic over $L$ to $D_L$ for a proper variety $D/l$, where $l$ embeds in $L$ as its coefficient field. Assume the transported Galois descent datum comes from semilinear automorphisms of $D/l$. More explicitly, each generic-fiber descent isomorphism must be the scalar extension of its proposed residue-field isomorphism, with the usual action on field coefficients.

Then
$$
 X(E)\ne\varnothing
 \quad\Longleftrightarrow\quad X(K)\ne\varnothing
 \quad\Longleftrightarrow\quad D(l)^G\ne\varnothing.
$$
Here $G$ acts on the finite set $D(l)$ through the given descent datum, including its action on $l$. This allows arbitrary wild inertia.

**Proof.** Put $e=[vL:vK]$ and $f=[l:k]$. A defectless valuation basis for $L/K$ consists of products $b_i c_j$, where the values of the $b_i$ represent the $e$ cosets and the residues of the units $c_j$ form a $k$-basis of $l$. In a linear combination over $E$, normalize the coefficients in each coset by an $E$-coefficient of minimal value. Within that coset the leading residues cannot cancel because $Ev=k$. Different cosets have different values because $vE=vK$. Thus the same $ef$ products stay linearly independent. It follows that $EL/E$ is Galois with the same group, and that its residue field is $l$, by the fundamental inequality and the degree bound $[EL:E]=ef$. Equality also gives uniqueness of the extension of the valuation from $E$ to $EL$, so the full group acts on its valuation ring.

An $E$-point gives an equivariant $EL$-point on $D$. The proper constant model extends it to the valuation ring of $EL$. Uniqueness of that extension makes its reduction an element of $D(l)^G$. Conversely, the canonical embedding $l\hookrightarrow\mathcal O_L$ sends each residue class to its unique root of $T^{|l|}-T$ in that class. Hensel's lemma and equal characteristic make this a field embedding compatible with every Galois automorphism. A fixed residue point therefore gives a fixed constant $L$-point, which descends to $K$. Finally any $K$-point gives an $E$-point.

The finite set can be checked once the splitting extension, constant model and descent maps are supplied explicitly. The argument provides no general procedure for finding these data for an arbitrary input variety. Merely having a smooth proper model over the splitting extension is a weaker hypothesis.

## Constant twists with no tame semistable model

Take $K=\mathbb F_2((t))$ and let $D/\mathbb F_2$ be the smooth projective curve with affine equation
$$
 y^2+y=f(x),\qquad f(x)=\frac{x^2+x}{(x^2+x+1)^3}.
$$
Over an algebraic closure the denominator has two distinct roots, and the numerator equals 1 at both. Each pole has order 3. The Artin–Schreier double cover is geometrically connected, since an Artin–Schreier coboundary cannot have a pole of odd order. The different exponent at each pole is $3+1$, so Riemann–Hurwitz gives $2g-2=-4+2\cdot4=4$. The deck involution $\iota(y)=y+1$ fixes only the geometric points above the poles. Neither lies above a rational point of the base. Thus $D(\mathbb F_2)$ contains points above $0,1,\infty$, and none is fixed by $\iota$.

For $a\in K$ write $C_a$ for the smooth projective curve given by $y^2+y=a+f(x)$. For every odd integer $N>0$, take $a=t^{-N}$ and $L=K(u)$, $u^2+u=a$. The extension is totally ramified quadratic, since a root has valuation $-N/2$. Over $L$, translating $y$ by $u$ identifies $C_a$ with $D_L$. The nonidentity Galois element acts on the constant special fiber by $\iota$. The finite test gives $C_a(K)=\varnothing$, even though $C_a(L)$ contains points. The standard complete discretely valued $K$ itself has no proper immediate extension. For a nonstandard instance, take an ultraproduct of these fields and parameters with $N$ unbounded through odd integers. Its parameter still has negative valuation outside $2vK$, so adjoining $u$ gives a defectless totally ramified quadratic extension with the same descent action. The same finite test excludes a point in every immediate upper field of this base.

There is no finite tame extension $M/K$ over which $C_a$ has semistable reduction. Indeed, the normalized valuation of $a$ in $M$ remains odd and negative, so $LM/M$ is still totally ramified quadratic. A semistable model over $M$ would give a stable model by stabilization in genus 3. Its base change to $LM$ would carry trivial descent action on the special fiber, because inertia acts trivially on the residue field. The constant stable model over $LM$ has the nontrivial action $\iota$ on that fiber. The unique isomorphism extending the generic identification of stable models intertwines those actions, a contradiction. For uniqueness over a discrete valuation ring, see Deligne and Mumford, *The irreducibility of the space of curves of given genus*, §1. [Original paper](https://doi.org/10.1007/BF02684599)

There is also a direct check for **every** $a$ over any henselian field of characteristic 2 with residue field $\mathbb F_2$. For integral $x$, the denominator of $f$ is a unit and the numerator has zero residue. For $v(x)<0$ we have $v(f(x))=-4v(x)>0$. At infinity $f=0$. There are no rational poles. Hensel's lemma puts every such value of $f$ in $\wp(K)$, where $\wp(b)=b^2+b$. Hence
$$
 C_a(K)\ne\varnothing\quad\Longleftrightarrow\quad a\in\wp(K).
$$
For sufficiency take $x=0$. In particular, existence of points after a wild splitting extension alone loses the obstruction already in this family.

## A fixed truncation misses solubility even in stable genus three

Fix any odd $N=2h-1>0$. Use the same $K,L,u$ as above, and write $s=t^h u$. Then $s^2+t^h s+t=0$ is Eisenstein, $s$ is a uniformizer of $L$, and $\mathcal O_L=\mathcal O_K\oplus\mathcal O_Ks$. Let $\sigma$ generate $\operatorname{Gal}(L/K)$. For $q=1$ or $q=1+t^N$, descend the projective line over $L$ through the semilinear involution sending the affine parameter $z$ to $q/z$. A point on the descended conic corresponds to a point fixed by $z\mapsto q/\sigma(z)$. The involution exchanges zero and infinity. Thus a point exists exactly when $q$ is a norm from $L^\times$.

For $q=1$, take $z=1$. The unit $1+t^N$ cannot be a norm. A proposed preimage must be a unit $c+ds$ with $c\in\mathcal O_K^\times$ and $d\in\mathcal O_K$. Its norm is
$$
 c^2+t^h cd+td^2.
$$
If $j=v(d)<h-1$, the odd-degree coefficient at $1+2j$ is 1, appears before the mixed term, and contradicts the target. If $j=h-1$, the coefficients at $2h-1$ from the two terms involving $d$ sum to zero since the residue field is $\mathbb F_2$. If $j>h-1$ or $d=0$, both vanish at that degree. The square $c^2$ has only even exponents. All cases rule out the proposed norm.

Lift this pair of conics to genus 3. Over $\mathcal O_L$, take the double cover $D_q$ given away from $z=0,\infty$ by
$$
 y^2+y=(z+q/z)^3.
$$
Near zero set $W=z^2y$, giving $W^2+z^2W=z(z^2+q)^3$. Near infinity set $v=1/z$ and $T=v^2 y$, giving $T^2+v^2T=v(1+qv^2)^3$. These monic charts glue to a finite flat cover of the projective line, hence give a proper flat model. Away from the poles the partial derivative in $y$ is 1. At zero and infinity the derivatives in the base coordinate are units $q^3$ and 1 respectively. The model is smooth and each geometric fiber has genus 3 by the same two-pole calculation as above. In particular it is a stable model.

The semilinear involution acts by $z\mapsto q/z$ and fixes $y$. It exchanges the two charts, with $W$ pulling back to $q^2T$. Descend the generic fiber along $L/K$ and call the resulting curve $X_q/K$. For $q=1$, the point $(z,y)=(1,0)$ descends. For $q=1+t^N$, the equivariant map to the projective line would send any descending point to a solution of the impossible norm equation. Therefore $X_1(K)\ne\varnothing$ and $X_{1+t^N}(K)=\varnothing$.

Nevertheless, the two smooth stable models over $\mathcal O_L/(t^N)$ with **their entire semilinear descent actions** are isomorphic, as their chart and action formulas agree there. They also share the same extension $L/K$ within each comparison. Since $N$ is arbitrary and $v_L(t)=2$ with $v_L(s)=1$, this rules out any fixed truncation order measured in either uniformizer. The reduction has a rational fixed point in both cases. Taking an ultraproduct with $N$ tending to infinity gives two curves whose displayed equivariant models agree at every standard finite truncation, while their opposite point answers persist by Łoś’s theorem. An argument using the coefficients at an input-dependent precision, the full norm class, or additional generic-fiber data remains possible.
