# Exact audit of the all-period interval and high-noise failure

[PROVED] Scope: independent scalar unit-process-variance random walks with diagonal covariance and common measurement variance r>0; deterministic cyclic length L=6m, m≥1, quotas (3m,2m,m), one measurement per slot, steady slot-average posterior trace. Write W=ABAABC and V=ABABAC. Repeated words need not have fundamental period L. No publication, submission, or contact was made.

## All-period interval

[PROVED] Using the defect inequality proved in the supplied independent review (the e-REPORT), the unique optimum up to rotation is W^m for 0<r≤rho, where rho is the unique root in (31/1000,4/125) of P0(r)=1−30r−73r²+30r³. Here is the coefficient and endpoint audit. For incoming gap g, f_g(p)=r(p+g)/(r+p+g); outgoing gap h contributes hp+h(h−1)/2. The maps send [0,r] into itself, with slope ≤(r/(r+g))²<1. The resulting orbit is unique. The review's defect proof uses p≥r−r², f'_g≤r²/g² and the geometric sum 1/(1−r²), valid for 0<r<1, with the remaining packing and multiplicity estimates independent of r. Its period-sum inequality is T−T_W≥c_D D+r²c_M M+r²c_P P for the review's nonnegative defects, with

- c_D=1−(25/6)r²−16r³−12r⁴/(1−r²);
- c_M=2/3−12r−21r²/(1−r²);
- c_P=1−30r−72r²/(1−r²)=P0(r)/(1−r²).

The subtractions are increasing, and at 1/30 those in c_D sum to 1/216+16/27000+12/(900·899)<1, those in c_M to 2/5+21/899<2/3. Also 4/125<1/30. The strictly decreasing c_P crosses zero by the rational signs in the transcript below. Below rho strictness follows from the review's characterization of simultaneous zero defects.

[PROVED] The endpoint is also strict for nonrotations. At rho the bound is already strict if D or M is positive. Otherwise the review's D≥a+b+e_C+q/2 forces e_C=q=0, and M=0 forces x≥m. Since q=2x−z and z≤2m, x=m and all B gaps are 3; all C gaps are 6. Place C at residue 0 mod 6; B occupies {1,4} or {2,5}, leaving the two words (CBAABA)^m and (CABAAB)^m, the latter a rotation of W^m. The former has A transitions 12,23,31 each m times and P=m/3 (only N_31 contributes). Its missing reference weight is exactly U=(1/4+3+2/9)m=125m/36, instead of the bound 15P=5m in the review (U is denoted V there). Keep this exact U in R−R_W≥−2r³U−3r⁴B0/(1−r²), with all other estimates unchanged. This adds 2r³(5−125/36)m>0 to the lower bound at rho.

## Exact finite witness and genuine crossing

[PROVED] V beats W at r=10. More precisely, on I=[9.2172455034,9.2172455036], the difference F(r)=Cost(V)−Cost(W) has opposite strict endpoint signs (positive on the left, negative on the right) and strictly negative derivative throughout. Thus there is exactly one zero in I, with a strict sign change. Moreover, these two rotation classes are the only possible period-six minimizers on I, so this is a local change of the period-six optimum, not just a zero of a bound. Repetition makes the strict V-over-W comparison valid at each admissible length whenever F<0, without identifying the optimizing class there for m>1.

[PROVED] Proof by rational enclosures with a reproducible arithmetic certificate in verify_crossing.py. At each rational r and each coordinate use the product of matrices [[r,rg],[1,r+g]] in observation order (earliest rightmost). For product [[A,B],[C,D]], its fixed point solves C p²+(D−A)p−B=0. C,B>0 so the polynomial is nonpositive on the nonnegative side precisely up through its unique positive root. Bisect [0,r] 72 times by the polynomial sign and propagate both endpoints monotonically through the gap maps. Multiply by positive outgoing gaps, add reset terms, and divide by six. These are rational lower and upper bounds on the actual objective.

