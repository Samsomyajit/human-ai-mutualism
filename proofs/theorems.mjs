export const theorems = [
  {
    "id": "4.1",
    "kind": "Theorem",
    "title": "Exact pooling and participation frontier",
    "source": "Main text §4 · manuscript pp. 11–12",
    "topic": "fallback",
    "assumptions": [
      "Two domains choose autonomous shares a₁,a₂ ∈ [0,A] with a common ceiling A>0 and per-unit net task benefit β>0.",
      "Verification investment v provides kv units of trained fallback at cost cv, with k,c>0; p=c/k.",
      "The two declared outage scenarios require recovered workloads (a₁,γa₂) and (γa₁,a₂), with 0≤γ≤1. A shared pool can transfer trained capacity between domains without delay or loss; separate reserves are non-transferable.",
      "Partners have proper-coalition outside-option floors v̄(C), summarized by the balanced participation requirement B in Eq. (9)."
    ],
    "statement": "V_P=A[2\\beta-(1+\\gamma)p]_+,\\qquad V_L=2A[\\beta-p]_+,\\qquad [x]_+=\\max\\{x,0\\}. (10)\n\nV_P\\ge V_L, with a strict gain exactly when \\gamma<1 and \\beta>(1+\\gamma)p/2. In particular, if (1+\\gamma)p/2<\\beta\\le p, the pooled architecture earns positive net value while the local architecture earns zero and can choose zero deployment. At \\beta=p, positive local shares also attain zero net value.\n\nFor a fixed balanced participation requirement B, a pooled fixed-transfer partnership exists iff V_P\\ge B; a local partnership exists iff V_L\\ge B. A pooling-only partnership exists precisely when V_L<B\\le V_P.",
    "proof": "Since investment is costly, a pooled planner sets v to the smallest feasible value. The worst-case recovered load has the identity\n\\[\n\\max\\{a_1+\\gamma a_2,\\gamma a_1+a_2\\}\n=\\frac{1+\\gamma}{2}(a_1+a_2)+\\frac{1-\\gamma}{2}|a_1-a_2|. \\tag{12}\n\\]\nAt a fixed total share, a balanced choice a₁=a₂ minimizes the second term and is feasible because the domains have equal ceilings. If the coefficient \\beta-(1+\\gamma)p/2 is positive, the pooled planner sets both shares to A; if negative, it sets both to zero. This proves V_P. A local planner separately maximizes (\\beta-p)a_i, proving V_L. For \\gamma<1, the pooled per-unit cost is strictly below the local cost; comparing the piecewise values gives the stated strict-gain condition. The participation statements follow from the balanced-transfer theorem, applied to the same transferable net value in each architecture.",
    "interpretation": "The result isolates when transferable reserve capacity creates value that separately optimized local reserves cannot create. The advantage closes at a fully common outage (γ=1), because pooling then cannot diversify the declared workload scenarios.",
    "limitations": "The theorem does not identify outage probabilities, worker skill dynamics or the real cost of making capacity portable. If establishing the pool requires a fixed cost F, its conditional net value is V_P−F and the best value with an option to abstain is [V_P−F]_+. A common upstream service can make γ close to one; a pool that exists only on an organization chart does not satisfy the transferability assumption. Outage drills and independent capability tests are needed before treating the threshold as a deployment recommendation.",
    "related": [
      "6.1",
      "A.1",
      "C.8",
      "C.16"
    ]
  },
  {
    "id": "6.1",
    "kind": "Theorem",
    "title": "Joint robust feasibility certificate",
    "source": "Main text §6 · manuscript pp. 16–17",
    "topic": "participation",
    "assumptions": [
      "The physical feasible set is P_R={z:Az≤b, Ez=e}, is bounded, and the finite scenario set is nonempty.",
      "The finite player set N (workers, firm and provider in the application) has at least two members.",
      "Scenario s has net transferable surplus S_s(z)=c_sᵀz−K_s; t*=max_{z∈P_R} min_s S_s(z).",
      "A fixed unrestricted transfer vector y is chosen before the scenario is known, must meet every proper-coalition floor v̄(C)=max_s v_s(C), and must sum to t."
    ],
    "statement": "(i) P_R is nonempty iff there do not exist \\lambda\\ge0 and unrestricted \\nu such that\n\\[\n\\lambda^\\top A+\\nu^\\top E=0,\\qquad \\lambda^\\top b+\\nu^\\top e<0.\n\\]\n(ii) At fixed t, transfers meeting all proper-coalition floors and summing to t exist iff\n\\[\n\\sum_{\\emptyset\\ne C\\subsetneq N}\\alpha_C\\bar v(C)\\le t \\tag{18}\n\\]\nfor every nonnegative balanced collection satisfying \\sum_{C\\ni i}\\alpha_C=1 for each i∈N.\n(iii) A joint robust deployment and fixed transfer exist iff the deployment test in (i) passes and t* is at least the maximum left side of (18). Positive net joint gain additionally requires t*>0.",
    "proof": "For (i), if z is feasible then\n\\[\n0=\\lambda^\\top Az+\\nu^\\top Ez\\le\\lambda^\\top b+\\nu^\\top e,\n\\]\ncontradicting a strict negative certificate. The reverse implication is Farkas’ alternative for mixed affine inequalities and equalities.\n\nFor necessity in (ii), multiply each coalition floor by \\alpha_C and sum. Balance gives\n\\[\n\\sum_C\\alpha_C y(C)=\\sum_i y_i=t.\n\\]\nFor sufficiency, minimize \\sum_i y_i over unrestricted transfers subject to the coalition floors. Its linear-programming dual maximizes \\sum_C\\alpha_C\\bar v(C) over balanced \\alpha\\ge0. The primal is feasible and bounded below, so strong duality applies. If its minimum is below t, increase a transfer to reach total t while preserving every lower bound.\n\nFor (iii), boundedness and continuity give an optimizer for t* whenever P_R is nonempty. Necessity follows from (ii) with t≤t*; sufficiency follows by selecting that optimizer and its feasible transfer. The optional gain condition is immediate.",
    "interpretation": "The certificate separates two different failure modes: the physical deployment constraints may be infeasible, or the deployment may be feasible while the parties’ outside-option floors cannot all be met. For finite affine scenarios, the checks reduce to linear programs.",
    "limitations": "The result is conditional on credible uncertainty sets, transferable surplus and unrestricted transfers. It does not allow state-contingent renegotiation. Legal, contractual or distributional restrictions must be added to the transfer program; the simple balanced condition alone then no longer suffices.",
    "related": [
      "4.1",
      "A.1",
      "C.11"
    ]
  },
  {
    "id": "A.1",
    "kind": "Theorem",
    "title": "Exact coordination and participation threshold",
    "source": "Appendix A · manuscript pp. 29–30",
    "topic": "fallback",
    "assumptions": [
      "Autonomous share a∈[0,A], trained fallback q and verification investment v satisfy 0≤q≤a, q≤kv and residual outage exposure a−q≤r.",
      "k>0, 0≤r<A, and enough budget is available for v≤(A−r)/k.",
      "In scenario s, each autonomous unit adds net benefit b_s>0; β=min_s b_s. Verification costs cv with c>0.",
      "The reduced model has no unmodelled fixed cost and uses the balanced outside-option requirement B from Eq. (9) for fixed three-party transfers."
    ],
    "statement": "The joint robust optimum is\n\\[\nT_J=\\beta r+\\max\\{0,(\\beta-c/k)(A-r)\\}. \\tag{19}\n\\]\nIf \\beta>c/k, a maximizer is (a,q,v)=(A,A-r,(A-r)/k); if \\beta<c/k, one is (r,0,0). At equality every a∈[r,A], with q=a−r and v=(a−r)/k, is optimal.\n\nA policy that irreversibly chooses the cheapest verification investment before considering task value selects v=0 and attains only T_S=\\beta r. The exact coordination value is max{0,(\\beta-c/k)(A-r)}. A robust fixed-transfer partnership exists at the joint optimum iff T_J≥B. When B>\\beta r, this is equivalent to\n\\[\n\\beta>c/k,\\qquad (\\beta-c/k)(A-r)\\ge B-\\beta r. \\tag{20}\n\\]",
    "proof": "At fixed a, positive verification cost makes the least feasible fallback and investment optimal:\n\\[\nq=(a-r)_+,\\qquad v=(a-r)_+/k.\n\\]\nRobust surplus is therefore\n\\[\n\\beta a-(c/k)(a-r)_+.\n\\]\nIt rises with a on [0,r] and has slope \\beta-c/k on [r,A]. This proves the maximizers and Eq. (19). With v=0, q=0 and the outage constraint restricts a≤r, proving T_S. The fixed-transfer statement follows from the balanced dual condition; substituting the frontier yields Eq. (20) when B>\\beta r.",
    "interpretation": "The result gives a decision sequence: measure a conservative task-value bound β, the verified conversion rate k, real cost c, capability ceiling A, tolerated exposure r and parties’ outside options. Expand beyond r only when the worst-case marginal value exceeds c/k, then check whether the additional value covers the participation gap.",
    "limitations": "The comparison is deliberately to a specified irreversible, myopic investment rule. An informed sequential planner that anticipates future benefits can choose the same investment as the joint optimizer. All numerical examples in the manuscript are hypothetical assumptions, not estimates.",
    "related": [
      "4.1",
      "6.1",
      "C.5"
    ]
  },
  {
    "id": "C.1",
    "kind": "Theorem",
    "title": "Conditional economic allocation",
    "source": "Appendix C.1 · manuscript p. 36",
    "topic": "allocation",
    "assumptions": [
      "X⊆Z is nonempty, closed and convex, and is contained in the bounded product of task simplices.",
      "C=Cᵀ≻0, R=Rᵀ⪰0, and b,d are fixed.",
      "The conditional social objective is W(z)=(b−d)ᵀz−½zᵀ(C+R)z, as in Eq. (28)."
    ],
    "statement": "Let M=C+R and g=b−d. W has a unique maximizer z^w∈X satisfying\n\\[\n[g-Mz^w]^\\top(z-z^w)\\le0\\quad\\forall z\\in X. \\tag{39}\n\\]\nFor every z∈X,\n\\[\nW(z^w)-W(z)\\ge\\frac12\\lambda_{\\min}(M)\\|z-z^w\\|^2.\n\\]",
    "proof": "Step 1: compactness and curvature. Write M=C+R and g=b−d. The set is compact because it is closed and contained in a bounded product of simplices. Continuity yields existence by Weierstrass. For any nonzero v, vᵀMv≥vᵀCv>0. The Hessian is −M≺0, so W is strictly concave and the maximizer is unique.\n\nStep 2: first-order necessity. For any feasible z, the segment z^w+t(z−z^w) belongs to X for 0≤t≤1. Its right derivative at t=0 cannot be positive. Since the derivative equals (g−Mz^w)ᵀ(z−z^w), this yields Eq. (39).\n\nStep 3: sufficiency and quantitative gap. For any feasible z the exact quadratic expansion is\n\\[\nW(z)=W(z^w)+(g-Mz^w)^\\top(z-z^w)-\\tfrac12(z-z^w)^\\top M(z-z^w). \\tag{40}\n\\]\nThe linear term is nonpositive by Eq. (39), giving sufficiency and the stated bound.",
    "interpretation": "The variational inequality is the constrained first-order condition. Positive curvature makes it sufficient and gives a quantitative welfare gap away from the unique optimum.",
    "limitations": "This is a fixed-state quadratic result. The manuscript does not claim that the full multiscale system is globally stable or jointly concave. Additional capability, network or cross-task constraints introduce their own multipliers; coordinatewise clipping of the unconstrained solution generally changes the optimality conditions.",
    "related": [
      "C.2",
      "C.3",
      "C.4",
      "C.5",
      "C.14"
    ]
  },
  {
    "id": "C.2",
    "kind": "Theorem",
    "title": "Globally convergent conditional adaptation",
    "source": "Appendix C.1 · manuscript pp. 36–37",
    "topic": "allocation",
    "assumptions": [
      "X is a nonempty closed convex feasible set and the initial allocation z₀ is feasible.",
      "M is symmetric positive definite, g is fixed, and the projected-gradient step size satisfies 0<α<2/λ_max(M)."
    ],
    "statement": "The projected-gradient update\n\\[\nz_{t+1}=\\operatorname{Proj}_X\\big[z_t+\\alpha(g-Mz_t)\\big] \\tag{41}\n\\]\nconverges geometrically to z^w. Specifically,\n\\[\n\\|z_{t+1}-z^w\\|\\le q\\|z_t-z^w\\|,\\qquad\nq=\\max_i|1-\\alpha\\lambda_i(M)|<1.\n\\]",
    "proof": "Step 1: fixed-point characterization. A point p=Proj_X(u) is characterized by (u−p)ᵀ(z−p)≤0 for every z∈X. Taking u=z^w+α∇W(z^w) recovers Eq. (39), hence z^w is a fixed point.\n\nStep 2: nonexpansive projection. For p=Proj_X(u) and q₀=Proj_X(v), apply the characterization with z=q₀ and z=p, respectively, then add. This yields\n\\[\n\\|p-q_0\\|^2\\le(u-v)^\\top(p-q_0)\\le\\|u-v\\|\\|p-q_0\\|.\n\\]\nThus projection is nonexpansive. Taking differences, applying this property and diagonalizing the symmetric matrix M yields\n\\[\n\\|z_{t+1}-z^w\\|\\le\\|(I-\\alpha M)(z_t-z^w)\\|\n\\le\\max_i|1-\\alpha\\lambda_i(M)|\\,\\|z_t-z^w\\|. \\tag{42–43}\n\\]\n\nStep 3: spectral contraction. Since M is symmetric positive definite, its eigenbasis is orthonormal. The operator norm of I−αM is the largest absolute eigenvalue. Every eigenvalue is positive and the step-size condition makes each factor strictly less than one. Induction gives the geometric bound.",
    "interpretation": "The theorem provides a stable projected update for a fixed conditional objective and feasible set. The manuscript also gives a continuous-time projected-flow interpretation.",
    "limitations": "This is a fixed-state theorem. Time-varying objectives and feasible sets require tracking-error or robust-control bounds; the contraction result alone does not establish stability of the complete dynamic economy.",
    "related": [
      "C.1",
      "C.5",
      "C.14"
    ]
  },
  {
    "id": "C.3",
    "kind": "Proposition",
    "title": "One-dimensional private–social wedge",
    "source": "Appendix C.2 · manuscript p. 37",
    "topic": "incentives",
    "assumptions": [
      "a∈[0,1], P(a)=ba−ca²/2 and W(a)=(b−d)a−(c+r)a²/2.",
      "c>0, r≥0; for the ordering result b,d≥0."
    ],
    "statement": "The unique maximizers are\n\\[\na^p=\\operatorname{clip}_{[0,1]}(b/c),\\qquad\na^w=\\operatorname{clip}_{[0,1]}((b-d)/(c+r)).\n\\]\nIf b,d≥0, then a^w≤a^p. If both solutions are interior,\n\\[\na^p-a^w=\\frac{br+cd}{c(c+r)},\\qquad\nW(a^w)-W(a^p)=\\tfrac12(c+r)(a^p-a^w)^2. \\tag{44}\n\\]",
    "proof": "Step 1: stationary points and endpoints. The derivatives are P′(a)=b−ca and W′(a)=b−d−(c+r)a. Their second derivatives are strictly negative, so the clipped stationary points are the unique maxima on [0,1].\n\nStep 2: direction of the wedge. Under b,d≥0, (b−d)/(c+r)≤b/c and clipping preserves order. For interior solutions,\n\\[\n\\frac bc-\\frac{b-d}{c+r}\n=\\frac{b(c+r)-c(b-d)}{c(c+r)}\n=\\frac{br+cd}{c(c+r)}.\n\\]\n\nStep 3: welfare gap. The identity W(a)=W(a^w)−(c+r)(a−a^w)^2/2 follows by expanding the square and using (c+r)a^w=b−d. Substituting a=a^p proves the result.",
    "interpretation": "The private choice omits the marginal externality d and the shared-risk curvature r. Under the stated sign restrictions, the social optimum is no more autonomous than the private optimum in this scalar reduction.",
    "limitations": "An interior optimum requires 0<b−d<c+r; it is not a universal prediction. A beneficial externality d<0 can reverse the wedge. In the multidimensional problem, cross terms and the task simplex can cause individual shares to rise even if total welfare improves. Componentwise over-automation is not guaranteed.",
    "related": [
      "C.1",
      "C.4"
    ]
  },
  {
    "id": "C.4",
    "kind": "Proposition",
    "title": "Marginal externality implementation",
    "source": "Appendix C.2 · manuscript pp. 37–38",
    "topic": "incentives",
    "assumptions": [
      "The private and social objectives share the same convex feasible set.",
      "C=Cᵀ≻0, R=Rᵀ⪰0, and the conditional social maximizer z^w is known.",
      "The linear charge can be enforced and the relevant marginal externalities are observable to the representative decision-maker."
    ],
    "statement": "Define the linear charge vector\n\\[\nt=d+Rz^w.\n\\]\nA representative firm maximizing P(z)−tᵀz selects z^w. The nonlinear total charge\n\\[\nT(z)=d^\\top z+\\tfrac12 z^\\top Rz\n\\]\nmakes its objective identical to W.",
    "proof": "Step 1: align marginal incentives. At z^w,\n\\[\n\\nabla(P-t^\\top z)=b-Cz^w-d-Rz^w=\\nabla W(z^w).\n\\]\n\nStep 2: preserve constrained optimality. Both objectives share the same feasible set, so the variational inequality in Theorem C.1 is identical at z^w. The Hessian of the charged private objective is −C≺0, making its maximizer unique.\n\nStep 3: nonlinear charge. Subtracting T(z) from P(z) recovers W(z) identically. For the scalar example, t*=d+ra^w gives t*=0.547826 for the parameters in Experiment 1. The private charged first-order condition then yields (b−t*)/c=a^w.",
    "interpretation": "The result shows how a calibrated marginal charge can align a representative private decision with the conditional social optimum. The nonlinear total charge reproduces the social objective exactly.",
    "limitations": "This is an implementation result with full information, enforceability and no transaction costs, not a recommendation for a universal automation tax. Negative charges are subsidies. Multi-firm strategic interactions, common constraints, revenue recycling and incidence require additional modelling; a marginal charge on aggregate risk cannot be assigned mechanically to workers or AI providers.",
    "related": [
      "C.1",
      "C.3"
    ]
  },
  {
    "id": "C.5",
    "kind": "Theorem",
    "title": "Skill preservation under fixed shares",
    "source": "Appendix C.3 · manuscript p. 38",
    "topic": "capability",
    "assumptions": [
      "Independent capability H∈[0,1] follows Eq. (31): Ḣ=η(m+κh)(1−H)−(δ_H+μa)H.",
      "η>0, κ≥0, δ_H≥0 and μ≥0. For fixed shares, L=η(m+κh), Q=δ_H+μa and L+Q>0.",
      "The target capability floor satisfies H_min∈(0,1). For the time-varying statement, shares are piecewise continuous and the viability inequality holds at all times."
    ],
    "statement": "The interval [0,1] is invariant and the unique fixed-share equilibrium is\n\\[\nH^*=\\frac{L}{L+Q},\\qquad\nH(t)=H^*+(H(0)-H^*)e^{-(L+Q)t}.\n\\]\nThe condition H^*≥H_min is equivalent to\n\\[\n(1-H_{\\min})\\eta(m+\\kappa h)\\ge H_{\\min}(\\delta_H+\\mu a). \\tag{45}\n\\]\nIf this inequality holds at all times and H(0)≥H_min, then [H_min,1] is forward invariant.",
    "proof": "Step 1: invariance. At H=0 the vector field is L≥0; at H=1 it is −Q≤0.\n\nStep 2: solve the fixed-share ODE. Multiplication of Ḣ+(L+Q)H=L by e^{(L+Q)t} gives\n\\[\n\\frac{d}{dt}\\big(e^{(L+Q)t}H\\big)=Le^{(L+Q)t}.\n\\]\nIntegrating from zero to t gives\n\\[\nH(t)=H(0)e^{-(L+Q)t}+\\frac{L[1-e^{-(L+Q)t}]}{L+Q}.\n\\]\nThe stationary value and convergence follow.\n\nStep 3: capability threshold. Multiply H^*≥H_min by the positive denominator: L−H_min(L+Q)≥0, or (1−H_min)L≥H_min Q. At the lower boundary the vector field is therefore nonnegative. For time-varying coefficients, put y=H−H_min and write\n\\[\n\\dot y=-(L+Q)y+[(1-H_{\\min})L-H_{\\min}Q].\n\\]\nThe variation-of-constants formula has nonnegative initial and forcing terms, proving lower invariance directly. Apply the same argument to 1−H for the upper bound.",
    "interpretation": "Substituting m=1−h−a turns the capability floor into a linear half-space in task-allocation space. This makes it possible to combine the capability constraint with the convex allocation problem when the intersection is nonempty.",
    "limitations": "If the right-hand side of the explicit autonomous-share bound is negative, the target is infeasible at that hybrid share; clipping to zero alone is not sufficient. The learning and depreciation parameters are testable mechanisms. The theorem is not a mathematical proof that humans universally become less intelligent with AI.",
    "related": [
      "C.1",
      "C.2",
      "C.14"
    ]
  },
  {
    "id": "C.6",
    "kind": "Theorem",
    "title": "Two-layer positive feedback criterion",
    "source": "Appendix C.4 · manuscript pp. 39–40",
    "topic": "network",
    "assumptions": [
      "The linearized two-layer system is J=[[-A,B_f],[C_f,−D_f]] as in Eq. (38).",
      "A and D_f are nonsingular M-matrices; B_f and C_f are nonnegative, so J is Metzler.",
      "The loop operator is L_f=A⁻¹B_fD_f⁻¹C_f. The equilibrium formula is for constant forcing."
    ],
    "statement": "J is Hurwitz iff\n\\[\n\\rho(L_f)<1.\n\\]\nWhen this holds, the unique constant-forcing equilibrium is\n\\[\ne^*=(I-L_f)^{-1}A^{-1}(u_e+B_fD_f^{-1}u_f), \\tag{47}\n\\]\n\\[\nf^*=D_f^{-1}(u_f+C_fe^*). \\tag{48}\n\\]",
    "proof": "Step 1: eliminate the second layer. First solve the lower stationary equation for f and insert it into the upper one. This gives the equilibrium formula and its invertibility when ρ(L_f)<1.\n\nStep 2: positive-vector characterization. For stability, J is Metzler; a standard equivalent condition for a Metzler matrix to be Hurwitz is the existence of a vector v≫0 with Jv≪0. For completeness, Hurwitz implies\n\\[\nv=\\int_0^\\infty e^{Jt}\\mathbf 1\\,dt\\gg0,\\qquad Jv=-\\mathbf 1,\n\\]\nusing positivity of the semigroup. Conversely, scaling coordinates by diag(v) yields a Metzler matrix with strictly negative row sums. Gershgorin’s theorem places its spectrum in the open left half-plane.\n\nStep 3: sufficient condition. If ρ(L_f)<1, choose u_e=1 and u_f=1 and construct (e^*,f^*) by the equilibrium formula. The inverse (I−L_f)⁻¹=Σ_{k≥0}L_f^k is nonnegative, and A⁻¹1≫0, D_f⁻¹1≫0 because the inverse M-matrices have positive diagonal. Hence v=(e^*,f^*)≫0 and Jv=−1.\n\nStep 4: necessary condition. Conversely, if J is Hurwitz choose v=(x,y)≫0 with Jv=−1. Elimination gives\n\\[\nx=L_fx+A^{-1}(1+B_fD_f^{-1}1)>L_fx\n\\]\ncomponentwise. Scaling by diag(x) makes the maximum row sum of the nonnegative similar matrix strictly less than one. Thus ρ(L_f)<1.",
    "interpretation": "The criterion is a positive-system small-gain condition. If B_f=gB₀ and C_f=gC₀ for g≥0, the loop radius scales as g²ρ(A⁻¹B₀D_f⁻¹C₀), giving a threshold for this local linear reduction.",
    "limitations": "This is a local reduction, not a theorem of global collapse. The sign restrictions are essential; negative cross-layer effects can invalidate the positive-system criterion. Transient nonnormal amplification may matter below the spectral threshold, and the manuscript proposes estimating the economic and insecurity blocks rather than treating them as mechanically increasing with automation.",
    "related": [
      "C.13",
      "C.14"
    ]
  },
  {
    "id": "C.7",
    "kind": "Proposition",
    "title": "Symmetry-breaking pitchfork in a bounded feedback system",
    "source": "Appendix C.5 · manuscript p. 41",
    "topic": "dynamics",
    "assumptions": [
      "The signed two-state reduction is ė=−e+g tanh(f), ḟ=−f+g tanh(e), with g≥0.",
      "The states are signed deviations from a reference trajectory; the hyperbolic-tangent feedback is an analytical modelling choice."
    ],
    "statement": "For 0≤g≤1, Eq. (49) has only the equilibrium (0,0). For 0≤g<1 it is locally exponentially stable. For g>1 it has exactly three equilibria: the origin, which is a saddle, and (x_g,x_g), (−x_g,−x_g), both locally exponentially stable, where x_g>0 solves\n\\[\nx_g=g\\tanh x_g.\n\\]\nAs g↓1,\n\\[\nx_g^2\\sim \\frac{3(g-1)}{g}.\n\\]\nThe diagonal and antidiagonal are invariant.",
    "proof": "Step 1: symmetry and reduction. At equilibrium, e−f=g(tanh f−tanh e). Multiplying by e−f gives (e−f)²≤0 because tanh is increasing. Thus e=f=x. Substituting gives x=g tanh x. The diagonal is invariant by equality of the two derivatives, and the antidiagonal by oddness of tanh.\n\nStep 2: count roots. Let q_g(x)=g tanh x−x. If g≤1, |g tanh x|<|x| for x≠0, so no nonzero root exists. If g>1, q_g(0)=0, q′_g(0)=g−1>0, and q′′_g(x)=−2g sech²(x)tanh(x)<0 for x>0. Since q_g(g)<0, there is a unique positive root. Oddness gives its negative counterpart.\n\nStep 3: classify eigenmodes. At (x,x) the Jacobian has eigenvectors (1,1)ᵀ and (1,−1)ᵀ and eigenvalues −1±g sech²(x). At the origin these equal −1±g. For x=x_g>0, strict concavity implies g sech²(x_g)<g tanh(x_g)/x_g=1, so both eigenvalues are negative. The negative branch has the same Jacobian spectrum.\n\nStep 4: critical scaling. The positive root tends to zero as g↓1 by continuity, boundedness x_g<g and uniqueness of the root at g=1. Taylor expansion gives\n\\[\n0=(g-1)x_g-\\frac{g x_g^3}{3}+O(x_g^5).\n\\]\nDivide by x_g and rearrange to obtain the stated scaling. This establishes the supercritical pitchfork structure.",
    "interpretation": "The result describes a symmetry-breaking bifurcation in a bounded two-state feedback model: above the threshold, two stable nonzero equilibria emerge while the origin becomes a saddle.",
    "limitations": "The origin is nonhyperbolic at g=1, so its eigenvalues alone do not determine nonlinear stability. A signed negative branch is a lower-than-reference deviation, not negative psychological suffering. Real nonnegative stress measures require a baseline offset or another saturation model. This bifurcation is not evidence of chaos or a cascade.",
    "related": [
      "C.6",
      "C.17"
    ]
  },
  {
    "id": "C.8",
    "kind": "Proposition",
    "title": "Matched marginal failure, different systemic tail risk",
    "source": "Appendix C.6 · manuscript p. 42",
    "topic": "risk",
    "assumptions": [
      "N identical firms each fail with marginal probability p∈(0,1) in one period.",
      "The independent architecture has independent Bernoulli firm failures; the concentrated architecture has all firms relying on one provider and failing together, with no fallback."
    ],
    "statement": "Under independent failures, L has\n\\[\n\\mathbb E[L]=Np,\\qquad \\operatorname{Var}(L)=Np(1-p).\n\\]\nUnder a single common provider, L=NU with U∼Bernoulli(p), so\n\\[\n\\mathbb E[L]=Np,\\qquad \\operatorname{Var}(L)=N^2p(1-p).\n\\]\nFor 1≤k≤N, the common-provider tail is Pr(L≥k)=p, while the independent tail is\n\\[\n\\Pr(L\\ge k)=\\sum_{j=k}^{N}\\binom Njp^j(1-p)^{N-j}.\n\\]",
    "proof": "Step 1: independent topology. Write L=Σ_{i=1}^N U_i with U_i∼Bernoulli(p) independent. Then E[L]=Σ_i p=Np and Var(L)=Σ_i p(1−p)=Np(1−p). The distribution is binomial.\n\nStep 2: common topology. Write U_i=U for every i. Then L=NU, so E[L]=Np and Var(L)=N²p(1−p). The only values are zero and N. For 1≤k≤N, the event L≥k is exactly U=1. This yields the two tail formulas and variance ratio.",
    "interpretation": "The two architectures have the same firm-level marginal failure probability and the same expected number of failures, but different covariance and loss distributions. The variance ratio is N.",
    "limitations": "The common-provider tail is not higher at every threshold: for k=1, independent failures are more likely to produce at least one failure. Diversification is not a universal dominance claim. Loss severity, fallback, repair and upstream correlation matter; correlated or shifted validation trials invalidate the simple binomial confidence bound discussed in the manuscript.",
    "related": [
      "4.1",
      "C.16"
    ]
  },
  {
    "id": "C.9",
    "kind": "Proposition",
    "title": "Domain-specialization condition",
    "source": "Appendix C.7 · manuscript p. 43",
    "topic": "investment",
    "assumptions": [
      "x∈[0,1] is the fraction invested in domain-grounded systems; the remaining share 1−x goes to general foundations.",
      "Expected net returns are r_D,r_G; return variances are v_D,v_G; covariance is c_DG; mean–variance risk price γ>0.",
      "The return-difference variance v_D+v_G−2c_DG is strictly positive for the interior formula."
    ],
    "statement": "Under v_D+v_G−2c_{DG}>0, the optimal domain share is\n\\[\nx^*=\\operatorname{clip}_{[0,1]}\n\\left[\n\\frac{r_D-r_G+\\gamma(v_G-c_{DG})}\n{\\gamma(v_D+v_G-2c_{DG})}\n\\right]. \\tag{51}\n\\]\nA fully general-purpose portfolio is optimal when r_D−r_G≤−γ(v_G−c_DG); a fully domain portfolio is optimal when r_D−r_G≥γ(v_D−c_DG). Otherwise the optimum is interior.",
    "proof": "Step 1: curvature of portfolio risk. Expand the variance as\n\\[\nv_G+2(c_{DG}-v_G)x+(v_D+v_G-2c_{DG})x^2.\n\\]\nIts quadratic coefficient is the variance of the return difference, nonnegative for a valid covariance matrix.\n\nStep 2: marginal utility. Differentiate Eq. (50) to obtain\n\\[\nU'(x)=r_D-r_G+\\gamma(v_G-c_{DG})-\\gamma(v_D+v_G-2c_{DG})x.\n\\]\nThe derivative is strictly decreasing.\n\nStep 3: endpoint regimes. If U′(0)≤0, zero is optimal. If U′(1)≥0, one is optimal. Otherwise there is exactly one zero of the derivative in (0,1). Solving it yields Eq. (51).",
    "interpretation": "The result is a mean–variance capital-allocation rule for the reduced two-category portfolio. It makes the optimal domain share depend on relative returns, risk and covariance rather than assuming one category is always superior.",
    "limitations": "This is not proof that expert systems outperform general models. A matched-budget empirical comparison must estimate returns net of integration, compute, deployment, assurance and opportunity costs, as well as correlations. If the variance of the return difference is zero, the objective is affine and an endpoint or all portfolios may be optimal. Synergies and increasing returns can destroy concavity.",
    "related": [
      "C.15"
    ]
  },
  {
    "id": "C.10",
    "kind": "Proposition",
    "title": "Durability of cooperation",
    "source": "Appendix C.8 · manuscript p. 44",
    "topic": "cooperation",
    "assumptions": [
      "A symmetric infinitely repeated stage game has payoffs T>R>P>S.",
      "Monitoring is perfect and public, both parties share discount factor β, and the strategy is grim trigger: cooperate until a defection, then defect forever."
    ],
    "statement": "Mutual grim trigger is a subgame-perfect equilibrium if\n\\[\n\\beta\\ge\\frac{T-R}{T-P},\n\\]\nunder the stated stage game and monitoring.",
    "proof": "Step 1: continuation values. The cooperative value is\n\\[\nV_C=\\sum_{t=0}^{\\infty}\\beta^tR=\\frac{R}{1-\\beta}.\n\\]\nA unilateral defection obtains T now and P in every subsequent period, so\n\\[\nV_D=T+\\frac{\\beta P}{1-\\beta}.\n\\]\n\nStep 2: compare. Multiplication by 1−β>0 shows V_C≥V_D iff R≥(1−β)T+βP, or β≥(T−R)/(T−P).\n\nStep 3: punishment credibility. After defection, mutual defection is a stage Nash equilibrium because P>S. The one-shot deviation principle in this discounted repeated game gives subgame perfection. If the threshold fails, a one-period defection at the initial cooperation history is strictly profitable, so this strategy profile is not an equilibrium.",
    "interpretation": "The condition describes when the threat of future punishment can sustain cooperation in the stylized repeated partnership game.",
    "limitations": "The model represents bilateral partnership incentives, not agreements among competing firms to restrict output or coordinate employment decisions. Noisy monitoring, renegotiation, unequal bargaining power and finite contracts alter the threshold.",
    "related": [
      "C.11",
      "6.1"
    ]
  },
  {
    "id": "C.11",
    "kind": "Proposition",
    "title": "Contribution-based sharing in a convex cooperative game",
    "source": "Appendix C.8 · manuscript p. 44",
    "topic": "cooperation",
    "assumptions": [
      "The game is finite and transferable-utility, with v(∅)=0.",
      "The characteristic function v is supermodular for the core-membership conclusion."
    ],
    "statement": "The Shapley vector is efficient. If v is supermodular, the Shapley vector lies in the core. For player i,\n\\[\n\\phi_i=\\sum_{S\\subseteq N\\setminus\\{i\\}}\n\\frac{|S|!(|N|-|S|-1)!}{|N|!}\n[v(S\\cup\\{i\\})-v(S)]. \\tag{52}\n\\]",
    "proof": "Step 1: efficiency. For each permutation π, let P_i^π be the predecessors of player i and m_i^π=v(P_i^π∪{i})−v(P_i^π). Summing over players telescopes to v(N). Averaging uniformly over permutations gives the displayed Shapley formula and preserves efficiency.\n\nStep 2: coalitional rationality. Fix a coalition S. For any i∈S, P_i^π∩S⊆P_i^π, so supermodularity implies\n\\[\nm_i^\\pi\\ge v((P_i^\\pi\\cap S)\\cup\\{i\\})-v(P_i^\\pi\\cap S). \\tag{53}\n\\]\nSumming over i∈S telescopes in the induced order on S, giving Σ_{i∈S}m_i^π≥v(S). Averaging preserves this inequality for every S, including singleton coalitions. Hence the vector is in the core.",
    "interpretation": "Supermodularity makes each player’s marginal contribution grow as the set of existing partners grows. Averaging marginal contributions across all arrival orders then gives a core allocation.",
    "limitations": "Supermodularity is sufficient, not necessary. Positive total surplus alone does not guarantee a feasible or fair allocation; outside options and transfer feasibility are essential. Nontransferable outcomes such as autonomy, dignity and health should be separately protected.",
    "related": [
      "C.10",
      "6.1"
    ]
  },
  {
    "id": "C.12",
    "kind": "Proposition",
    "title": "Finite feasible withdrawal",
    "source": "Appendix C.10 · manuscript p. 46",
    "topic": "withdrawal",
    "assumptions": [
      "M=C+R≻0, g=b−d, and p=e_h−e_a, where e_h and e_a are the hybrid- and autonomous-share coordinate vectors.",
      "The starting point z∈X and z+εp∈X for every 0≤ε≤ε̄.",
      "Switching incurs cost sε+kε²/2 with s,k≥0."
    ],
    "statement": "The unique optimal withdrawal magnitude is\n\\[\n\\epsilon^*=\\operatorname{clip}_{[0,\\bar\\epsilon]}\n\\left[\n\\frac{p^\\top(g-Mz)-s}{p^\\top Mp+k}\n\\right]. \\tag{55}\n\\]\nFor ε̄>0, a strictly beneficial positive withdrawal exists iff pᵀ(g−Mz)>s.",
    "proof": "Step 1: admissible direction. Changing z by εp raises hybrid share by ε and lowers autonomous share by the same amount, so the human-only share stays fixed. The bounds on ε guarantee feasibility; in particular ε̄≤a_i.\n\nStep 2: exact surplus change. Symmetry of M gives\n\\[\nW(z+\\epsilon p)-W(z)=\\epsilon p^\\top(g-Mz)-\\frac{\\epsilon^2}{2}p^\\top Mp. \\tag{56}\n\\]\nAfter switching cost,\n\\[\n\\Delta(\\epsilon)=\\epsilon[p^\\top(g-Mz)-s]\n-\\frac{\\epsilon^2}{2}[p^\\top Mp+k]. \\tag{57}\n\\]\n\nStep 3: optimal step. Since p≠0 and M≻0, the coefficient pᵀMp+k is strictly positive. Differentiating Δ yields a strictly decreasing affine derivative and clipping its root gives the unique maximum. If the derivative at zero is positive, every sufficiently small positive feasible step increases surplus. If it is nonpositive, Δ(ε)<0 for every ε>0. This proves the equivalence.",
    "interpretation": "The result gives an exact finite intervention rule along the feasible direction that transfers task share from autonomous to hybrid work while holding human-only share fixed.",
    "limitations": "A failed safety constraint may require intervention even when short-run surplus change is negative; the hard constraint takes precedence. For uncertain marginal estimates, a margin on pᵀ(g−Mz)−s can prevent unnecessary switching. The reverse direction can justify renewed automation after performance or assurance improves.",
    "related": [
      "C.1",
      "C.5",
      "C.14"
    ]
  },
  {
    "id": "C.13",
    "kind": "Theorem",
    "title": "Uniform robust recovery by a common positive vector",
    "source": "Appendix C.11 · manuscript p. 47",
    "topic": "network",
    "assumptions": [
      "J(t) is locally bounded, measurable and Metzler for all t.",
      "There exists a constant Metzler Hurwitz matrix J̄ such that J(t)≤J̄ entrywise almost everywhere."
    ],
    "statement": "There exist v≫0 and ξ>0 such that every solution of ẋ=J(t)x satisfies\n\\[\n\\|x(t)\\|_{v,\\infty}\\le e^{-\\xi(t-t_0)}\\|x(t_0)\\|_{v,\\infty},\n\\qquad\n\\|x\\|_{v,\\infty}=\\max_i\\frac{|x_i|}{v_i}. \\tag{58}\n\\]\nFor additive forcing u(t), augment the bound by\n\\[\n\\int_{t_0}^{t}e^{-\\xi(t-\\tau)}\\|u(\\tau)\\|_{v,\\infty}\\,d\\tau.\n\\]",
    "proof": "Step 1: common certificate. Define\n\\[\nv=-\\bar J^{-1}\\mathbf 1=\\int_0^\\infty e^{\\bar Jt}\\mathbf 1\\,dt\\gg0,\n\\qquad\n\\xi=\\min_i 1/v_i>0.\n\\]\nPositivity of the semigroup and Hurwitz stability justify the integral. Thus J(t)v≤J̄v=−1≤−ξv.\n\nStep 2: diagonal similarity. Set V=diag(v) and y=V⁻¹x. The transformed matrix S(t)=V⁻¹J(t)V is Metzler, with row sums Σ_j S_ij(t)=(J(t)v)_i/v_i≤−ξ. At any index attaining ||y||∞, the upper Dini derivative of |y_i| is bounded by\n\\[\nS_{ii}|y_i|+\\sum_{j\\ne i}S_{ij}|y_j|+|(V^{-1}u)_i|\n\\le-\\xi\\|y\\|_\\infty+\\|V^{-1}u\\|_\\infty. \\tag{59}\n\\]\nThis also bounds the upper derivative of the maximum. The argument holds almost everywhere for the absolutely continuous solution.\n\nStep 3: integrate. Multiplying the scalar differential inequality by e^{ξt} and integrating yields Eq. (58) and the forced bound. No differentiability of the switching path is needed.",
    "interpretation": "For the two-layer model, an adverse comparison matrix can be built from upper bounds on positive coupling and lower bounds on recovery, while retaining the Metzler structure. This gives a conservative common certificate for changing network conditions.",
    "limitations": "The comparison can be conservative because extreme coefficients need not occur simultaneously. Credible uncertainty sets still have to be estimated. The theorem concerns the linear subsystem and does not by itself establish stability of the endogenous full economy.",
    "related": [
      "C.6",
      "C.14"
    ]
  },
  {
    "id": "C.14",
    "kind": "Theorem",
    "title": "Joint capability and spectral feasibility",
    "source": "Appendix C.12 · manuscript p. 48",
    "topic": "capability",
    "assumptions": [
      "Sector-specific skill parameters are fixed and nonnegative.",
      "The feedback multiplier is g_f(z)=g₀+ζā with g₀,ζ≥0 and ā=Σ_s ω_s a_s, where ω_s≥0 and Σ_sω_s=1.",
      "B_f=g_fB₀, C_f=g_fC₀ and r₀=ρ(A⁻¹B₀D_f⁻¹C₀)>0. The allowed loop-radius bound satisfies 0<r̄<1."
    ],
    "statement": "The set X satisfying the task simplices, sector-specific viability constraints of Theorem C.5 and ρ(L_f(z))≤r̄ is a closed convex polytope. If nonempty, it has a unique conditional welfare maximizer and projected gradient converges as in Theorem C.2. At every fixed feasible allocation the associated linear feedback matrix is Hurwitz. If recovery matrices are fixed and the same scalar multiplier bounds all realized couplings, the linear subsystem is uniformly exponentially stable under arbitrary measurable switching within X.",
    "proof": "Step 1: linearize the viability condition, not the dynamics. For each s, substituting m_s=1−h_s−a_s into Eq. (45) yields\n\\[\n(1-H_{\\min,s})\\eta_s(1-\\kappa_s)h_s+\n[(1-H_{\\min,s})\\eta_s+H_{\\min,s}\\mu_s]a_s\n\\le(1-H_{\\min,s})\\eta_s-H_{\\min,s}\\delta_{H,s}. \\tag{60}\n\\]\nThis is an affine half-space even when κ_s>1.\n\nStep 2: spectral reduction. Scalar multiplication gives\n\\[\n\\rho(L_f)=r_0(g_0+\\zeta\\bar a)^2.\n\\]\nSince the multiplier is nonnegative, the constraint is exactly g₀+ζā≤√(r̄/r₀), another affine half-space. If ζ=0 it is either always satisfied or infeasible. Intersecting with the bounded product of simplices gives the polytope.\n\nStep 3: optimize and certify. Apply Theorems C.1 and C.2 on the nonempty set. At each feasible point ρ(L_f)≤r̄<1, so Theorem C.6 applies. Under switching, choose the adverse matrix with multiplier √(r̄/r₀) and unchanged recovery matrices. It dominates all J(z) entrywise and is Hurwitz; apply Theorem C.13. This last assertion covers the linear subsystem, not the endogenous evolution of the complete economy.",
    "interpretation": "The result combines task simplices, capability-preserving half-spaces and a spectral safety margin in one convex feasible region. The associated conditional quadratic welfare problem then has a unique optimizer.",
    "limitations": "The simplification g_f(z)=g₀+ζā is a modelling hypothesis, not an empirical finding. A nonmonotone or matrix-valued feedback law can produce a nonconvex feasible set and invalidate the optimization conclusion. The switching claim covers the linear subsystem, not the complete nonlinear economy.",
    "related": [
      "C.1",
      "C.2",
      "C.5",
      "C.6",
      "C.13"
    ]
  },
  {
    "id": "C.15",
    "kind": "Proposition",
    "title": "Conditional capital overinvestment and realized loss",
    "source": "Appendix C.13 · manuscript p. 49",
    "topic": "investment",
    "assumptions": [
      "Investment scale K≥0, realized linear marginal value v>0, private diminishing returns q>0, private expectation premium χ≥0 and unpriced social risk or congestion r_K≥0.",
      "Private expected surplus is P_K(K)=(v+χ)K−qK²/2; realized social surplus is W_K(K)=vK−(q+r_K)K²/2."
    ],
    "statement": "The private and social choices are\n\\[\nK^p=\\frac{v+\\chi}{q},\\qquad K^w=\\frac{v}{q+r_K},\n\\]\nand\n\\[\nK^p-K^w=\\frac{q\\chi+r_K(v+\\chi)}{q(q+r_K)}\\ge0, \\tag{61}\n\\]\n\\[\nW_K(K^w)-W_K(K^p)=\\frac{q+r_K}{2}(K^p-K^w)^2. \\tag{62}\n\\]\nEquality holds iff χ=r_K=0.",
    "proof": "The objectives have second derivatives −q and −(q+r_K), both strictly negative. Their first derivatives vanish at the displayed positive scales. Subtracting the two fractions gives the nonnegative wedge, whose numerator is zero precisely under the stated conditions since v,q>0. Completing the square gives\n\\[\nW_K(K)=\\frac{v^2}{2(q+r_K)}-\\frac{q+r_K}{2}(K-K^w)^2,\n\\]\nproving the loss identity.",
    "interpretation": "The result gives a conditional wedge between a private investment choice that includes an expectation premium and a realized social choice that prices an unpriced risk or congestion term.",
    "limitations": "This is not a proof of an actual financial bubble. The premium is relative to realized net value; in a stochastic economy optimistic outcomes can be rational ex ante. A negative premium or positive investment spillover can reverse the direction. Future calibration must estimate returns, capacity utilization, financing and spillovers rather than impose positive coefficients.",
    "related": [
      "C.9"
    ]
  },
  {
    "id": "C.16",
    "kind": "Corollary",
    "title": "Independent provider groups",
    "source": "Appendix C.14 · manuscript p. 50",
    "topic": "risk",
    "assumptions": [
      "N firms are partitioned into G disjoint provider groups of sizes n₁,…,n_G, with Σ_g n_g=N.",
      "Each provider fails independently with common probability p and disables all firms in its group."
    ],
    "statement": "For the loss count L,\n\\[\n\\mathbb E[L]=Np,\\quad\n\\operatorname{Var}(L)=p(1-p)\\sum_g n_g^2,\\quad\n\\mathbb E[s^L]=\\prod_g(1-p+ps^{n_g}). \\tag{63}\n\\]\nFor fixed G dividing N, equal group sizes minimize variance, giving N²p(1−p)/G. For equal groups,\n\\[\n\\Pr(L\\ge k)=\\Pr[\\operatorname{Bin}(G,p)\\ge\\lceil kG/N\\rceil].\n\\]\nLower variance need not imply a smaller tail at every k.",
    "proof": "Write L=Σ_g n_gU_g for independent Bernoulli variables U_g. Add expectations and variances and multiply their probability-generating functions. Cauchy–Schwarz gives\n\\[\n\\left(\\sum_g n_g\\right)^2\\le G\\sum_g n_g^2,\n\\]\nwith equality exactly for equal sizes. For equal groups,\n\\[\nL=(N/G)\\sum_gU_g,\n\\]\nyielding the binomial tail. For a counterexample to uniform tail dominance take N=20, p=0.05, k=10. With one group the probability is 0.05; with two groups it is 1−(1−p)²=0.0975, despite halving the variance. This establishes the final assertion.",
    "interpretation": "Provider modularity changes the covariance structure of firm failures. Equal-sized independent provider groups minimize the variance of the total failed-firm count for fixed G and N.",
    "limitations": "The independence assumption is essential. With correlated provider failures the variance contains cross-covariance terms; positive upstream correlation may erase much of the apparent diversification benefit. Lower variance does not guarantee a lower exceedance probability at every threshold.",
    "related": [
      "C.8"
    ]
  },
  {
    "id": "C.17",
    "kind": "Theorem",
    "title": "Transverse Lyapunov exponents of a coupled-map network",
    "source": "Appendix C.15 · manuscript pp. 50–51",
    "topic": "dynamics",
    "assumptions": [
      "N identical local logistic maps F(x)=rx(1−x), with 0≤r≤4.",
      "W_N is a nonnegative symmetric row-stochastic matrix describing a connected undirected network; 0≤ε≤1 and K_ε=(1−ε)I+εW_N.",
      "The scalar synchronized orbit has a finite Lyapunov exponent λ₀=lim_{T→∞}T⁻¹Σ_{t=0}^{T−1}log|F′(s_t)|."
    ],
    "statement": "The cube [0,1]^N and synchronized manifold x=s\\mathbf1 are invariant. Let 1=ν₁>ν₂≥⋯≥ν_N≥−1 be the eigenvalues of W_N. The linear transverse mode j≥2 has exponent\n\\[\n\\lambda_j=\\lambda_0+\\log|1-\\epsilon+\\epsilon\\nu_j|. \\tag{65}\n\\]\nA zero mode multiplier gives exponent −∞. If all transverse exponents are negative, infinitesimal deviations transverse to that orbit decay exponentially in the asymptotic linear sense; if any is positive, the corresponding tangent perturbation grows asymptotically.",
    "proof": "Step 1: invariant set and synchronized dynamics. The logistic map maps [0,1] into [0,1]; K_ε is a nonnegative row-stochastic matrix. Thus each coordinate after the update is a convex combination of values in [0,1]. Since K_ε1=1, x_t=s_t1 implies x_{t+1}=F(s_t)1.\n\nStep 2: linearize along the orbit. The derivative of the vector update is\n\\[\nK_\\epsilon\\operatorname{diag}(F'(x_{1t}),\\ldots,F'(x_{Nt})).\n\\]\nOn the synchronized manifold it equals F′(s_t)K_ε. By symmetry, W_N=U diag(ν_j)Uᵀ for an orthogonal U with first column 1/√N. In coordinates δ_t=UΔx_t, the tangent equation becomes\n\\[\n\\delta_{j,t+1}=F'(s_t)(1-\\epsilon+\\epsilon\\nu_j)\\delta_{j,t}. \\tag{66}\n\\]\nThe first mode is longitudinal and the others are transverse.\n\nStep 3: iterate the scalar variational equation. For a nonzero initial mode and nonzero multiplier, the absolute growth factor after T steps is\n\\[\n|1-\\epsilon+\\epsilon\\nu_j|^T\\prod_{t=0}^{T-1}|F'(s_t)|.\n\\]\nTaking logs, dividing by T and passing to the assumed limit yields Eq. (65). If the multiplier is zero, the linear mode is annihilated after one step. The sign determines asymptotic exponential growth or decay. The longitudinal exponent is λ₀, independent of coupling. This establishes the result.",
    "interpretation": "The result separates longitudinal dynamics on the synchronized manifold from transverse perturbations across the network. Coupling topology changes the transverse Lyapunov exponents through the eigenvalues of W_N.",
    "limitations": "These are orbitwise linear statements, not uniform nonlinear basin guarantees. Synchronization of a chaotic trajectory is not evidence of chaos in stock prices or of a universal social effect. The manuscript explicitly notes that synchronization may improve coordination or create common-mode volatility depending on what the state measures.",
    "related": [
      "C.7"
    ]
  }
];
