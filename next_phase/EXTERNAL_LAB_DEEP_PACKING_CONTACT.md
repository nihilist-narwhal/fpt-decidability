# External experiment on two coupled quartic packing maps

**Research question.** Does a collision between the leading parts of two equations merely delay the first obstruction by an explicit amount, or does a new coupled obstruction survive after rescaling? A symbolic reduction or a counterexample to a specific reduction is the intended output. This is a narrow test of a candidate proof step for decidability of the named Laurent field.

## Prompt to run

Work over $O=\mathbb F_2[[t]]$ and $R_N=\mathbb F_2[t]/t^N$. For four integral coordinates put $P(U)=u_0^4+tu_1^4+t^2u_2^4+t^3u_3^4$. Use independent four-tuples $U,V$. Define
$$
 C=u_0v_0+t u_1v_1,\qquad D=u_0v_1+u_2v_2.
$$
Test the following pair with collision parameter $\ell\ge0$:
$$
 G_\ell(U,V)=\big(P(U)+t^2 C,\; P(V)+t^2(C+t^\ell D)\big).
$$
Use $D=0$ as the reference. After adding the first row to the second, its second output is $P(U+V)+t^{2+\ell}D$. Thus the reference and test agree modulo $t^{2+\ell}$ for every input. An observed difference before that precision is an implementation error.

A second control is an actual hole. In the $D=0$ reference, $(t^4,t^4)$ is missing modulo $t^5$ despite its zero parent being represented modulo $t^4$. Equality of the outputs forces $u_0=v_0\bmod t^2$. The low two zero target digits force $u_0,u_1,v_0,v_1\in tO$. At degree four in the first row, the sole packing contribution is the degree-one digit of $u_0$. The term $t^2u_0v_0$ contributes the same digit and cancels it. The term $t^3u_1v_1$ has order at least five.

This is already the relevant deep-scale problem. Before rescaling the map is $(P(U)+t^{6h}C,\ P(V)+t^{6h}(C+t^\ell D))$ for any $h\ge1$. For targets in $(t^{12h-4}O)^2$ and tests to depth at least $12h-4$, every possible witness has all coordinates in $t^{3h-1}O$. Indeed if the smallest coordinate value is $d\le3h-2$, some packing row has value at most $4d+3<6h+2d$ and at most $12h-5$. Dividing the domain by $t^{3h-1}$ and the target by $t^{12h-4}$ gives exactly $G_\ell$. Use this identity to avoid rerunning equivalent deep scales. It can also be checked on a small instance as a separate oracle.

1. Implement exact coefficient arithmetic. For small $N$, enumerate both image coordinates modulo $t^N$. Compare with an independent Boolean circuit or SAT encoding on overlapping cases. At higher depth use SAT on individual target prefixes. Hashing images and sampling witnesses cannot certify a missing target. The pure slots $u_3,v_3$ independently supply the digits in class $3\bmod4$ in the two outputs, so they can be eliminated.
2. For $\ell=0,1,2,4,8$ as resources permit, find the **smallest depth** where the attainable target prefixes differ from the $D=0$ reference. Report each direction of difference separately. Prove minimality only over depths checked exhaustively or by a symbolic argument. For the first actual difference retain the target pair, a witness on the successful side, and an independently checkable UNSAT certificate or exhaustive proof on the other side. If no difference occurs in your range, report the range.
3. At a differing target prefix inspect its immediate shallower prefix. Ask whether *any* witness to the parent has a Jacobian minor low enough for a Hensel lift to that child. A derivative rank computed at just one witness gives no conclusion about the others. Substitute residue classes and divide by their common powers of $t$ to identify the residual equations on the singular branches. The interesting finding is an identity relating these equations at different $\ell$, or two branches for which the same proposed invariant predicts opposite verified outcomes.
4. Stop when you have a proved family identity that accounts for the first difference, or a small reproducible counterexample to a stated prediction. If the run budget comes first, return the strongest verified depth, the exact unresolved claim, and your scripts. Do not treat a finite table as a proof of an all-depth recurrence.

Return a short Markdown report and reproducible code. Include conventions for ordering coefficients and target bits, solver versions, commands, and which results are exhaustive. A single rigorously explained input has higher priority than a large parameter sweep.
