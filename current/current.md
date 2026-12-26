# Comparing accumulated activity by shifting instruction counts

Consider the symmetric nearest-neighbour model of [the main result](../README.md) at a fixed $\lambda>0$. Count all toppling attempts, including ineffective sleep attempts. Write $U_x(t)$ for their number through time $t$ at $x$ and $N_x(t)$ for the number of actual jumps from $x$.

**Comparison.** Start two systems with translation-invariant laws having finite means and deterministic spatial densities $m<M$. The lower-density initial state may contain sleepers. All particles of the higher-density initial state must be active. There is a coupling with almost surely finite random integers $R_x$ such that simultaneously for all $x,t$,

$$
U_x^{\rm low}(t)\le R_x+U_x^{\rm high}(t),\qquad
N_x^{\rm low}(t)\le R_x+N_x^{\rm high}(t). \tag{15}
$$

The offsets need not be integrable. The result gives no pointwise ordering of instantaneous particle counts.

## 1. Embedding the initial counts

This step uses the embedding from [Rolla, Sidoravicius and Zindy, §3](https://arxiv.org/pdf/1707.06081#page=6). We include the details to separate the initial construction from the subsequent physical-time coupling.

Draw the two starting configurations independently and draw iid instruction stacks independently of them. Write $\sigma,\xi$ for their respective total counts. Use $\xi_x$ as a capacity. Begin with the field $\sigma$ and perform the following arithmetic procedure, ignoring sleep status. In each parallel round, each site above capacity reads one more symbol. If the symbol is a jump, transfer one unit along it, and if it is sleep, do nothing. Deliver all jumps at the end of the round.

If a site reads infinitely many symbols then so does each neighbour almost surely. Indeed it sends infinitely many units to each, and a neighbour that stopped reading could not keep its count below capacity. Thus if this occurs at any site it occurs everywhere, up to a null event. Let $F$ denote this translation-invariant event. If $F$ had positive probability, the conditional starting means given $F$ would still be $m,M$ by spatial invariance and deterministic spatial densities. The box averages converge in $L^1$, for example by truncating the single-site variables and using the ergodic theorem. Every round preserves the first conditional mean by translation invariance and the transfer rule. But on $F$ the liminf at each site is at least its capacity, since after the first time above capacity its count can never fall below capacity. Conditional Fatou would give $m\ge M$.

Consequently only finitely many instructions $R_x$ are read at every site. The locally final counts are at most the capacities. Writing $I_x(R),D_x(R)$ for the incoming and outgoing jumps in these prefixes, we have

$$
\sigma_x+I_x(R)-D_x(R)\le\xi_x . \tag{16}
$$

The unused tails have iid law independent of the two initial fields. This holds after each finite number of rounds by deferred sampling. For any finite family of sites the tail beginnings eventually stop changing, so the independence statement passes to the limit by bounded convergence on cylinder events.

## 2. Coupling the physical clocks

Return to the original initial states. Give the lower system the original stacks from their beginnings, and give the higher system their suffixes after $R$. Give both systems common independent clocks at every site, one per positive rank, each of rate $1+\lambda$. A clock of rank $j$ reads the next instruction in each system with at least $j$ active particles there. The clocks are independent of all the stack data. Each marginal therefore has the prescribed law.

First kill jumps leaving a finite box in both systems. Inequality (16) still holds with only internal arrivals, since deleting arrivals from outside can only reduce the left side. Suppose the first inequality of (15) is about to be violated at $x$. Just before that clock ring the two counters there must agree after the shift. Departures from $x$ in the lower system then equal the prefix departures plus those of the higher system. Lower arrivals into $x$ are at most the prefix arrivals plus the higher arrivals since the counter bounds still hold at all neighbours. Thus the current lower total at $x$ is at most the higher total.

If the higher site has active particles, any rank usable below is also usable above. If it is empty, both totals are zero. The only other case is one sleeper above. The upper start was all active, so its last instruction there must have been sleep. The last lower instruction is the same symbol by equality of the shifted counters. The lower total is at most one. After the last sleep attempt there was no departure, so the lower particle must have slept alone and received no subsequent arrival. In every case a violating ring is impossible.

The second inequality follows by counting jump symbols in the two prefixes. To pass to the lattice, we use [the local clock estimate](../invariant.md#1-local-continuity-in-finite-time) for the marginal laws. We take a subsequential limit of the **joint laws** of the box couplings. This avoids comparing boxes whose stacks might have already been read to different positions.

For each marginal separately one can use common marked clocks in all boxes, drawing independent marks with the instruction distribution at every ring, without fixing stacks. This gives the same marginal law including the attempt counts. Matched ranks now always have the same mark. A common sleep attempt can only increase discrepancy if the states differ and one site has a lone active particle, so its contribution is bounded by $2\lambda$ times the state discrepancy. Unmatched ranks add at most three units of discrepancy per affected site, at rate $(1+\lambda)$ times the active-count difference. The bound of the cited argument follows with adjusted constants. Equal local paths on a time interval under these clocks also have equal attempt and departure counts there, since ranks and marks coincide. Hence each marginal converges on finite sets of sites and rational times. Keeping the original joint laws of the box couplings and the fixed law of $R$, extract a subsequential joint limit on the countable product of these coordinates. Tightness follows from the individual coordinate laws. The inequalities pass to the limit, and right continuity of each marginal extends them to all times.

## 3. Consequences for mean currents

For the all-active Poisson start of density $\rho$, define

$$
a_T(\rho)=\frac1T\int_0^T\mathbb E_\rho X_0(t)\,dt .
$$

Then for $m<M$,

$$
\limsup_{T\to\infty}\bigl[a_T(m)-a_T(M)\bigr]\le0 .
\tag{17}
$$

In particular both the upper and lower limiting mean currents are nondecreasing. More generally, if $\nu$ is any translation-invariant stationary law with deterministic spatial density $m$ and finite second moment, then

$$
\mathbb E_\nu X_0\le\liminf_{T\to\infty}a_T(M)
\qquad (M>m). \tag{18}
$$

Indeed $N_0(T)$ has compensator $\int_0^T X_0(t)\,dt$, so its expectation divided by $T$ gives the corresponding mean current. For either lower law in these claims, $N_0(T)/T$ has bounded second moment as $T\to\infty$. Jensen bounds the normalized compensator's second moment by the time average of $\mathbb E X_0^2$, bounded by [equation (4)](../invariant.md) in the Poisson case and by stationarity in the other case. The compensated count has second moment equal to the expected compensator, at most $mT$. By (15) the positive part of the normalized difference tends to zero almost surely. It is uniformly integrable by the lower-system bound. Taking expectations proves (17) and (18).

The restriction on the higher start matters. At equality of shifted counts a particle that was asleep from the outset need have no last sleep symbol. In fact a fully sleeping configuration of density one would give zero current forever, while Poisson starts strictly below one and above $\zeta_c$ have positive mean current. Thus the comparison with an arbitrary higher initial state is false. Whether a suitable comparison holds between two active stationary laws remains a separate question.

## 4. Positive lower jump frequency almost surely

**Corollary.** For every finite $M>\zeta_c$ there is $j=j(d,\lambda,M)>0$ such that, under **any** translation-invariant all-active start of finite mean and deterministic spatial density $M$, almost surely

$$
\liminf_{t\to\infty}\frac{N_x(t)}t\ \ge j
\qquad\text{for every }x\in\mathbb Z^d .
\tag{19}
$$

Choose a density strictly between $\zeta_c$ and $M$ as input to [the deterministic-density proposition](../density.md) and its [extension](../all-dimensions.md). They give a stationary law of deterministic spatial density $m<M$ with positive activity. By [§4 of the density argument](../density.md#4-a-deterministic-positive-jump-rate), the law at this $m$ can be chosen with an almost sure common deterministic jump frequency $j>0$. Use it as the lower system in (15). The finite offsets divided by $t$ vanish simultaneously at every site. This proves (19), with the same $j$ for all the indicated higher laws.

This assertion strengthens nonfixation to a pathwise lower bound linear in elapsed time for the cumulative number of jumps. It does not assert existence of a limiting speed from arbitrary initial laws.
