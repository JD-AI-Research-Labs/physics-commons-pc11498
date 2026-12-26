# Verification of the killed-graph estimate used in (9)

This appendix supplies the supporting argument for [the extension](all-dimensions.md). The bound is due to [Denis Titov, PC-7383](https://github.com/OpenRSI-Foundation/physics-commons/issues/7501), [proof §§2–6](https://github.com/DTitovAI/physics-commons-research/blob/1541367d49c3bd91338dd6f4a73d19ab7499b9a1/pc-7383-first-avalanche/proof.md). That submission credits Yitzchak Shmalo for the cube estimates, signed counting and amplification, as documented in the references to the pinned proof, and uses [Titov's single-edge comparison, PC-10344](https://github.com/OpenRSI-Foundation/physics-commons/issues/7470). We give details here because the upper bound is essential and the inputs are recent. We can omit the identification of the limiting mean from below.

## 1. Cutting edges

For a finite set $U$ with substochastic jump matrix $P$ and accessible killing from every vertex, let $\pi_U$ be the stabilized configuration from one active per vertex. Write $S_U$ for the total under this law. Use iid sleep attempts and jumps as in the main proof. Legal stabilization is finite almost surely by possible routing to the sink from any state. Legal order independence and advancing external arrivals follow from the stack rules in [Rolla §2](https://arxiv.org/pdf/1906.05037). A start with at least one active per vertex also gives $\pi_U$ by routing surpluses first.

We recall why restricting $P$ to the parts of a partition, killing each jump across parts, stochastically decreases $S_U$. Divert one directed edge, from $i$ to $j$, to the sink. For a fixed integer $r\ge1$ interpolate the laws of the stack at $i$ by keeping the original instructions before position $r$ and using the diverted law after it. At position $r$ fix a jump to $z$, with the sink $\partial$ also allowed. Write $F(z)$ for the probability of retaining at least a given threshold.

For each trial $z\in U$, use a legal order postponing $z$ whenever another active site exists. If the mark is reached, immediately after the marked departure and before its delivery, $z$ is empty or active. A successful sleep there earlier would have ended the run. Sending to $z$ and forcing that extra unit through its next jump, skipping sleep attempts, leaves the background at this intermediate stage unchanged until delivery of the forced jump. This move can be included in an upper bound on the legal number of exits by the same last-symbol barrier as in [the signed-input lemma](all-dimensions.md#signed-input-on-a-killed-graph). In particular, skipping a successful sleep of a lone extra particle causes no problem, since the forced move leaves the site empty in that case.

The destination of the forced jump has the diverted row $Q(z,\cdot)$, including killing. After this jump the unused stack suffixes are fresh. This also applies if $z=i$, since the marked position has been consumed. Comparing with the same schedule up to the mark for each possible destination gives $F(z)\ge\sum_w Q(z,w)F(w)$. Histories never reaching the mark are identical for this comparison. With $F(\partial)$ fixed, iteration to absorption gives $F(z)\ge F(\partial)$. Restoring the original law at position $r$ therefore increases the upper tail. Iterate over $r$ and use almost sure finiteness of the original stabilization. Repeating for the finitely many cut edges proves the assertion. The totals on the separated parts are independent.

## 2. A determinant bound on blocks

Put $\Delta_J=\det(I-P_{JJ})$, with empty determinant one. This is the chance that one independent arrow from each vertex of $J$ contains no directed cycle in $J$, by inclusion-exclusion over disjoint directed cycles. A killed arrow has its endpoint at the sink. Let $I(v)$ count internal arrivals from $v_i$ arrows at each site. For any signed integer vector $b$,

$$
\sum_{v\ge0}\Pr(v=b+I(v))\le1/\Delta_U . \tag{10}
$$

To see this, as long as any coordinate of $b$ is positive, send a unit from it using the next arrow, decreasing the source there and increasing the source at the destination if internal. This must use an arrow included in every solution. Removing it gives a bijection with solutions for the updated source and remaining stacks. The procedure stops almost surely, by absorption or cancellation of the finite positive mass. With only nonpositive sources remaining the sum of the equations forces zero source or no solutions. With initially nonnegative sources the expected number of solutions therefore equals its value $H$ at zero.

For initial source one everywhere the routing to absorption gives exactly one solution whose last arrows are acyclic. In a routing the last sends must occur later along each internal last arrow. Any different solution extends the routing by a nonempty collection of balanced prefixes. Every arrow in these prefixes stays within their nonempty support by summation and balance, hence their last arrows contain a cycle. Conversely, prescribe one acyclic last arrow per vertex. Deleting these last arrows leaves the equation with nonnegative source given by their internal arrivals. Summing over the remaining fixed prefix lengths factors off the last-arrow probabilities by independence and gives $1=\Delta_U H$. This proves (10).

Partition $U$ into blocks. Replay each block with its cross-block arrivals moved to the start, killing outgoing cross-block arrows. For each proposed vector of imports first route all excess over one particle per vertex within blocks, always with company, then stabilize what remains. Fix a deterministic legal rule for each phase. Call a block covered when every vertex emitted a jump in the first phase. For a prescribed family $\mathcal B$ of blocks write $D'$ for the vertices in other blocks. For any event $E$ on the final configurations of the prescribed blocks,

$$
\Pr(\text{all prescribed blocks covered and } E)
\le 2^{|D'|}\frac{\prod_{B\in\mathcal B}\Delta_B}{\Delta_U}
\left(\bigotimes_{B\in\mathcal B}\pi_B\right)(E).
\tag{11}
$$

The probability on the left is for an arbitrary fixed all-active input $b$ and uses the actual imports. In stationarity take two initial particles everywhere. This ensures coverage for every import vector.

Here is the counting behind (11). Sum over the possible guessed imports $k$, retaining agreement with exports. For each fixed guess write $T$ for occupancy after the routing, $v$ for first-phase jump counts and $h$ for cross-block arrivals from the second phase. The first phase uses only jump arrows, ignoring all intervening sleeps. Because each block starts its second phase at a stopping time in its stacks, the second-phase outcomes at fixed guess have fresh product law given $T$. Covered blocks have $T_i=1$ throughout. Conservation gives

$$
k=I_{\rm cross}(v)+h,\qquad v=b-T+h+I(v).
$$

Thus given first-phase arrows, lengths and $h$, there is at most one consistent guess. For fixed $T,h$, the last first-phase arrows in each covered block are acyclic inside it. Any later arrival within that block would force another departure since the sender retained one. Delete these last arrows from all covered vertices. The remaining balance has source $b-T+h-\mathbf1_{U\setminus D'}$ plus the internal arrivals of the deleted arrows. At fixed lengths the probabilities factor. Dropping all other restrictions and using (10) gives at most $\prod_{B\in\mathcal B}\Delta_B/\Delta_U$ for the first-phase sum. Now sum the fresh second-phase law over $h$ and the other outcomes, then sum over at most $2^{|D'|}$ choices of $T$. This proves (11) without treating actual imports as independent of the stacks.

## 3. Mean of a wired cube

Take $U=Q_s$ a side-$s$ lattice cube with ordinary killing at exit. Set $\beta=\sup_s \mathbb E S_{Q_s}/s^d$. For every $b<\beta$, tiling by a fixed cube of mean fraction above $b$ and using §1 gives

$$
\Pr(S_{Q_s}<b s^d)\le e^{-c_b s^d}
$$

for large $s$. Indeed the retained counts of the tiles are bounded independent variables and the uncovered volume fraction tends to zero. Since expected fractions are at most $\beta$, this lower tail implies convergence in probability of $S_{Q_s}/s^d$ to $\beta$.

We show $\beta\le\zeta_c$. Suppose $\zeta_c<p<p'<b<\beta$. In a large cube consisting of $k$ whole side-$l$ blocks, put independent Poisson active counts of mean $p$. With probability tending to one the total mass is at most $p'kl^d$. For each fixed $l$ the fraction of uncovered blocks in the sense of §2 tends to zero in probability as the host cube grows.

For the latter assertion, fix a block and all its stacks and initial data. Almost surely there are only finitely many import vectors for which its first phase fails to cover. Indeed, along a sequence of unbounded import totals at least one vertex would send arbitrarily many jumps in the first phase along a subsequence. Each neighbouring vertex inside the block would then receive arbitrarily many by the strong law on that stack and would also have to send arbitrarily many. Connectivity gives coverage along the subsequence. The finitely many bad guesses have finite total replay lengths almost surely, since the almost sure finiteness for fixed guesses holds simultaneously for the countable set of guesses. A jump count in the block above the maximum of these lengths therefore ensures coverage. In growing killed cubes about a given vertex the jump count there tends to infinity almost surely by supercriticality and [Rolla, Theorems 2.7 and 2.13](https://arxiv.org/pdf/1906.05037). This also follows for jump counts from divergence of instruction counts since each stack almost surely contains infinitely many jumps. Use monotonicity in the domain to bound failure at interior blocks by failure of this test in a translated surrounding cube of large fixed radius. Its probability can be made arbitrarily small. The fraction near the host boundary vanishes, proving the assertion by averaging.

Fix $\eta>0$ small enough that $\omega=1-\eta-p'/b>0$. If all but at most $\eta k$ blocks are covered and the total mass is at most $p'kl^d$, at least $\omega k$ covered blocks retain fewer than $b l^d$ particles each. For any prescribed family of at least $(1-\eta)k$ blocks the corresponding independent lower-tail event costs at most $2^k e^{-c_b\omega kl^d}$. Apply (11) conditionally on the initial counts and sum over at most $2^k$ choices of family.

For clarity, the logarithm of the factor in (11) divided by $kl^d$ is at most $C_d\eta+o_l(1)+o_{k\to\infty}(1)$. Indeed,

$$
s^{-d}\log\Delta_{Q_s}\longrightarrow
-\sum_{j\ge1}\Pr_0(Z_j=0)/j
$$

for free simple walk $Z$. Expand the logarithm as a trace series, use the vanishing boundary fraction for each fixed $j$, and dominate by the summable free-return bound divided by $j$. The free point bound $C_d j^{-d/2}$ follows by Fourier inversion. The absolute symbol $|d^{-1}\sum_m\cos\theta_m|$ has only two maxima on the frequency torus, each with quadratic decrease. Choose $\eta$ small, then $l$ large and fixed, then $k\to\infty$. The union bound tends to zero, contradicting the preceding high probability. This proves $\beta\le\zeta_c$.

## 4. Exponential upper tail in a cube

Fix $0<e<1$ and let $\theta=e/10$. Tile the large cube $U=Q_s$ by complete side-$(l+1)$ tiles, leaving the remainder aside. In each tile take the lower side-$l$ cell with an inner core trimmed by $w=\lfloor\gamma l\rfloor$ on each face. Let $C$ be the union of cores, $W$ the union of removed collars and $\Gamma$ everything outside the cells. Take $\gamma>0$ small, then $l$ large, then $s$ large so $|W|+|\Gamma|\le2\theta |U|$.

Trace the walk on $E=C\cup\Gamma$ by skipping the collars. Its transition matrix on $E$ is

$$
Q=P_{EE}+P_{EW}(I-P_{WW})^{-1}P_{WE}.
$$

Let $Z$ be the retained total from one active per vertex for this trace. We use

$$
Z\le_{\rm st} S_U\le_{\rm st} Z+|W|.
$$

Indeed, one may replace each run of sleeps before a jump by its indicator $\xi_j$ for the $j$-th jump. With $i\ge1$ total particles supplied at an initially active or empty site, stabilization there sends $i-\xi_i$ jumps, and zero input sends zero jumps. This response is nondecreasing. To see the formula, move all arrivals to the start. All but the last particle depart with company and the next sleep bit decides the final one. Iterating local responses from zero jump counts gives the least solution, since one can perform the iterations by processing pending arrivals in rounds with outgoing jumps delivered next round. As each arrow sequence has nondecreasing exit count in its prefix length, setting all collar bits to zero can only increase exits, and setting them all to one can only decrease exits. In the first case move the original collar particles to $E$ or out and route surpluses on $E$ with company. In the second case each collar site always retains one after local processing and routes excess through. Traced walks use fresh independent arrows by sequential sampling in both cases. This proves the two comparisons. On a single isolated cell the same lower comparison says that the total $Y$ for the traced core is stochastically bounded above by $S_{Q_l}$. That core kernel is the restriction of $Q$ since any escape from the cell meets the grid or is killed.

Apply (11) for $Q$ in stationarity to the family of all cores and $\Gamma$ as a single additional block. The determinant ratio, by Schur complements and separation of the cells, is

$$
\frac{\Delta_{\Gamma\cup W}\Delta_{C\cup W}}{\Delta_U\Delta_W}.
$$

Its logarithm is at most $C_d|U|w^{-d}$. In the trace expansion only closed walks meeting both $C$ and $\Gamma$ contribute. They reach displacement at least $w/2$ from their starting point. Among free walks of length $2j$ the probability of such a displacement together with return is at most $C j^{-d/2}e^{-c w^2/j}$. For a displacement in the first half, combine the bounded-increment maximal inequality on that half with the free point bound on the other half. Reverse the path for the second half. Odd returns vanish. Summation with weight $1/(2j)$ gives the bound.

Write $k$ for the number of tiles. The logarithmic cost is thus at most $C_{d,\gamma}k$ for large $l,s$. By §3, $p_l=\Pr(Y>(\zeta_c+\theta)l^d)$ tends to zero. If fewer than $\theta k$ core totals exceed that threshold, even including the grid and the collar allowance gives at most $(\zeta_c+4\theta)|U|$. Hence

$$
\Pr(S_U>(\zeta_c+e)|U|)\le e^{C_{d,\gamma}k}2^k p_l^{\theta k}
\le e^{-c_e |U|}.
$$

For the last step choose $l$ sufficiently large but fixed before $s$ grows.

## 5. Removing one vertex of the torus

Translate $o$ to zero. The set $B=\{1,\ldots,n-1\}^d$ inside $D$ has the ordinary killed-cube kernel when restricted to $B$, and $r=|D\setminus B|=O_d(n^{d-1})$. Apply (11) with the block $B$ and all remaining sites as singletons, in stationarity. Its ratio $\Delta_B/\Delta_D$ has logarithm $O_d(r\log V)$. Indeed $I-P_{DD}$ has smallest eigenvalue at least $c_d V^{-2}$. Extend a test function by zero at $o$ and bound its value at each vertex by summing differences on a path of length at most $V$ to $o$, then apply Cauchy–Schwarz and sum. Minimizing this Dirichlet form over coordinates in $B$ gives the same lower bound for the $r$-dimensional Schur complement of determinant $\Delta_D/\Delta_B$.

The $r$ sites outside $B$ retain at most $r$ particles. For large $n$, $\rho V-1-r\ge(\zeta_c+(\rho-\zeta_c)/2)|B|$. Taking a strictly smaller positive error in §4 and absorbing the subexponential determinant cost proves (9).
