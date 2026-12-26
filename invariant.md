# Persistence and stationary limits from a Poisson start

Let $\eta_x=X_x+S_x$ denote the total, active and sleeping counts for symmetric nearest-neighbour activated random walk on $\mathbb Z^d$, with rate one per active walker and sleep rate $\lambda>0$ when alone. Start with independent Poisson counts of mean $\zeta$, all active. Let $\mu_t$ be its law and $\bar\mu_T=T^{-1}\int_0^T\mu_t\,dt$.

**Theorem.** For every finite $\zeta>0$, the averages are locally tight and satisfy

$$
\limsup_{T\to\infty}
\left[\int X_0^2\,d\bar\mu_T-(\zeta+1)\int X_0\,d\bar\mu_T\right]\le0 .
\tag{4}
$$

Every subsequential limit $\mu$ as $T\to\infty$ is translation invariant and stationary for the infinite dynamics, with $\mathbb E_\mu\eta_0=\zeta$. In each of the following ranges there is a number $\delta>0$ such that $\mathbb E_{\mu_t}X_0\ge\delta$ at **every** $t\ge0$.

- $d=1$ and $\zeta>\zeta_c(1,\lambda)$.
- $d\ge2$ and $\zeta>1-\epsilon(d,\lambda)$ for some $\epsilon(d,\lambda)>0$.

In those ranges every such limit has $a=\mathbb E_\mu X_0\ge\delta$ and

$$
\mu(X_0>0)\ \ge\ \frac{a}{1+\zeta}.
$$

The [extension](all-dimensions.md) gives the activity conclusions at every supercritical density in higher dimensions. The result concerns time averages of the infinite process from the specified initial law. It leaves translation ergodicity and uniqueness open.

## 1. Local continuity in finite time

Here are details justifying the volume limit and the subsequent stationarity argument. At each site use independent rate-one clocks of ranks $j=1,2,\ldots$, each with a fresh uniform neighbour mark. Rank $j$ sends a particle if $j\le X_x$. An independent rate-$\lambda$ clock sleeps a lone active particle. Suppressed attempts in a crowd can be omitted from this construction.

For two copies use common clocks in a box. Write $D_x=|X_x-X'_x|+|S_x-S'_x|$. A common departure preserves $D_x$ and a common arrival cannot increase it, since an arrival maps $(X,S)$ to $(X+1+S,0)$. A departure in only one copy occurs at rate $|X_x-X'_x|$ and changes the discrepancy at either endpoint by at most three. A sleep mismatch at $x$ has rate at most $\lambda D_x$ and changes the discrepancy by at most two.

Let $P$ denote the simple random walk transition matrix. At interior sites the expected running supremum $v_x(t)=\mathbb E\sup_{s\le t}D_x(s)$ consequently satisfies

$$
v_x(t)\le\mathbb E D_x(0)+C_\lambda\int_0^t ((I+P)v(s))_x\,ds .
$$

When initial expected counts are bounded by $K$ uniformly in space, expected site counts up to time $t$ are bounded by $Ke^t$, even for processes killed on leaving a finite box. Indeed, ignore departures in the first-moment inequality and iterate the arrival term. Counting all arrivals also bounds the expected running supremum of a site count by $Ke^t$. These bounds apply at the boundary, where clocks need not agree. Iteration from a site whose first $R$ steps stay in the common region bounds $v_x(t)$ by

$$
e^{2C_\lambda t}\max_{|y-x|_1\le R}\mathbb E D_y(0)
+2Ke^t\,\frac{(2C_\lambda t)^R}{R!}.
$$

In particular finite killed boxes with the same initial data and clock field yield the infinite process by local path convergence. Along increasing integer radii, disagreements on any fixed finite space-time window are summable for successive boxes by this estimate. The limit obeys the local clock rules, and the same estimate gives uniqueness with these moment bounds. A finite torus with a box embedded injectively uses the same clocks there. Its periodic copies need no independent clocks outside that box.

For locally converging initial laws with uniformly integrable single-site counts at each fixed site and a uniform first-moment bound across sites, one can couple on each fixed box to make the probability of unequal initial data tend to zero. This uses discreteness of finite-box configurations. Uniform integrability then makes the expected discrepancies tend to zero. Taking the volume or sequence limit first and then $R\to\infty$ gives local convergence at fixed times, including convergence of single-site first moments. With Poisson data the same argument applies from tori to the lattice. In particular translation invariance and $\mathbb E_{\mu_t}\eta_0=\zeta$ follow from the corresponding finite-volume statements.

## 2. Positive mean activity at every time

