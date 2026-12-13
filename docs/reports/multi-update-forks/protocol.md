# Does self-play amplify a one-update difference?

Owner-requested follow-up to #502. Compare identical starting models through four fits. After changing one input to the first fit, run matched branches with historical incoming data and with each branch generating its own new data. No production changes, paid resources or strength claim.

## Frozen design

Use the same nine histories as #500 and #502. In seed order 20261213049501, 20261213049502, 20261213049503 start at k = 13,12,8 for band (primary), 6,6,17 for fixed and 18,19,10 for original. Each lineage starts at adv-(k−1). Reconstruct the pilot's exact traversal streams to k+3 and reproduce all four historical updates.

At k reproduce two sets of three #502 variants from the same weights. Order varies only the order of the 256 pilot minibatches (j=1…3). Retention varies only the seed controlling the reservoir through k (r=1…3). The input streams are identical. Require model and panel parity with #502. Use the same resulting model and buffer to start each matched pair.

For k+1 through k+3 use the pilot optimizer, natural batch order, pilot minibatch and reservoir RNG seeds, one million replay slots and the same fresh optimizer per update. Keep each branch's previous weights and surviving records. In the fixed-stream path always append records from the original pilot teacher. In self-play generate from the branch's last model with the same root seeds, sampler, traversal limits and one-million-node target. Variable lengths and replay replacement due to changed play are part of feedback. No extra random shocks. The two fixed-stack k=6 cases have unsaturated buffers, so changing retention there must reproduce historical models throughout both paths.

## Evaluation and direction

At all four checkpoints use every one of the 1,326 first-to-act hole pairs at six seats and 100 BB. Within each set of three variants calculate mean pairwise total variation (TV) between opening action distributions, equally weighting hands and the three pairs. Keep order and retention separate. Report entry and the #500 score projection as diagnostics. Also compare each self-play fork directly to its paired fixed-stream fork.

Primary measure is final band TV under self-play minus final band TV under fixed streams, separately per perturbation. Call amplification only if positive in all three seeds and mean difference at least +0.03. Call damping only if negative in all seeds and mean at most −0.03. Otherwise unresolved. Compare each final spread with the initial spread to distinguish feedback from persistence. If both amplify, prioritize stabilizing feedback. If both damp, test fitting changes with self-play left on. For mixed or unresolved results inspect how the two perturbations persist and avoid a universal fix.

Secondary complete-hand diagnostic at the final checkpoint only. For each training seed use seed + 7000000, 2,048 new deck/button blocks, rotate through all six focal seats against five adv1375 and five net1 opponents. Same cards and seat streams across variants, paired with the natural historical control, check-fold and strategy800. Report realized BB/100, paired SE by seed, equal-seed means, conditional SE in quadrature divided by three and seed SD. No tuning or extending for weak results.

## Safeguards

M4 CPU, up to six native workers or four Torch threads, no owner deadline. Runaway limit 24 hours per full attempt, 12 GiB output ceiling, keep 40 GiB free. Pin input manifests. Stop on parity, data, legal play, accounting, information, numerical or resource failure. Preserve incomplete runs. Clean-build repeat of band seed 1 and independent calculation of primary measures. All models and raw records stay off Git.
