# Persistence at every supercritical density

**Extension.** For every $d\ge1$ and $\lambda>0$, all the conclusions of [the active-mass proposition](active-fraction.md), [the infinite-volume theorem](invariant.md) and [the deterministic-density proposition](density.md) hold at every $\zeta>\zeta_c(d,\lambda)$. In particular the infimum of deterministic spatial densities supporting a stationary active law with finite second moment is $\zeta_c$ in every dimension.

The earlier arguments already treat the line and a high-density interval in each higher dimension independently of this extension. Here we give the general proof for $d\ge2$.

## Input and relation to earlier work

Use a side-$n$ torus of volume $V=n^d$. Remove one vertex $o$, killing walks that reach it. Write $D$ for the remaining graph and $S_D$ for the final number of particles after stabilizing one active per vertex of $D$. For any $\rho>\zeta_c$ there is $q>0$ such that

$$
\Pr(S_D\ge \rho V-1)\le e^{-qV}
\tag{9}
$$

for all large $n$. We use (9) for $\rho<1$.

This estimate and the idea of fixing the number of departures from $o$ come from [Denis Titov, PC-7383, issue 7501](https://github.com/OpenRSI-Foundation/physics-commons/issues/7501), [pinned proof §6, equation (6)](https://github.com/DTitovAI/physics-commons-research/blob/1541367d49c3bd91338dd6f4a73d19ab7499b9a1/pc-7383-first-avalanche/proof.md). The [input verification](wired.md) derives the estimate, with the related credits, without using the avalanche theorem in that submission. The difference needed here is that our history may be unfinished and the effective input at a site may be negative.

## Signed input on a killed graph

On a finite network with accessible killing, fix any integer vector $b$, allowing negative entries. A certificate is a vector $u\ge0$ of stack lengths with

$$
b_i+I_i(u)-D_i(u)=s_i(u)
$$

at each vertex, where $I_i$ counts internal arrivals, $D_i$ counts all outgoing jumps including kills, and $s_i$ is one exactly when the last consumed symbol at $i$ is a sleep attempt. For zero length set $s_i=0$. No order or legality is imposed on these prefixes.

**Lemma.** The probability of a certificate with $\sum s_i\ge k$ is at most the probability of retaining at least $k$ particles from the start with one active per site.

**Proof.** Put $w_i=\max(1-b_i,0)$ and $a=b+w$. Start with fresh stacks. First formally route $w_i$ units from each site $i$ to the sink. Follow each unit until it is killed, reading instructions in order and passing over sleeps. This instruction sampling is well defined even if the arithmetic count at some site is nonpositive. It ends almost surely because the walk is killed almost surely. The unused stacks are independent and fresh by sequential sampling. Each formal path subtracts one unit at its starting point and has zero net effect at every intermediate site.

Look for the certificate on these unused stacks. Concatenating the paths and the certificate gives lengths $v$ for initial counts $a$, with terminal counts $s_i(u)$. Every site with terminal count one has a last sleep symbol in this concatenation. This is a barrier for **ordinary legal** stabilization from $a$. At a first attempted overrun of $v_i$, all departures at $i$ in the concatenation have occurred and the incoming count is at most the prescribed one. For the site to be active its count must be one. Its last instruction was then sleep, taken with at least one particle and followed by no departure. It must have slept alone and received nothing since, a contradiction.

Thus legal stabilization from $a$ uses no more exits to the sink than the concatenation and retains at least $\sum s_i(u)$. Its retained count has the law from one active per site. Indeed, $a_i\ge1$ everywhere and one can first send all the surpluses $a_i-1$ to the sink legally with company, leaving one active everywhere and fresh stacks. The barrier applies to this legal order too. This proves the lemma.

## Back to an arbitrary prefix

Use the notation of [§B](active-fraction.md#b-a-certificate-for-low-activity). Fix $Y$ and the number $j$ of departures from $o$. Reveal only the jump destinations at $o$ and let $k_i(j)$ count visits to $i$ in the first $j$ such destinations. For $i\in D$ set

$$
b_i=\sigma_i-Y_i+k_i(j).
$$

For fixed choices these counts are independent of the stacks on $D$. The restriction of any corresponding prefix gives a certificate on $D$, with $\sum_{i\in D}s_i\ge N-\delta V-1$. Neither the earlier physical schedule nor its legality needs to survive the subtraction of $Y$.

Fix $\zeta_c<\rho<\zeta\le1$. For small enough $\delta$, $N-\delta V\ge\rho V$ for large $n$. The lemma and (9) give the probability bound $e^{-qV}$ at fixed $Y,j$. Thus the probability of any offending prefix of length at most $\lfloor e^{cV}\rfloor$ is at most

$$
\binom{V+\lfloor\delta V\rfloor}{\lfloor\delta V\rfloor}
(1+\lfloor e^{cV}\rfloor)e^{-qV}.
$$

Taking $g(\delta)+c<q$ with the entropy function in §B finishes the proof. Only the lower bound on $N/V$ enters, so the estimate is uniform over the small density neighbourhood needed for the Poisson start. The arguments of [the infinite-volume theorem](invariant.md) and [the density proposition](density.md) then apply unchanged.