Use a side-$n$ torus, $V=n^d$, started with iid Poisson counts. The total $N$ satisfies $N/V\to\zeta$ in probability. In the relevant range the proof of [the active-mass proposition](active-fraction.md) applies uniformly for $N/V$ in a small fixed neighbourhood of $\zeta$. In dimension one, choose $\rho$ strictly below the lower endpoint in §C. In §D3 use a lower endpoint above $1-\epsilon$. Above density one the excess mass over $V$ suffices whenever the neighbourhood stays above one. The estimates in §§C and D3 also cover values just above one, since a low-activity prefix must still satisfy (1).

At a fixed time $t$ the number of instructions is dominated, given $N$, by a Poisson variable of mean $(1+\lambda)Nt$. Hence the prefix bound applies with probability tending to one as $n\to\infty$. Translation symmetry gives

$$
\liminf_{n\to\infty}\mathbb E X_0^{(n)}(t)
=\liminf_{n\to\infty}\frac1V\mathbb E\sum_i X_i^{(n)}(t)\ \ge\ \delta .
$$

The same $\delta$ works for each fixed $t$. Section 1 gives the assertion on the infinite lattice.

## 3. A second-moment bound without matching time and volume scales

Work first on the same torus. Set $L=I-P$, $G=(L+\alpha I)^{-1}$ for $0<\alpha\le1$, $\xi=\eta-\zeta\mathbf1$, $g_n=G_{00}$ and

$$
F(t)=\frac{1}{2V}\mathbb E[\xi(t)^\top G\xi(t)],\qquad h(t)=2\alpha F(t).
$$

The generator calculation below is integrable since the total count is conserved and initially Poisson. Sleep and wake events preserve the total at a site. A jump from $i$ to $j$ changes $\xi$ by $e_j-e_i$. The linear part of the change in energy, summed at rates $X_iP_{ij}$, is $-V^{-1}X^\top LG\xi$. Here $LG=I-\alpha G$ and $\eta_i X_i=X_i^2$. The quadratic part uses

$$
\frac12\sum_j P_{ij}(e_j-e_i)^\top G(e_j-e_i)
=(LG)_{ii}=1-\alpha g_n ,
$$

by translation symmetry of $G$. Consequently, with $a_n(t)=\mathbb E X_0^{(n)}(t)\le\zeta$,

$$
F'=-\mathbb E X_0^2+(\zeta+1-\alpha g_n)a_n
+\frac{\alpha}{V}\mathbb E[\xi^\top G X].
\tag{5}
$$

The last term is bounded above by $h+\sqrt h$. Indeed, $X=\xi+\zeta\mathbf1-S$, the constant cross term vanishes in expectation, and $\alpha G$ has norm at most one. Cauchy–Schwarz bounds the sleeper cross term by $\sqrt h$ since $S_i^2\le1$.

Independence at time zero gives $F(0)=\zeta g_n/2$. For fixed $\alpha$,

$$
\lim_{n\to\infty}g_n
=\int_{[-\pi,\pi]^d}
\frac{d\theta}{(2\pi)^d(\alpha+1-d^{-1}\sum_j\cos\theta_j)}
\le C_d\alpha^{-1/2}.
$$

The integral is the limit of finite Fourier sums and the bound follows by retaining just the first coordinate in $1-d^{-1}\sum_j\cos\theta_j$. From (5), $h'\le C_\zeta\alpha(1+h)$. Hence for $T\ge1$ and $\alpha=T^{-3/2}$,

$$
\limsup_{n\to\infty}\sup_{0\le t\le T}h(t)
\le (1+C_d\zeta\sqrt\alpha)e^{C_\zeta\alpha T}-1=o(1),
\qquad
\limsup_{n\to\infty}\frac{F(0)}T=O(T^{-1/4})
$$

as $T\to\infty$. Integrate (5), drop the nonpositive $-F(T)$ and $-\alpha g_n a_n$ contributions, and divide by $T$. For each fixed $T$, §1 gives convergence of $a_n(t)$, bounded by $\zeta$, and lower semicontinuity and Fatou's lemma handle the square on the left. Sending $n\to\infty$ first and then $T\to\infty$ proves (4).

## 4. Passing to stationarity

The conserved first moment implies tightness on the countable product by choosing sitewise cutoffs with summable tail probabilities. Since $\eta_0^2=X_0^2+S_0$, (4) gives uniform integrability of the counts along any sequence $T\to\infty$. Thus total and active first moments pass to each subsequential limit. For fixed $s>0$ evolving $\bar\mu_T$ for time $s$ just shifts the averaging interval by $s$. Expectations of bounded local observables then change by at most $2s/T$ times their supremum norm. Section 1 passes this identity to the limit, giving stationarity. Finally (4) gives $\mathbb E_\mu X_0^2\le(\zeta+1)a$ by lower semicontinuity, and Cauchy–Schwarz gives the stated probability bound.
