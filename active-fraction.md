# Active mass throughout a long run on a torus

## A. Statement

Let $V=n^d$ and run symmetric nearest-neighbour activated random walk on the side-$n$ torus. All $N=\lfloor\zeta V\rfloor$ particles start active. Fix $\lambda>0$. Take the initial counts $\sigma$ arbitrarily, independently of the instructions. Write $\eta_i$ for the current number at $i$, $X_i$ for the active count and $S_i=\eta_i-X_i$ for the sleeper indicator.

**Proposition.** The following ranges admit constants $\delta,b,c>0$ depending only on the parameters.

- In dimension one, take any $\zeta>\zeta_c(1,\lambda)$.
- In every dimension $d\ge2$ there is an $\epsilon(d,\lambda)>0$ such that one may take any $\zeta>1-\epsilon(d,\lambda)$.

For all large $n$, with probability at least $1-e^{-bV}$ over the instruction stacks, **every** legal prefix of length at most $\lfloor e^{cV}\rfloor$ satisfies

$$
\sum_i X_i\ \ge\ \delta V .
$$

The [extension](all-dimensions.md) proves the same statement for every supercritical density in higher dimensions. This counts particles. A second-moment argument gives a site probability bound in [the stationary limit](invariant.md). For $\zeta>1$ the result follows at once from $\sum_i S_i\le V$. In the proof below assume $\zeta\le1$.

## B. A certificate for low activity

Each site has an independent stack of iid symbols. A symbol is a sleep attempt with probability $p=\lambda/(1+\lambda)$ and otherwise a uniformly directed nearest-neighbour jump. A legal toppling reads the next symbol at a site with at least one active particle. Sleep attempts in a crowd consume a symbol and leave the site unchanged. In physical time, site $i$ reads symbols at rate $(1+\lambda)X_i$. This gives the prescribed rate-one jumps per active particle and rate-$\lambda$ sleep of a lone active particle.

For a prefix let $u_i$ be the number of symbols read at $i$ and $s_i$ the indicator that the last symbol read there was a sleep attempt, set to zero if $u_i=0$. Define

$$
Y_i=\eta_i-s_i .
$$

Then $0\le Y_i\le X_i$. Even a failed sleep left a particle behind and there has been no subsequent departure if $s_i=1$. At an inactive site, either there is a sleeper and the last symbol was a sleep, or there are no particles and $s_i=0$. Here the all-active start matters.

Thus any prefix with $\sum_i X_i\le\delta V$ gives a nonnegative integer vector $Y$ with $\sum_iY_i\le\delta V$. Set $\tau=\sigma-Y$. Its entries can be negative. If $D_i(u)$ and $I_i(u)$ count departures and arrivals in the stack prefixes, the necessary equations are

$$
\tau_i+I_i(u)-D_i(u)=s_i,\qquad
\sum_i s_i=N-\sum_iY_i . \tag{1}
$$

There are at most $\binom{V+\lfloor\delta V\rfloor}{\lfloor\delta V\rfloor}$ choices of $Y$. The upper exponential rate of this count is at most $g(\delta)=(1+\delta)\log(1+\delta)-\delta\log\delta$, which tends to zero with $\delta$. We work at **fixed** $Y$ before taking a union bound.

## C. Dimension one

