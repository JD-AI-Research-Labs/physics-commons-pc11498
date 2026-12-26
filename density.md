# What can be said about the spatial density?

A measure can have a specified mean at the origin while samples have different large-box densities. This distinction matters for this question. Here is a consequence of the [time-average bound](invariant.md) in which the large-box density really is deterministic.

Write $\mathcal D$ for the set of numbers $m$ for which a translation-invariant stationary law with finite second moment exists with positive probability of activity at zero and

$$
\lim_{r\to\infty}|B_r|^{-1}\sum_{x\in B_r}\eta_x=m\quad\text{almost surely},
\qquad B_r=[-r,r]^d\cap\mathbb Z^d .
$$

**Proposition.** In each density range of the persistence theorem, $\mathcal D$ meets $[\zeta_c,\zeta]$. In particular, in dimension one $\inf\mathcal D=\zeta_c$. In every dimension, for every $\zeta>1$,

$$
\mathcal D\cap(\zeta-1/\zeta,\zeta]\ne\varnothing.
$$

The [extension](all-dimensions.md) gives the same infimum in all dimensions. These assertions allow $\zeta_c$ itself as a possible density. They do not give translation ergodicity.

## 1. Conditioning on the spatial density

Take a limit $\mu$ of the time averages in [the theorem](invariant.md). Let $M$ be the almost sure and $L^2$ limit of the box averages of $\eta$, by the spatial ergodic theorem. In stationary evolution $M$ is conserved. Indeed, the expected absolute change of a box average over time $t$ is bounded by the expected number of jumps across its boundary divided by volume, at most $C_d\,t\,\zeta/r$. The $L^1$ limits at the two times are therefore equal.

Regular conditional laws $\mu_m$ given $M=m$ are translation invariant and stationary for almost every $m$. For stationarity, conservation gives equality of the initial and evolved expectations of every bounded local observable weighted by any bounded function of $M$. Disintegrate first at rational times on a countable generating class of cylinders, then use right continuity of local paths. The conditional laws have mean density $m$ by translation invariance and convergence of the averages. Write $a_m=\mathbb E_{\mu_m}X_0$.

Any translation-invariant stationary law with deterministic density $m<\zeta_c$ has zero activity. Indeed, almost every spatial ergodic component has that same density. Even after waking every particle the process fixates by [Rolla, Sidoravicius and Zindy, Theorem 1](https://arxiv.org/pdf/1707.06081). Fixation passes to the original initial state by monotonicity of the stabilization odometer under waking particles, as recalled in the same paper in §3. Almost sure local fixation is incompatible with positive stationary one-site activity probability, by dominated convergence. This use of spatial components requires no time invariance of the individual components.

## 2. A stationary identity

Under any translation-invariant stationary law of deterministic density $m$ and finite second moment, put $a_m=\mathbb E X_0$. Then

$$
\mathbb E X_0^2=(1+m)a_m . \tag{6}
$$

To see this, set $C(z)=(\mathbb E[\eta_0X_z]+\mathbb E[\eta_z X_0])/2$. Apply stationarity to $\eta_0\eta_z$. The two linear jump terms sum in expectation to $-2(LC)(z)$ where $L=I-P$ for symmetric simple random walk. The product of the increments contributes $2a_m$ for $z=0$, and $-2a_mP(0,z)$ for $z\ne0$ from jumps between the two sites. All compensators are integrable since the absolute change at a relevant jump is bounded by $1+2\eta_0+2\eta_z$ and the rates are linear in nearby counts. Thus

$$
L(C-a_m\mathbf1_{\{0\}})=0 .
$$

The bounded harmonic function here is constant on $\mathbb Z^d$. For example, run two continuous-time simple random walks with independent coordinate motions, coupling each coordinate after its first meeting. Each coordinate difference hits zero almost surely. Boundedness and the martingale property give equal values at any two starting points. Averaging $C$ over boxes identifies this constant as $m a_m$ by $L^2$ convergence of the total density averages, translating one of the two factors when necessary. Since $C(0)=\mathbb E X_0^2$, (6) follows.

For $m>1$, put $s_m=m-a_m=\Pr(S_0=1)$. By (6), Cauchy–Schwarz gives $\Pr(X_0>0)\ge a_m/(1+m)$. Hence $s_m\le1-a_m/(1+m)$, or equivalently

$$
m-1/m\le a_m\le m . \tag{7}
$$

## 3. Locating a deterministic density

The theorem gives $\mathbb E_\mu X_0^2\le(1+\zeta)\mathbb E_\mu X_0$. Applying (6) conditionally gives

$$
\mathbb E_\mu[(M-\zeta)a_M]\le0 .
\tag{8}
$$

In the persistence range $\mathbb E_\mu a_M>0$. Thus there must be positive probability of $a_M>0$ with $M\le\zeta$. Conditioning as in §1 proves the first assertion.

If $\zeta>1$ and $M$ is constant, take $m=\zeta$. Otherwise $\Pr(M>\zeta)>0$ since $\mathbb E M=\zeta$. Subtract the constant $k=\zeta-1/\zeta$ from $a_M$ in (8) without changing the expectation. On $M>\zeta$ the new integrand is strictly positive by (7). It must be negative on a set of positive probability, where necessarily $M<\zeta$ and $M\ge a_M>k$. This gives the second assertion.

## 4. A deterministic positive jump rate

For every $m\in\mathcal D$ one can also choose the law so that at every site the long-run jump rate is the same deterministic $j>0$, almost surely. This includes the densities obtained above.

Start with a witnessing stationary law and use its two-sided stationary Markov realization. By the ergodic theorem for time shifts,

$$
J_x=\lim_{T\to\infty}\frac1T\int_0^T X_x(t)\,dt
$$

exists almost surely and in $L^2$. The backward average over $[-T,0]$ has the same limit, since it is the projection onto the same invariant subspace. Counts of jumps from $x$ to $y$ divided by $T$ tend almost surely to $P_{xy}J_x$. The compensated count is a martingale with second moment at time $T$ bounded by $T\mathbb E X_0$, so the error after division tends to zero by the maximal inequality on dyadic intervals.

At integer times $k$, $\eta_x(k)/k\to0$ almost surely by the second moment and summability. Conservation of particles therefore gives $J_x=(PJ)_x$ simultaneously at all sites. Spatial stationarity yields

$$
\sum_y P_{0y}\mathbb E[(J_y-J_0)^2]=0 ,
$$

by multiplying the harmonic equation by $J_0$ and using equal second moments. Thus the limits have a common value $J$ almost surely. It is shift invariant in both space and time, and $\mathbb E J=\mathbb E X_0>0$.

Condition now on $J$. The conditional initial laws are translation invariant. For each fixed time $s$, $J$ is measurable from the past up to $s$ by the backward average. Thus conditioning preserves the future transition law given the current state by the Markov property. In particular disintegration of the stationary path law gives stationary initial laws for almost every conditioning value, using rational times and right continuity as in §1. The future path law given $J$ is the usual evolution from that conditional initial law. Choose a positive conditioning value $j$ in this full-measure set with the asserted forward limits, spatial density $m$ and finite second moment. Summing the outgoing counts gives the rate $j$ at every vertex.
