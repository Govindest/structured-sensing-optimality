# Independent review: all-period positive-noise observation scheduling

**Verdict: CONFIRMED [PROVED]** for the stated model. For every integer m≥1 and real 0<r≤0.01, among deterministic cyclic words of length L=6m with quotas (3m,2m,m), exactly one coordinate observed per slot, the unique minimizer up to cyclic rotation is (ABAABC)^m. Length need not be fundamental. The model is independent scalar unit-process-variance random walks with diagonal initial covariance and common measurement variance r, under the scalar Kalman covariance recursion, scored by steady mean posterior trace. No external dissemination or contact was made.

## Scalar dynamics and reset defects — CONFIRMED [PROVED]

Write g for the incoming and h for the outgoing gap at an observation. Prediction and the scalar covariance update give p=f_g(u)=r−r²/(g+r+u), where u is the preceding measured posterior. The next h slots starting at the observation contribute hp+h(h−1)/2. All measured posteriors belong to [r−r²,r]; f_g has derivative at most r²/g² on nonnegative states. Thus each cyclic composition is a contraction on an invariant interval and has a unique attracting fixed point. Let T be the steady period sum, K=Σ binom(g,2), S=Σh/g (both summed over coordinates). Since each coordinate's gaps sum to L,

T=K+3Lr−r²S+R, where each remainder is h r²(r+u)/[g(g+r+u)] in [0,2r³h/g²].

For W=(ABAABC)^m, A has incoming gap cycle (2,1,3), B has gap 3 and C gap 6; K*=25m and S*=43m/6. Set e_i=Σ_i(g−d_i)²/2 with d=(2,3,6): the linear terms vanish, giving K=24m+Σe_i. In the binary A/non-A word there are equally many slots of the two classes and the directional switch counts agree. Thus the x AA edges are accompanied by x non-A/non-A edges. A B gap of length 3 must have an even number of switches and therefore at least one nonswitch. B intervals partition the edges, so q=2x−z≥0 for z the count of B3 gaps. Consequently

D=K−25m=D_A+D_B+e_C+q/2,
D_A=e_A−x, D_B=e_B−(2m−z)/2.

The x ones of A contribute all its negative deviations from 2. Thus x=Σ_{g≥3}(g−2) and D_A=Σ_{g≥4}(g−2)(g−3)/2≥a=Σ_A(g−3)_+. On a non-3 B gap the contribution to D_B is ((g−3)²−1)/2≥(|g−3|−1)_+. Hence D_B≥b, the total B clamp distance to [2,4]. In particular D≥a+b+e_C+q/2.

## Triple packing and score — CONFIRMED [PROVED]

Cap A gaps at 3; this leaves x ones and x−a threes. In the capped list let N_ij count directed transitions, H be the number of 1 or 3 vertices with neither incident edge joining it to the opposite value, and F count the triples 131 and 313. Put P=H/4+N_31/3+N_11/2+N_33/6 and M=(m−x)_+. Counting incidences at 1 and 3 gives 2(N_13+N_31)=2x−a−H+F, since F counts the vertices with two opposite incidences.

A nonswitch edge is good for the packing argument only if it is in a B3 interval with precisely one nonswitch. The other nonswitch edges number at most 2q: a non-B3 interval with k nonswitches spends k from q, and a B3 interval with k≥2 spends k−1 and contains k≤2(k−1). At most 3a triples meet long original A gaps. Of the remaining triples at most 6q meet bad nonswitch edges, since each edge belongs to one A gap, and each A gap is in at most three triples. A surviving 131 has slots AAXXAA, and a surviving 313 has AXXAAXXA, with X non-A. The nonswitch starts are j,j+2,j+4, with j=0 and 1 respectively relative to the displayed patterns. Their B3 intervals are distinct and disjoint in edges; working on the lifted word, the first start is ≥j−2, starts are separated by ≥3, and the third start is ≤j+4. They must therefore start at j−2,j+1,j+4. For 131 this forces B at A slots 1 and 4. For 313 this forces B at 2 and 5 and C at 1 and 6 (non-A inside B intervals); the intervening slots are A or B. Slot 1 relative to the pattern determines the triple, so this injects surviving 313 triples into C gaps of length 5, also modulo the period. Integer deviations from 6 have sum zero and their squared sum dominates their absolute sum, so the number of C5 gaps is ≤e_C. Thus F≤3a+6q+e_C.

