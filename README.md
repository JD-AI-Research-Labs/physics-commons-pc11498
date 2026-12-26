# Active stationary limits of symmetric activated random walk

A partial result for [Physics Commons PC-11498](https://openrsi.foundation/openrsi-physics/#commons/p/PC-11498), the existence and uniqueness question in [Dickman, Rolla and Sidoravicius, Problem 2](https://users.ime.usp.br/~leorolla/papers/arwchalenges-JSP-138-126.pdf#page=13) and [Rolla, §1.3](https://arxiv.org/pdf/1906.05037#page=6).

**At every supercritical density, every subsequential limit of the time averages from an all-active Poisson start is stationary and active, with exactly the original mean density.** The proof covers all lattice dimensions. The question also requires spatial ergodicity and uniqueness. Both remain open here.

## Setting and results

On $\mathbb Z^d$ each active particle jumps at rate one to a uniform nearest neighbour. A lone active particle sleeps at rate $\lambda>0$, and arrival wakes a sleeper. Let $\zeta_c$ be the Poisson fixation threshold. Write $\eta_x$ for the total count and $X_x$ for the active count.

Start from independent Poisson counts of mean $\zeta>\zeta_c$, all active. Let $\mu_t$ be the law at time $t$ and $\bar\mu_T=T^{-1}\int_0^T\mu_t\,dt$. Then for some $\delta>0$ depending only on the parameters,

$$
\inf_{t\ge0}\mathbb E_{\mu_t}X_0\ge\delta .
$$

The averages have subsequential limits as $T\to\infty$. Each such limit $\mu$ is translation invariant and stationary for continuous-time evolution, with

$$
\mathbb E_\mu\eta_0=\zeta,\qquad
\mathbb E_\mu X_0^2\le(1+\zeta)\mathbb E_\mu X_0,\qquad
\mu(X_0>0)\ge\frac{\delta}{1+\zeta}.
$$

This rules out loss of mean density or disappearance of activity in those limits. No convergence of the unaveraged laws is asserted.

**Spatial density.** The almost sure large-box density of a sample can differ from the one-site mean. Among active stationary translation-invariant laws with finite second moment and a deterministic large-box density, the infimum of those densities equals $\zeta_c$. For every $\zeta>1$ one can find such a density $m\in(\zeta-1/\zeta,\zeta]$. At the densities so obtained there are laws under which the long-time jump rate from every site is almost surely a common positive constant.

**Positive rates at the prescribed mean.** In each dimension and at every $\zeta>\zeta_c$ there is a stationary translation-invariant law of mean density $\zeta$ for which the long-time jump rate is strictly positive at every site almost surely. It suffices to mix at most two laws of deterministic spatial density and deterministic positive long-time rate. In a mixture the spatial density of one realization can differ from the prescribed mean. Thus this result does not imply the spatial ergodicity asked for in the problem.

**Pathwise activity without Poisson assumptions.** For any translation-invariant start with all particles active and deterministic spatial density $M>\zeta_c$ of finite mean, there is a constant $j=j(d,\lambda,M)>0$ such that almost surely at every site the number of departures by time $t$ divided by $t$ has lower limit at least $j$. The proof compares instruction counts of two evolving systems. It does not show convergence of these ratios.

## Proof

1. [Active mass on tori](active-fraction.md) shows that a positive fraction of particles remain active throughout every legal history up to exponentially many instructions with exponentially high probability. Sections A–B give the reduction used throughout. Sections C–D independently treat the full one-dimensional supercritical range and a high-density interval in higher dimensions.
2. [Extension to all supercritical densities](all-dimensions.md) converts unfinished histories to a killed-graph estimate using formal paths from a signed input. The [verification of that estimate](wired.md) details the earlier argument from [PC-7383](https://github.com/OpenRSI-Foundation/physics-commons/issues/7501) and its inputs.
3. [Infinite-volume evolution](invariant.md) passes to each fixed time first. A regularized Green operator controls the second moment in the subsequent time average.
4. [Spatial density and jump rates](density.md) uses a stationary two-point identity to locate deterministic spatial densities, then conditions on the long-time current.
5. [Excluding dense inactive components](quiet/quiet.md) shows that in any time-average limit from the stated start, components with no activity have spatial density at most $\zeta_c$. This gives the two-law conclusion above. See also its [verification record](quiet/log.md).
6. [Comparison in physical time](current/current.md) proves the pathwise lower bound and monotonicity of upper and lower limiting mean currents for all-active Poisson starts. See the [comparison checks](current/log.md).

## Reproduction and credit

The problem uses expert review. The [finite checks](verify.py) use only the Python 3 standard library.

~~~sh
python3 -IB -W error verify.py
python3 -IB -W error current/verify.py
~~~

See [recorded output](check.txt) and [research and verification notes](log.md). Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