For all r in I, each phase lies between its lower enclosure at the left and its upper enclosure at the right: f_g increases in r and in its input, and iteration from 0 converges to its periodic orbit. The phases are differentiable by the implicit function theorem, since the product of slopes is less than one. For a phase with derivative s, the next derivative is a s+b, where a=(r/(r+p+g))² and b=((p+g)/(r+p+g))². If p∈[p_-,p_+] and r∈[l,h], bounds on a are (l/(l+p_++g))² and (h/(h+p_-+g))², and bounds on b are ((p_-+g)/(h+p_-+g))² and ((p_++g)/(l+p_++g))². The lower and upper affine compositions give enclosures for both the cyclic slope product and the nonnegative offset. Since the upper product is <1, enclose the initial derivative via offset/(1−product) and propagate the positive derivative bounds; sum with outgoing weights. This proves the derivative certificate for the whole interval. For period six, enumerating permutations and taking the lexicographically least rotation exhausts all quota words. The lower cost at l of each of the other eight classes exceeds the upper costs at h of both candidate classes by >1/200. Every class's cost is nondecreasing, so none of the other classes can tie on I.

Exact output (outward-rounded integers; the signed differences are V minus W):

```
46086227517/5000000000 202 203 times 10^(-16)
23043113759/2500000000 -426 -425 times 10^(-16)
10 -226219985 -226219984 times 10^(-12)
derivative -314276 -314275 times 10^(-9)
representatives: ['AAABBC', 'AAABCB', 'AAACBB', 'AABABC', 'AABACB', 'AABBAC', 'AABCAB', 'AACABB', 'AACBAB', 'ABABAC']
other-class margin lower bound enclosed in 5382 5383 times 10^(-6)
polynomial endpoint values: 74073/100000000 -13191/390625
```

## Eventual high-noise failure

[REFUTED] W is not optimal for all r, even at period six. Besides the rational witness, V beats W for every sufficiently large real r. For completeness the exact leading sign can be reconstructed without making a uniform-in-period approximation. Let t=r^(−1/2), a=√d for a fixed scalar gap list of mean d. The map on x=t p is (x+t g)/(1+t x+t²g); for its n-step composition G, (G(x)−x)/t extends analytically at t=0 with value n(d−x²). The simple root a yields an analytic branch, physical for small t>0 because p∼a/t lies in [0,r]. Write p_i=a/t+q_i+t z_i+t²w_i+O(t³), Y_i=q_{i−1}+g_i. Coefficient comparison gives

    q_i−q_{i−1}=g_i−d,
    z_i−z_{i−1}=a³−2aY_i,
    w_i−w_{i−1}=−Y_i²−2a z_{i−1}+3dY_i−d².

Since Y_i=q_i+d, summing gives mean(Y)=d/2 and mean(z)=(d²/4−mean(u²))/(2a) where u_i=q_i+d/2 has mean zero. The scalar cost is mean(g_{i+1}p_i+g_{i+1}(g_{i+1}−1)/2)/d. Since g_{i+1}=d+u_{i+1}−u_i, cyclic summation gives mean((u_{i+1}−u_i)u_i)=−mean((u_{i+1}−u_i)²)/2, so the constant term is −1/2. Likewise mean((u_{i+1}−u_i)z_i)=−mean(u_i(z_i−z_{i−1}))=2a mean(u²). The scalar result is a/t−1/2+t[d^(3/2)/8+3 mean(u²)/(2√d)]+O(t²).

W has A gaps cyclically (2,1,3), with mean(u²)=2/9, and constant B and C gaps. V has constant A and C gaps and B gaps (2,4), with mean(u²)=1/4. Hence F=t[3/(8√3)−1/(3√2)]+O(t²), and 3/64<1/18 proves the bracket is negative. The expansion is for fixed words only. Repetition preserves the objective because the repeated phase orbit is the unique fixed orbit.

## RESULTS

[PROVED] All periods: uniqueness through rho inclusive. Period six: a genuine, locally unique change of the minimizing rotation class in [9.2172455034,9.2172455036]. [REFUTED] At r=10 and for all sufficiently large r, W^m is not optimal for any m≥1, using V^m.

## OBSTRUCTIONS

[PROVED] Above rho the coefficient c_P is negative; the stated defect bound loses its direct sign certificate. This is not a crossing at rho. [COND] The bracket locates a local period-six transition; it does not rule out earlier transitions or intervening winners outside that interval, particularly at longer periods. The fixed-word high-noise remainder is not uniform over periods and does not locate the global high-noise optimum.

## NEXT STEPS

[SPEC] To locate a first all-period loss, obtain a sharper period-uniform lower bound or an alternative structural optimality proof, together with a matching feasible competitor. To claim a first period-six transition, exclude earlier crossings by exact comparison over the intervening noise range.
