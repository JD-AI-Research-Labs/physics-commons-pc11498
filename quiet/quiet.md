# Inactive parts of the time averages have at most critical density

Continue with the all-active Poisson start of mean $\zeta>\zeta_c$ in [the stationary-limit theorem](../invariant.md). Write $M$ for the almost sure spatial density under a subsequential limit $\mu$ of the time averages. We show

$$
\mu\bigl(M>\zeta_c,\ X_x=0\ \text{for all }x\bigr)=0 .
\tag{12}
$$

This concerns the particular time averages. Arbitrarily dense absorbing laws up to density one are possible if one starts with all particles asleep.

**Consequence.** In every dimension and for every $\zeta>\zeta_c$, [the set $\mathcal D$ of deterministic active densities](../density.md) meets both $[\zeta_c,\zeta]$ and $[\zeta,\infty)$. Moreover, there exists a stationary translation-invariant law of mean $\zeta$ for which activity has positive long-run rate at every site almost surely. It can be taken to be a mixture of at most two laws of deterministic spatial density and deterministic positive long-run rate. This leaves the question of translation ergodicity open.

Indeed the lower interval follows from (8) and the upper interval from (12) and $\mathbb E_\mu M=\zeta$, by conditioning on $M$. Use [§4 of the density argument](../density.md#4-a-deterministic-positive-jump-rate) for the two laws and interpolate their means if necessary.

## 1. A fixed region and its last updates

Use the physical-time stack construction in [§B](../active-fraction.md#b-a-certificate-for-low-activity), including ineffective sleep attempts. Let $U_x(t)$ count instructions used at $x$ through time $t$. For each fixed integer $m\ge1$,

$$
\Pr(U_0(t)<m)\longrightarrow0 .
\tag{13}
$$

This follows by supercriticality and the stack fixation criterion in [Rolla §2](https://arxiv.org/pdf/1906.05037). Infinitely many instructions at one vertex force infinitely many arrivals and updates at every neighbour, and the zero-one criterion gives activity. The null attempts do not change the law of the configurations.

Fix $b>\zeta_c$, with $b<1$. Partition the lattice into side-$l$ tiles on the grid $l\mathbb Z^d$. At time $t$ mark every vertex of a tile whose total mass exceeds $b l^d$. Write $H_t$ for the set of marked vertices. We want to exclude an appreciable fraction of these marks deep in regions with no active particles.

Let $B$ be an axis-aligned lattice box with side lengths between $L$ and $L+2$, volume $V$. Fix an external vertex $y$ with a nearest neighbour in $B$. For $0<\alpha<1$ we will choose $l$ arbitrarily large, then $m$ and $\nu>0$ fixed. Consider the event $F_t(B,y)$ that

- every site of $B$ is inactive and $X_y(t)>0$,
- $|H_t\cap B|\ge\alpha V$,
- at most $\nu V$ sites of $B$ have $U_i(t)<m$.

For all sufficiently large $L$, uniformly in the position of $B$, $y$ and $T\ge1$, we will prove

$$
\frac1T\int_0^T\Pr(F_t(B,y))\,dt\le C e^{-c V}.
\tag{14}
$$

To analyze a time $t$ with this event, if some site has used fewer than $m$ instructions take start time $s=0$ and choose such a site $o$. Otherwise look at the $m$-th most recent instruction at each vertex of $B$ and take $s$ to be the earliest of these times, at a site $o$. Use the state immediately after that instruction. Almost surely local instructions do not tie.

During $(s,t]$, $o$ used fewer than $m$ instructions. Apart from $o$ and at most $\nu V$ other vertices, everyone in $B$ used at least $m$. If $s>0$ every vertex other than $o$ used at least $m$. If $s=0$ all initial particles were active.

We will bound the probability and duration of this behavior for each candidate start separately. For a fixed $o$, time zero and each successive instruction time at $o$ are stopping times. The special start chosen from the past of $t$ need not be a stopping time. We never condition on its being the chosen start.

## 2. A block test with fresh stacks

Here and below the upper tail and block comparison are the estimates verified in [the killed-network appendix](../wired.md), with the prior work credited there. Fix $o$, a candidate start $s$ and its observed history. Future instruction stacks are fresh. Write $D=B\setminus\{o\}$ and kill jumps out of $D$ in the following replay.

Suppose a terminal time as in §1 occurs with at most $K$ entries from outside $B$ since $s$. Supply to $D$ the initial totals there, plus all entries from outside $B$ into $D$, plus all jumps from $o$ into $D$ during the segment. Regard these as active inputs at the start. Then legal stabilization in $D$ reproduces the terminal configuration on $D$ and its instruction counts in the segment. In fact if $s>0$ each initially sleeping site in $D$ had to be woken before its first instruction. Starting it active and postponing its first update to that same place in the sequence has no effect after that arrival. For $s=0$ there is no such issue. Advancing external arrivals is allowed by local commutation. The terminal state is stable. For $K$ a fixed power of $L$, the possible import vectors number at most

$$
(1+K+m)^{O_d(L^{d-1}+1)}=\exp(o(V)),
$$

since only the inner boundary and neighbours of $o$ can receive them. We work at each fixed vector, without conditioning on realized imports.

There are $k=(1+o(1))V/l^d$ complete tiles in $D$, with $l$ fixed as $L\to\infty$. Other sites number $o(V)$. Marking $\alpha V$ sites in $B$ thus requires at least $\alpha k/2$ complete tiles above the threshold.

We will use the two phases in [the proof of (11)](../wired.md#2-a-determinant-bound-on-blocks) for these tiles. In each isolated tile consider every possible nonnegative active input vector. Let $W$ be the maximum total number of instructions used in stabilization over inputs for which the first phase fails to cover the tile, with empty maximum zero. For fixed $l$,

$$
W<\infty\quad\text{almost surely}.
$$

Indeed unbounded input totals would force unbounded first-phase jump counts somewhere along a subsequence, since every vertex ends that phase with at most one. Every internal neighbour would receive unboundedly many, by the strong law on the stack, so by connectivity every site would send jumps along that subsequence. There are thus only finitely many uncovered inputs, and stabilization is almost surely finite simultaneously for all the countably many inputs. The $W$ variables are independent across complete tiles.

Choose $0<\theta<\alpha/16$ small, with its size further specified below. Set $\nu=\theta/(2l^d)$ and take $m$ so large at fixed $l$ that the probability of at least $\theta k$ tiles with $W\ge m$ is exponentially small in $k$, using $2^k\Pr(W\ge m)^{\theta k}$. Outside this exceptional event all but $2\theta k$ complete tiles must be covered in the replay. Indeed a tile with $W<m$ and even one vertex with at least $m$ instructions cannot be uncovered. The exceptional $\nu V$ vertices affect at most $\theta k$ tiles for large $L$.

Apply (11) on $D$ prescribing at least $(1-2\theta)k$ covered tiles and requiring at least $\alpha k/4$ of these above threshold. Use singleton blocks outside the complete tiles. Under the product law this costs at most

$$
2^k\exp(-q_b l^d\alpha k/4)
$$

by the [volume-exponential upper tail](../wired.md#4-exponential-upper-tail-in-a-cube), for all large $l$. The additional factor from (11) is at most $\exp((C_d\theta+o_l(1)+o_{L\to\infty}(1))V)$. Indeed the log determinants per unit volume of both the tiles and $B$ converge to the same constant by the trace series in the appendix. The same proof works with sides differing by at most two. Deleting $o$ increases the determinant, as is also seen from the probability of no cycle. Unprescribed vertices contribute at most $(2\theta+o(1))V\log2$ to the log factor.

Sum over at most $2^k$ choices of covered tiles. Choosing $\theta$ sufficiently small in terms of $q_b\alpha$, then $l$ sufficiently large and finally $m$ as above leaves an exponential bound in $V$, since $l$ is fixed. Including the subexponential number of import choices gives the same kind of bound. Thus, for each candidate start, seeing any eligible terminal time with at most $K$ entries has conditional probability at most $C e^{-c V}$. The bound is uniform over the allowed starting data.

## 3. Paying for entries and for elapsed time

For simple random walk let $h(i)$ be the chance of hitting $o$ before leaving $B$, taking $h(o)=1$ and $h=0$ outside. There are constants depending only on dimension such that

$$
\min_{i\in B}h(i)\ge c_d L^{-p_d}.
$$

One verification uses the lazy killed walk on $B$, which has the same hitting probability. Its eigenvectors are products of the normalized one-dimensional Dirichlet sines. For side lengths $L_i$, the eigenvalues are $(1+d^{-1}\sum_i\cos(\pi j_i/(L_i+1)))/2$ for $1\le j_i\le L_i$. The positive principal eigenvector has minimum at least $c_d L^{-3d/2}$. The principal eigenvalue is $1-O_d(L^{-2})$ and the ratio of the second to the first is at most $1-c_d L^{-2}$. All eigenvalues are nonnegative. At time $\lceil A_d L^2\log L\rceil$ the principal term in every entry of the transition matrix power dominates twice the absolute remainder, by the spectral norm of that remainder, for a sufficiently large $A_d$. The principal term is bounded below by an inverse polynomial, and transition to $o$ implies hitting it.

Set $q(i)=1-h(i)/2$ and $\gamma=\min_B h/2$. In this section use $k(u)$ for the number of entries from outside $B$ during $(s,u]$ and $r(u)$ for the number of instructions at $o$ over that interval. Starting at the candidate time $s$, the process

$$
2^{-r(u)}(1-\gamma)^{-k(u)}
\prod_{i\in B}q(i)^{\eta_i(u)}
$$

is a nonnegative supermartingale starting at most one. For a departure from $i\in B\setminus\{o\}$, the expected multiplier is one by harmonicity with $q=1$ outside $B$. Each entry brings a factor at most $1-\gamma$. Departures from $o$ cost at most a factor two each. Sleep instructions do not move mass. These checks also give the supermartingale by stopping at bounded numbers of relevant instructions and using Fatou's lemma.

At any eligible terminal time with $k(u)\ge k$ the process is at least $2^{-m-V}(1-\gamma)^{-k}$ since every site of $B$ has at most one particle. The conditional probability of ever seeing such a time is therefore at most $2^{m+V}e^{-\gamma k}$. Take $K=\lceil L^{p_d+d+2}\rceil$. The sum of these bounds for $k>K$ is superexponentially small in $V$ for large $L$, with $m$ fixed.

For each integer $k\ge0$, integrate the indicator of eligible terminal states with exactly $k$ entries, keeping $y$ active. These tests are observable at the current time, with the candidate start and $o$ fixed. The expected integral is bounded by $2d$ times the probability of ever seeing such a state. Indeed, while the tests hold the jump rate from $y$ to a chosen neighbour in $B$ is at least $1/(2d)$. Count those jumps using the pre-jump tests. At most one can be counted at this $k$, since the entry count increases. The compensator formula gives the bound, first on bounded intervals and then by monotone convergence. The tests used here require the properties in §1 and the indicated instruction counts since $s$, without requiring that $s$ was selected retrospectively.

Sum over $k\le K$ using §2 and over larger $k$ using the product estimate. The conditional expected duration per candidate start is at most $C e^{-cV}$, reducing $c$ if necessary. The mean number of candidate starts through $T$ over all $o\in B$ is at most $V(1+(1+\lambda)\zeta T)$ by the conserved mean density. Summing the duration bounds at these stopping times proves (14).

## 4. Covering the inactive region

Use the maximum norm lattice cubes $Q_r(x)$ of radius $r$. Fix large $R$ and consider marked centres $x$ with $Q_R(x)$ inactive. At any fixed finite time $t$ there is almost surely activity somewhere. For instance, initially active particles with no clock rings by $t$ still occur with positive density in the particle-clock realization. Thus each centre has a largest inactive cube $Q_r(x)$ with finite $r\ge R$.

Enlarge this cube one face at a time toward $Q_{r+1}(x)$, stopping just before the first enlargement that would add an active site. The resulting box $B_x$ contains $Q_r(x)$, lies in $Q_{r+1}(x)$ and has an active nearest neighbour $y$ outside it. Its sides lie between $2r+1$ and $2r+3$, as required in §1.

Initially keep only centres with $r\le R'$ in a large finite observation cube. Process the centres in decreasing order of radius, picking a cube whenever its centre is outside all previously picked cubes. The picked cubes cover the centres and have multiplicity at most $2^d$. Indeed at any point in two of the cubes, if their centres lie in the same coordinate orthant relative to that point, the larger cube would have contained the other centre. Break ties at zero consistently. The enlarged boxes have multiplicity at most $3^d2^d$, by considering the lattice points within maximum distance one of any common point.

In a picked box with fewer than $\alpha |B_x|$ marks, charge that many centres at most. In a box with more than $\nu |B_x|$ vertices satisfying $U_i(t)<m$, the entire volume is at most $1/\nu$ times their number. All other picked boxes satisfy the event in (14) for some choice of active neighbour. Bound their combined volume by summing over **all** possible boxes and neighbours, using (14) averaged over time.

Take expectations, average over time, divide by the observation volume and let its side tend to infinity with $R'$ fixed, so the boundary correction vanishes. The grid for marks is fixed with period $l$. Translation invariance shows that at every vertex the probability of its tile being above threshold is the same. For the joint test with an inactive surrounding cube, the spatial average gives the mean over the $l^d$ offsets of the origin in its tile. Let $A_l$ denote the fraction of these offsets for which the corresponding tile at zero exceeds threshold. Let $I_R$ be the event of no activity anywhere in $Q_R(0)$. Sending $R'\to\infty$ by monotone convergence gives

$$
\int A_l\mathbf1_{I_R}\,d\bar\mu_T
\le C_d\alpha+
\frac{C_d}{\nu T}\int_0^T \Pr(U_0(t)<m)\,dt
+\sum_{r\ge R} C(1+r)^{2d}e^{-c r^d}.
$$

For the last term there are boundedly many enlarged box shapes per centre and radius, polynomially many neighbours and a volume factor of order $r^d$. All constants except $C_d$ may depend on the fixed choices $\alpha,l,m,b$.

Take the given time-average subsequence to infinity, using (13) and bounded local tests. Let $R\to\infty$. The result holds for every sufficiently large fixed $l$ at the chosen $\alpha,b$. As $l\to\infty$, the probability of $M>b$ with a tile average at most $b$ tends to zero, uniformly in the offset. Indeed the joint distribution with the translation-invariant $M$ does not depend on the offset, and the spatial ergodic theorem applies to side-$l$ cubes. Thus

$$
\mu(M>b,\ X_x=0\text{ for all }x)\le C_d\alpha .
$$

Send $\alpha\downarrow0$, then $b\downarrow\zeta_c$. In an inactive configuration $M\le1$. This proves (12).