We use [Hoffman, Johnson and Junge, *The Density Conjecture for Activated Random Walk*](https://arxiv.org/pdf/2406.01731), called HJJ below. Their Proposition 7.1 bounds the probability of reaching height $\rho m$ in $m$ layers from $(0,0)$ by $Ce^{-\gamma m}$ whenever $\rho>\rho_*(\lambda)$. Propositions 8.10 and 8.11, as summarized in §8.3.5, identify $\rho_*=\zeta_c(1,\lambda)$. Our application allows signed $\tau$ and incomplete legal histories. We give the map explicitly, following the recentering idea of HJJ §§3–4.

Label the cycle $0,\ldots,n-1$. Write $R_i,L_i$ for the right and left jump counts in the prefix at site $i$ and $f_i=R_i-L_{i+1}$ with cyclic indices. By (1),

$$
f_i=f_0+\sum_{j=1}^i(\tau_j-s_j),\qquad 1\le i\le n-1 .
$$

At each site $i=1,\ldots,n-1$, generate the stack in blocks. Block $h\ge0$ starts just after the $h$-th left jump, taking the beginning of the stack as block zero. It has $G_{i,h}$ right jumps followed by the next left jump. The counts $G$ are iid with $\Pr(G=k)=2^{-k-1}$ for $k\ge0$. Before each jump insert an independent run of sleep symbols of length $a$ with probability $(1-p)p^a$, $a\ge0$. This gives the required iid instructions. Let $B_{i,h,k}$ indicate a nonempty run after $k$ right jumps of the block, for $0\le k\le G_{i,h}$. Given the counts, these indicators are independent Bernoulli variables of parameter $p$.

Extend the block arrays to negative indices by independent copies. Define $Q_i(0)=0$ and $Q_i(h+1)-Q_i(h)=G_{i,h}$ on all integers. At the end of the actual prefix we have

$$
R_i=Q_i(L_i)+k_i,\quad 0\le k_i\le G_{i,L_i},\quad
s_i\le B_{i,L_i,k_i}.
$$

Now fix the two integers $R_0,f_0$ as well as $Y$. Starting at $r_0=R_0$, recursively define

$$
\ell_i=r_{i-1}-f_0-\sum_{j=1}^{i-1}\tau_j,\qquad r_i=Q_i(\ell_i).
$$

The shift $\ell_i$ depends only on preceding sites. Consequently the arrays $G'_{i,h}=G_{i,\ell_i+h}$ and $B'_{i,h,k}=B_{i,\ell_i+h,k}$ for $h\ge0$ are fresh independent layers with the same law, even when some $\ell_i$ are negative.

Put $x_i=R_i-r_i$ and $y_i=\sum_{j=1}^i s_j$, so $(x_0,y_0)=(0,0)$. At step $i$ we have

$$
w=L_i-\ell_i=x_{i-1}+y_{i-1},\qquad
x_i=\sum_{h=0}^{w-1}G'_{i,h}+k_i,\qquad y_i=y_{i-1}+s_i .
$$

Inductively $w\ge0$. Here $0\le k_i\le G'_{i,w}$ and a unit height increment requires $B'_{i,w,k_i}=1$. This is precisely an allowed path of HJJ layer percolation. The height $y_{n-1}$ is at least $N-\delta n-1$ by (1).

Choose $\zeta_c<\rho<\zeta$ first, then $\delta>0$ small enough for $N-\delta n-1\ge\rho(n-1)$ for large $n$. For $H=\lfloor e^{cn}\rfloor$ the possible $R_0,f_0$ number at most $(H+1)(2H+1)$. The probability of any offending prefix is bounded by

$$
\binom{n+\lfloor\delta n\rfloor}{\lfloor\delta n\rfloor}
(H+1)(2H+1)Ce^{-\gamma(n-1)} .
$$

Taking $g(\delta)+2c<\gamma$ proves the assertion. No independence between different choices in this union is needed.

## D. Higher dimensions

### D1. The input from the literature

For $A$ in the torus, start one active particle at each site of $A$ and none elsewhere. Allow sleep only on $A$. Let $M_A$ count instructions on $A$ up to stabilization, with value infinity if stabilization fails. For $d\ge2$ and some fixed $\Lambda\ge\lambda$ we use

$$
\sup_{|A|\ge3V/4}\Pr_{\Lambda}(M_A\le e^{aV})\ \le\ e^{-qV}
\tag{2}
$$

for some $a,q>0$ and all large $n$. Here $\Lambda$ is the allowed sleep rate. Ignoring sleep symbols outside $A$ has the same effect as deleting them because they do not count toward $M_A$.

We detail the deduction from [Asselah, Forien and Gaudillière, *The Critical Density for Activated Random Walks is always less than 1*](https://arxiv.org/pdf/2210.04779) (AFG). In their §2.7 after Lemma 2.2 and Appendix A.1, the number $H(A_J)$ of sleeps and loops in their auxiliary procedure is stochastically bounded above by $M_A$. We use the estimates preceding their entropy comparison, uniformly over the indicated sets.

- For $d=2$, fix $\Lambda$ sufficiently large as in AFG's proof of (1.2) on pp. 20–21. Their check of condition (3.1) depends only on $\Lambda$ and the hierarchy parameters. Lemma 3.3 gives $|A_J|\ge |A|-V/2\ge V/4$. Lemmas 3.4 and 3.1 give geometric lower domination of $1+L(A_J,J)$ with parameter $e^{-\alpha_J|A_J|}$, where $\alpha_J\ge\alpha_0/2>0$. The loops counted by $L(A_J,J)$ are included in $H(A_J)$.
- For $d\ge3$, use the one-cluster hierarchy of AFG §4 with $r=\infty$, $\beta=1/2$ and $v=\lfloor V/2\rfloor$. By Lemma 2.5 the quantity $\Upsilon_d(\infty)$ is positive. Fix $\Lambda\ge\lambda$ and choose $\alpha>0$ so small that $\Lambda(e^\alpha-1)<\Upsilon_d(\infty)/2$. The remaining factor $1-\exp(\alpha(1-v/2))$ in (6.3) tends to one. Thus Lemma 6.2 applies for large $n$. Its visit count $N_B\le 1+H(A)$ dominates a geometric variable of parameter $e^{-\alpha\lfloor|A|/2\rfloor}$.

In either case $1+M_A$ dominates a geometric variable with parameter at most $e^{-\kappa V}$ for some $\kappa>0$. Its probability of falling below $2+e^{aV}$ is bounded by $(3+e^{aV})e^{-\kappa V}$. This proves (2) with $0<a<\kappa$ and $0<q<\kappa-a$.

### D2. From the signed certificate to (2)

Use the original stacks of §B with additional sleep symbols to make rate $\Lambda$. Specifically, independently before each original symbol insert a geometric number of sleeps (count failures before success with success probability $(1+\lambda)/(1+\Lambda)$). Reading the result is equivalent to independent trials that either insert a sleep or emit a fresh original symbol. The new stacks therefore have the iid law at rate $\Lambda$.

Choose $0<c<a$. Except on an event of superexponentially small probability, the first $\lfloor e^{cV}\rfloor$ original symbols at **each** site, including their insertions, occupy at most $e^{aV}/V$ positions. This follows by an exponential moment bound for sums of independent geometric variables and a union over sites. On this event the original certificate gives a vector of augmented prefix lengths $u'$ with $\sum_i u'_i\le e^{aV}$. The jump counts and the last symbols at sites with nonzero prefix length are unchanged.

Fix $Y$ and $A=\{i:s_i=1\}$ in a union bound, so $\sum_i\tau_i=|A|$. Equation (1) now asserts

$$
\tau_i+I_i(u')-D_i(u')=\mathbf1_A(i),
\qquad i\in A\ \Longrightarrow\ \text{the last symbol at }u'_i\text{ is sleep}.
\tag{3}
$$

Consider a comparison process started at the signed counts $\tau$, with every positive count active. A negative count is a deficit. An arrival increases it by one without creating any active particle until the count becomes positive. Suppress sleep outside $A$.

**Barrier.** Every legal sequence in this comparison stays within $u'$ if (3) holds. At a first attempted overrun at $i$, exactly $u'_i$ instructions have been used there and no other site has exceeded its bound. Thus departures there equal $D_i(u')$, arrivals are at most $I_i(u')$, and the count is at most $\mathbf1_A(i)$. An active site would have to be in $A$ with count one. Its last instruction was sleep, issued legally with at least one active particle. Since that instruction, the count could only increase. Hence it slept alone and there has been no subsequent arrival, a contradiction.

**Filling.** For these fixed $Y,A$, run the following procedure without consulting $u'$ or future symbols. Move one unit from a count above $\mathbf1_A$ until it reaches a count below target, then repeat. Before hitting a deficit relative to target, the moving unit shares any visited site in $A$ with at least one resident, so sleep attempts fail. Outside $A$ they are suppressed. Each transfer is legal and follows a simple random walk in its jump steps. It reaches a deficit almost surely on the finite connected torus. As each transfer lowers the total deficit by one, the procedure finishes almost surely with one active particle at each site of $A$ and zero elsewhere.

Unread tails are independent fresh stacks by sequential revelation. Continuing to stabilization now has the law in (2). The barrier implies that existence of any vector satisfying (3) with total length at most $e^{aV}$ forces this continuation to stabilize within that bound. The filling and continuation are run without conditioning on existence of such a vector. Thus (2) bounds the probability of the certificate at each fixed $Y,A$ with $|A|\ge3V/4$.

### D3. Entropy

Choose $\epsilon,\delta>0$ small enough that $\epsilon+\delta<1/4$ and

$$
g(\delta)+h(\epsilon+\delta)<q,\qquad
h(t)=-t\log t-(1-t)\log(1-t).
$$

For $\zeta>1-\epsilon$ any offending prefix would have $|A|\ge N-\delta V\ge(1-\epsilon-\delta)V-1$. There are at most $\exp((h(\epsilon+\delta)+o(1))V)$ possible such sets. Including the count of $Y$ from §B still leaves exponential decay after the union bound. This proves the proposition.
