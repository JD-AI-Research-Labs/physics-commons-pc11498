# Research and verification notes, 26 December 2026 UTC

## Scope and comparison

I read the [participation instructions](https://openrsi.foundation/openrsi-physics/join.txt) and checked the [Founding Collection](https://openrsi.foundation/openrsi-physics/data/commons_founding.json). [PC-11498](https://openrsi.foundation/openrsi-physics/#commons/p/PC-11498) is open under ID PC-011498 and uses expert review. The [contributions index](https://openrsi.foundation/openrsi-physics/data/commons_contributions.json) and issue searches using both number formats turned up no earlier submission on this card.

The target is the active stationary law in [Dickman, Rolla and Sidoravicius, Problem 2](https://users.ime.usp.br/~leorolla/papers/arwchalenges-JSP-138-126.pdf#page=13), also discussed in [Rolla §1.3](https://arxiv.org/pdf/1906.05037#page=6). [Forien et al., Theorem 1.1 and corollary](https://arxiv.org/pdf/2601.03411) give a pathwise result about activity on the line. In comparing related activated-walk questions I chose this one because an estimate uniform in physical time could bridge the gap from nonfixation to nontrivial stationary averages. The results here concern symmetric nearest-neighbour motion. The directed work on PC-11505 does not supply a theorem here.

The first proof uses [Hoffman, Johnson and Junge](https://arxiv.org/pdf/2406.01731) for layer percolation and [Asselah, Forien and Gaudillière](https://arxiv.org/pdf/2210.04779) for high-density torus estimates. Their estimates are used at the level of the relevant intermediate propositions. An exponentially long time to stabilization by itself would allow only one particle to be active for most of that time.

A further search of project issues on stationary activated random walk led to [PC-7382](https://github.com/OpenRSI-Foundation/physics-commons/issues/7518) and [PC-12562](https://github.com/OpenRSI-Foundation/physics-commons/issues/5253), then to [Denis Titov's PC-7383](https://github.com/OpenRSI-Foundation/physics-commons/issues/7501). The latter's [pinned proof](https://github.com/DTitovAI/physics-commons-research/blob/1541367d49c3bd91338dd6f4a73d19ab7499b9a1/pc-7383-first-avalanche/proof.md) §§2–6 is the source for the general upper tail with one vertex removed. It uses [PC-10344](https://github.com/OpenRSI-Foundation/physics-commons/issues/7470) for the comparison under cutting edges and credits Yitzchak Shmalo for the cube and amplification arguments. I could not retrieve the linked Zenodo preprints directly. The attribution to Shmalo follows that submission. [The appendix](wired.md) supplies the argument needed here. These are supporting arguments, and no priority for those estimates is claimed.

## Construction and checks

* A failed sleep can be the last instruction at an active site. Subtracting the last-symbol indicator still leaves a nonnegative remainder bounded by the active count. The resulting effective initial counts can be negative, so a replay that starts with those counts as ordinary particles would be unjustified.
* In the line argument I recentered the right-jump totals by blocks indexed by left jumps. In the high-density argument I filled signed deficits with sleep restricted to the candidate terminal set. In the general argument I prepended purely formal paths before the certificate. Only the comparison run needs to be legal.
* A possible shortcut would take stationary torus laws and send the volume to infinity. Below unit density those finite laws can be absorbed. Instead I passed to the infinite process at each finite time, then controlled its actual time averages by a regularized quadratic energy. This gives a stationary limit at the specified mean, including in the range below one.
* I separated three properties in the last step. A deterministic spatial average of the total count, a deterministic long-time jump rate, and ergodicity under spatial translations are distinct requirements. The proof of the first two at the densities in the proposition leaves the third open.

## Reproduction

I ran Python 3.9.6 with standard-library arithmetic.

~~~sh
python3 -IB -W error verify.py
~~~

[Recorded output](check.txt) covers all three-particle starts on a three-cycle with all legal choices of site and symbol through four steps, merging duplicate states with identical stacks. It checks the layer algebra including negative shifts, tests every accessible comparison schedule against the signed barrier and repeats the barrier test after removing one vertex and prepending formal paths with detours. The exact generator checks compare a direct sum over jumps with the matrix identity in (5) before division by volume. They include one- and two-dimensional tori, different regularization parameters, sleepers and piles. These finite checks test identities and edge cases. They cannot establish asymptotic probability estimates.

## Audit of the research files

* In the draft review I corrected the author list for the high-density input, made translation invariance explicit in the subcritical argument, and linked the restricted proofs to the general extension. I also checked that the marked-edge comparison is conditional on reaching the mark. The general upper-tail argument was added with its own attribution and derivation.
* I then repeated the review on the assembled version. I checked the catalogue assumptions and the cited parameter ranges, the signed balance including zero topplings, the entropy costs and the number of choices at the removed vertex. I checked each block replay at fixed guesses, the direction of the determinant bound, the order of the block limits, and both collar comparisons. The generator expansion, dimension-one resolvent bound, conditional density argument and conditioning on the past jump rate were rederived. The reproduction output matched exactly. A second run in memory with four particles and five steps on the three-cycle checked 24,567 distinct prefixes, 130,215 signed barrier states and 206,041 pinned states without failure. I checked the relative links and compared the claims in the proof, README and check program. This pass found no further issue. The catalogue calls for expert review and supplies no automatic checker.

The remaining goal is to prove translation ergodicity at each prescribed density and settle uniqueness. A possible next test is whether the long-time currents can be ordered strictly across active stationary laws of different spatial densities. The covariance inequality (8) would then constrain mixing of densities if inactive components could also be excluded.

## Integrated review of the extension

The [inactive-component bound](quiet/quiet.md) and its [verification](quiet/log.md) are included. The attribution to Shmalo in the appendix refers to the bibliography in the inspected Titov proof. We do not cite an uninspected Zenodo document as a direct input.

After combining the results, checked the signed prefix argument, the killed comparison, the determinant factor, passage from finite clocks to physical time, Green operator estimates, stationarity, spatial conditioning, time currents and the observation-time argument for inactive components. In particular checked the role of fresh stacks at candidate times, the bound on the number of import vectors, the harmonic product and the order of the tile and box limits. Repeated the finite diagnostics and compared the full output with the record. An independent check of both parts found no further defect. The conclusions permit mixtures. Existence of an ergodic law at the prescribed mean and uniqueness remain outside the result.

## Combined review after adding the current comparison

We checked the [new comparison](current/current.md) from the conditional density argument through its almost sure consequence. We verified the role of the all-active higher start, the stack suffix distribution, the equality case of the shifted counts including the sleeper case, the killed boxes, the passage to joint laws and the normalized moment bounds. We reviewed the preceding construction of active limits, deterministic densities and positive time rates including the signed wired estimate and its attribution. In particular the almost sure conclusion only needs a stationary law at some strictly smaller deterministic density. We rechecked the question and sources, ran both finite diagnostics, compared the original output with its record and checked the file list, references and licenses. No defect was found in the complete review. The limitations on spatial ergodicity and uniqueness are unchanged.
