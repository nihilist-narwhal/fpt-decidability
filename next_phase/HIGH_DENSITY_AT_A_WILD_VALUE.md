# Exponentially small holes can retain the full two-block problem

Fix $p$, $O=\mathbb F_p[[t]]$ and normalized additive Haar measure. For any prescribed integer $H\ge1$, the following special problem still has the full two-block decision difficulty under the standing resolution input. A finite list of polynomial maps on compact boxes has one scalar target. On every sufficiently small valuation shell, its images together cover a proportion at least $1-p^{-Hk}$, where the shell of interest has valuation $pk$. The question is whether the images cover a whole neighborhood of zero. The other valuation classes can be covered entirely. The lower bound on the proportion is promised for affirmative and negative inputs alike.

Start from one integral polynomial $g:O^n\to O$. Its surjectivity has the required decision difficulty by the [scalar reduction](SURJECTIVITY_OF_ONE_INTEGRAL_POLYNOMIAL.md). Take the polynomial $P(e,s)$ and integer $\ell$ of that proof. If $0\ne e\in O$ has value $h$, the image $P(e,O^\ell)$ contains every $x$ with $v(x)<\ell h$ and contains none with $v(x)>\ell h$, including zero. Indeed the norm term has value at most $\ell h$ and no other term has its value class. In the inclusion proof, at residue class zero divide by $t^{\ell j}$ for $j=v(x)/\ell<h$; the norm term reduces to a separable $\ell$th power on residue units. For the other residue classes subtract the norm at first coordinate zero and use a single remaining power term. This works for every unit part of $e$.

Choose $L$ with $D=\ell L\ge H$, and an integer $M>p(1+D)$. Use the scalar maps
$$
 T_A=z^p\left(1+t A(z,w)^p+\sum_{i=2}^{p-1}t^i\eta_i^p\right)+z^M b,
 \qquad z\in tO,\quad w,\eta,b\text{ integral}.
$$
Include the following choices of $A$ on separate components:
$$
             P(z^L,s),\qquad z^D t g(w),\qquad
             z^D(c+t w)\quad(c\in\mathbb F_p^\times).
$$
With $g(O^n)=O$ these components attain every target of valuation $pk$, $k\ge1$, exactly with $b=0$. Indeed pack the target as $y=\sum_{i<p}t^i y_i^p$, take $z=y_0$ and set the free coordinates $\eta_i=y_i/y_0$. Write $\beta=y_1/y_0\in O$. If $v(\beta)<Dk$, use the first component. Otherwise $\beta/y_0^D$ is integral; its unit residue determines a last component, or its zero residue allows the component with $t g$. The same argument covers all $\beta$ with $v(\beta)\le Dk$ for any $g$. On the shell, conditional on $y_0$, $\beta$ is Haar-uniform on $O$ by digit packing. Hence at most a fraction $p^{-(Dk+1)}$ of the shell can be missed.

For the precise converse apply the [normal-coordinate elimination](WILD_HOLES_WITH_FULL_LIMITING_ANGULAR_IMAGE.md) with slack exponent $M$. The first angular slot must agree with $\beta$ modulo $t^{S(k)}O$, where
$$
                 S(k)=\lceil(Mk-1)/p\rceil-k .
$$
The other angular slots are free. Put $N(k)=S(k)-Dk-1$, which tends to infinity. For $N(k)\ge1$ and $v(\beta)\ge Dk+1$, the first and last components fail: the first has valuation at most $Dk$ after the normal coordinate is pinned, and the last ones have valuation exactly $Dk$. The remaining test is precisely
$$
              \frac{\beta}{t y_0^D}\in g(O^n)+t^{N(k)}O .
$$
Consequently the exact relative missing measure on that shell is
$$
  p^{-(Dk+1)}\left(1-\frac{|\operatorname{im}(g\bmod t^{N(k)})|}{p^{N(k)}}\right).
$$
Here the finite-ring image uses every input tuple modulo $t^{N(k)}$. Its inverse images in $O$ decrease to the compact set $g(O^n)$. If a value $a$ is omitted, all sufficiently close values are omitted, so the expression in parentheses tends to the strictly positive measure of $O\setminus g(O^n)$. Explicitly choose $y_0=t^k$, $\beta=t y_0^D a$ and the remaining slots zero. The targets with these coordinates are missed for every sufficiently large $k$.

To fill the other valuation classes add the fixed maps $t^r z^p(1+\sum_{i=1}^{p-1}t^i w_i^p)$ for $1\le r<p$. Their images have the prescribed valuation class on the punctured box and they cover it near zero. The zero target is attained. If desired add higher-order free slack $t^r z^M b$ to those maps as well, making each map smooth off $z=0$ without affecting either fact. Neighborhood coverage for these particular instances is equivalent to full coverage of the shells at valuation at least $p$, hence has a reverse two-block expression. As a promise for arbitrary instances and an externally prescribed speed, asymptotic density arbitrarily close to one cannot replace an exact test of coverage. The statement does not promise a single fixed bad instance with decay faster than every exponential.