For A, decompose h/g−1=(2/g−1)+(h/2−1)+(h−2)(1/g−1/2). The first two terms total x/2+(x−a)/6 on the capped list. The last term is 1/2,1/6,−1/2,−1/6 on 13,31,11,33, respectively, and zero otherwise. Using the incidence count, this gives capped score 3m+7x/6−5a/12+F/4−P. On restoring gaps use h/g−h'/g'=(h−h')/g+h'(1/g−1/g'); the second term is nonpositive and numerator increases sum to a. Therefore S_A≤3m+7x/6+7a/12+F/4−P.

For B clamp to [2,4]. Centering the same decomposition at 3 gives base sum Σ(g−3)²/(3g) plus interactions (h−3)(1/g−1/3) on the clamped list. The respective per-vertex upper bounds at 2,3,4 are 1/3,0,1/6. The numbers of 2 and 4 sum to 2m−z and differ by at most b because the original gaps average 3. Thus the clamped score is at most 2m+(2m−z)/4+b/12. In restoring using the difference identity, the numerator term costs at most the upward part of the clamp mass and the positive denominator term costs at most 2 per original gap 1 (the entire downward part); the sum is at most 2b. This proves S_B≤2m+(m−x)/2+q/4+25b/12. With C compare to constant 6: the positive numerator charge is ≤Σ(h−6)_+, and the positive denominator charge is ≤Σ(6−g)_+ since 6/g−1≤6−g for g≤6. Hence S_C≤m+2e_C.

Adding yields S−S*≤(2/3)(x−m)−P+7a/12+F/4+q/4+25b/12+2e_C. Since z≤2m, (x−m)_+≤q/2. Inserting the bound on F gives charges (4/3,25/12,9/4,25/12) on (a,b,e_C,q), respectively, all absorbed in (25/6)D. This proves the claimed score inequality S*−S≥(2/3)M+P−(25/6)D.

## Local remainder and multiplicities — CONFIRMED [PROVED]

Now good transitions are the actual types 21,13,32 for A, 33 for B and 66 for C. A good transition specifies a reference phase at its originating gap. At the start of a cyclic good run following a bad transition, the error from that reference posterior is at most r⁴/g²: the same incoming gap map acts on inputs in an interval of width r². Consecutive good phases agree at the shared gap, so the error then contracts by at most r² each step. A run contributes at most 3r⁴/(1−r²) in outgoing-gap weighted error for A, since h≤3, and at most r⁴/[d(1−r²)] for B or C, since g=h=d. There are at most B₀ runs for B₀ bad transitions. An all-good coordinate has exactly the reference posteriors by contraction of the periodic map. Discarding nonnegative actual bad remainders and nonnegative surplus good contributions, and bounding each missing copy of a reference remainder by 2r³h/g², gives R−R*≥−2r³V−3r⁴B₀/(1−r²), where V weights missing good multiplicities by h/g².

Let J=M+a/2+3P. In the rounded A list the incidence formula gives m−N_13=m−x+a/2+H/2−F/2+N_31≤J. Entering 1 gives N_21=x−N_11−N_31; leaving 3 gives N_32=x−a−N_31−N_33. Since N_13≤min(x,x−a), the respective 21 and 32 deficits are ≤J+N_11+N_31 and J+N_31+N_33. These nonnegative bounds cover positive-part deficits too. Restoring loses at most 2a good transitions. A's missing sum is bounded by 3J+N_11+2N_31+N_33+2a≤3M+4a+24P (compare coefficients of H,N_31,N_11,N_33 in P). Its bad count is no larger, since total transitions equal the reference count. Weighted by (1/4,3,2/9) in type order (21,13,32), the charge is ≤(125/36)J+N_11/4+(1/4+2/9)N_31+2N_33/9+6a≤4M+8a+15P. For B the missing count equals the bad count and is at most 2(2m−z)≤4M+2q; its weight is 1/3. For C the equal counts are at most 4e_C since a non-6 gap costs ≥1/2 and touches at most two transitions; its weight is 1/6. Thus B₀≤7M+24P+4D and V≤6M+15P+8D by D≥a+e_C+q/2.

## Uniqueness and limiting obstacle — CONFIRMED [PROVED]

The exact, unnormalized excess is bounded below by c_D D+r²c_M M+r²c_P P, with

- c_D=1−(25/6)r²−16r³−12r⁴/(1−r²);
- c_M=2/3−12r−21r²/(1−r²);
- c_P=1−30r−72r²/(1−r²).

Indeed T−T*=D+r²(S*−S)+R−R*, and substituting the two lower bounds gives the displayed coefficients. All subtracted terms are increasing on [0,0.01] and substitution at 0.01 gives c_D>0.99, c_M>0.54, c_P>0.69. Equality requires D=M=P=0. Then q=e_C=0 and z=2x≤2m; M=0 forces x=m and z=2m. All B gaps are 3 and all C gaps 6. Place C at residue 0 mod 6. B residues are {1,4} or {2,5}; the corresponding words are repetitions of CBAABA and CABAAB. The former has an A transition 31, so P>0; the latter is W up to rotation and attains the optimum. Dividing by L converts from sum to mean.

The limiting obstacle for extending this certificate in r is the coefficient signs, not a bound on L. In fact the first coefficient to vanish is c_P: it is strictly decreasing and has its unique zero in (0.031,0.032) by rational substitution, while c_D and c_M are still positive at 0.032. Failure of strict coefficient positivity is not a counterexample to optimality. [COND] Higher noise beyond the reach of these coefficients would require sharper estimates or a different argument; other quotas and aperiodic schedules are outside this proof.

## Independent benchmark and loss — CONFIRMED [PROVED]

Remove the one-observation-per-slot coupling but keep each periodic quota. A coordinate whose mean gap is d has reset excess e=Σ(g−d)²/2 against constant gaps, by cancellation of the linear terms. The constant-gap posterior is b_d=(√(d²+4rd)−d)/2, the nonnegative fixed point of f_d. There are at most 4e transitions different from (d,d); their outgoing weights sum to at most 4de+e because Σ(g−d)_+≤e. On these transitions the posterior advantage against b_d is at most r² per outgoing slot. The remaining transitions are good runs as above, with per-run charge ≤dr⁴/(1−r²) (or the sharper r⁴/[d(1−r²)]); all-good means exact equality. The independent excess is therefore at least e[1−(4d+1)r²−4dr⁴/(1−r²)], strictly positive for e>0 in scope since d≤6 and r≤0.01. Independent optima are precisely constant gaps, each feasible at every L. Their mean reset parts sum to Σ(d−1)/2=4, giving optimum 4+b₂+b₃+b₆.

The optimal joint-minus-independent mean is exactly Δ=1/6+(p₂+3p₁+2p₃)/6−b₂, with unique cyclic solution p₂=f₂(p₃), p₁=f₁(p₂), p₃=f₃(p₁). Indeed B and C cancel and the A outgoing weights at incoming phases (2,1,3) are (1,3,2). The posterior range gives Δ≥1/6−r²>0. The same formula applies to the difference of infima over admissible periods because each optimum mean is period-independent. For rational r the solution is algebraic: composition of three Möbius maps gives a nonidentity rational-coefficient fixed-point equation of degree at most two, and the other two phases are rational functions of its solution. As r→0+, u=r+O(r²) in the exact formula gives p_g=r−r²/g+2r³/g²+O(r⁴), also for b₂ with g=2. The weighted reciprocal and squared reciprocal averages in the loss are 25/36 and 125/216. Thus Δ=1/6−7r²/36+71r³/108+O(r⁴).

## Scope against Dance–Silander

[LIT] The cited article is Christopher R. Dance and Tomi Silander, *Optimal Policies for Observing Time Series and Related Restless Bandit Problems*, JMLR 20(35):1–93 (2019), article identifier 17-185. Its scalar observation, mechanical-word, and restless-bandit indexability results are related to the independent relaxation. The coupled exact-quota claim here is not a direct consequence of scalar optimality or of indexability. [PROVED] Already at the independent optima, constant-gap-2 A occupies a whole parity class, and constant-gap-3 B visits both parities; they cannot be combined with one observation per slot. The proof above supplies a coupled combinatorial certificate rather than asserting that an index policy is optimal. [COND] No bibliographic priority is established: the literature queries did not verify priority for the particular coupled claim. No inference to unequal noise, other quotas, general restless-bandit policies, or aperiodic optimization is made.

## RESULTS
[PROVED] CONFIRMED: scalar split, reset defect decomposition, triple packing, score charges, exact local remainder and counts, positivity and uniqueness, independent benchmark and exact positive loss. No counterexample or proof gap found in the stated theorem.

## OBSTRUCTIONS
[PROVED] The explicit certificate first loses strict positivity through c_P as r rises; this does not imply an optimizer change. [COND] Different quota vectors, aperiodic schedules, and noise beyond the certificate require separate analysis.

## NEXT STEPS
[SPEC] If extending the result, target the P-weighted missing-transition/remainder charge first. Retain the exact periodic scope and do not infer novelty from this audit.
