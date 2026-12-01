# Template -> instances. Entry format: "P-slug q[>secondary]"
# P = paper number. Secondary template optional after '>'.
A = {}
def t(tid, *items):
    A[tid] = list(items)

# ---------------- PURE ----------------
t("differentiate-powers",
  "1-jun2018 4(a)(i)", "1-jun2019 1(a)", "1-jun2019 1(b)", "1-nov2020 1(a)", "1-specimen 1(a)",
  "1-specimen 1(b)", "1-nov2021 2", "2-jun2025 4(a)")
t("integrate-powers",
  "1-jun2018 4(b)", "1-jun2019 1(c)", "1-nov2020 1(b)", "1-specimen 5(a)", "1-specimen 5(b)(i)")
t("stationary-points-nature",
  "1-jun2018 4(a)(ii)", "1-jun2019 4(a)", "1-jun2023 6(b)", "1-jun2023 6(c)", "1-jun2024 5(a)",
  "1-jun2024 5(b)", "1-jun2024 5(c)", "1-specimen 4(a)", "1-specimen 4(b)", "1-jun2025 8>coord-geometry-lines",
  "2-nov2021 6(a)")
t("optimisation-context",
  "1-jun2026 6(a)", "1-jun2026 6(b)(i)", "1-jun2026 6(b)(ii)>stationary-points-nature", "2-nov2020 7(a)>indices-surds",
  "2-nov2020 7(b)", "2-nov2020 7(c)", "1-nov2021 5(b)")
t("first-principles",
  "1-jun2026 5(a)>binomial-expansion", "1-jun2026 5(b)", "2-jun2022 8(a)", "2-nov2021 4", "2-specimen 7")
t("tangent-normal-curve",
  "1-jun2019 7(a)", "1-jun2019 7(b)", "1-jun2023 4(b)", "2-jun2019 2(c)>complete-the-square", "2-jun2023 7(a)",
  "2-nov2020 3", "2-nov2021 8(a)", "2-specimen 8>circle-centre-radius", "2-jun2024 5(a)>exponential-equation",
  "2-jun2024 5(b)")
t("curve-from-gradient",
  "1-jun2022 5(a)", "1-jun2024 6>simultaneous-line-curve", "1-jun2026 8>simultaneous-line-curve", "2-nov2021 6(b)")
t("area-under-curve",
  "1-jun2023 5", "1-nov2020 5(c)", "1-specimen 5(b)(ii)", "2-nov2021 8(b)", "2-nov2021 8(c)")
t("integral-condition-find-unknown",
  "1-jun2022 5(b)", "1-jun2025 2", "2-jun2023 8", "2-jun2018 8>area-under-curve", "2-jun2019 7>area-under-curve",
  "2-jun2025 7(b)>area-under-curve", "2-jun2022 8(b)>tangent-normal-curve", "2-jun2024 6>stationary-points-nature")
t("cubic-factor-theorem",
  "1-jun2019 3(a)(i)", "1-jun2019 3(a)(ii)", "1-jun2022 2(a)", "1-jun2022 2(b)", "1-specimen 6(a)",
  "2-nov2020 4(a)", "2-nov2020 4(b)", "2-nov2021 1", "2-jun2025 4(b)", "2-jun2025 4(c)>discriminant-roots")
t("polynomial-in-disguise",
  "1-jun2019 3(b)>cubic-factor-theorem", "1-specimen 6(b)>cubic-factor-theorem", "2-nov2020 4(c)(i)>exponential-equation",
  "1-jun2023 6(a)", "1-jun2025 1(b)", "1-nov2020 6(b)", "2-jun2022 2", "1-jun2024 7(a)", "1-jun2024 7(b)",
  "2-jun2025 8(a)", "2-jun2025 8(b)>exponential-equation", "1-jun2019 7(c)>exponential-equation")
t("discriminant-roots",
  "1-jun2018 2(i)", "1-specimen 7(c)", "2-jun2023 1", "2-jun2024 3(a)", "2-jun2019 8(b)>log-laws-equation")
t("line-meets-curve-discriminant",
  "1-jun2022 7(a)>circle-centre-radius", "1-jun2022 7(b)", "2-jun2018 5", "1-nov2021 9>tangent-normal-curve")
t("simultaneous-line-curve",
  "1-nov2020 7")
t("quadratic-inequality",
  "1-jun2018 2(ii)", "1-nov2020 6(a)", "1-specimen 7(b)", "2-jun2022 1", "2-jun2025 5", "2-jun2024 3(b)>discriminant-roots")
t("complete-the-square",
  "1-jun2025 3(a)", "2-jun2018 4(i)", "2-jun2018 4(ii)>discriminant-roots", "2-jun2018 4(iii)>discriminant-roots",
  "2-jun2019 2(a)", "2-jun2019 2(b)", "2-jun2024 1(a)", "2-nov2020 5(a)", "2-jun2025 7(a)")
t("inequality-region",
  "1-jun2022 3(c)", "2-jun2023 7(b)", "2-jun2024 1(b)", "2-nov2021 2")
t("graphical-solution-roots",
  "1-jun2022 3(a)", "1-jun2022 3(b)", "1-jun2026 2(a)", "1-jun2026 2(b)", "2-nov2020 2(b)", "1-nov2021 3(a)",
  "1-nov2021 3(c)", "1-jun2019 4(b)>stationary-points-nature")
t("curve-sketching",
  "1-jun2018 6(i)", "1-jun2018 6(ii)", "1-nov2020 5(a)", "1-nov2020 5(b)", "1-specimen 7(a)", "2-jun2019 3(a)",
  "2-nov2020 2(a)", "1-jun2026 3(a)", "1-jun2026 3(b)")
t("graph-transformations",
  "2-jun2018 2(i)", "2-jun2018 2(ii)", "2-jun2019 3(b)", "2-jun2019 3(c)", "2-jun2022 5(c)", "2-jun2023 5(a)",
  "2-jun2024 4(a)", "2-jun2024 4(b)", "2-jun2025 6(a)", "2-jun2025 6(b)>complete-the-square", "2-nov2020 5(b)",
  "2-specimen 1(a)(i)", "2-specimen 1(a)(ii)", "2-specimen 1(b)(i)", "2-specimen 1(b)(ii)", "1-nov2021 3(b)")
t("gradient-function-graph",
  "1-jun2023 3(a)", "1-jun2023 3(b)", "2-jun2022 5(a)(i)", "2-jun2022 5(a)(ii)", "2-jun2022 5(b)")
t("circle-centre-radius",
  "1-jun2019 2", "1-jun2025 3(b)", "2-jun2022 4", "2-nov2021 7(a)", "1-specimen 2(a)", "2-jun2023 6(e)", "2-jun2023 6(f)")
t("circle-tangent-geometry",
  "1-jun2018 8", "1-specimen 2(b)", "2-nov2020 6", "2-nov2021 7(b)", "1-jun2023 8", "1-jun2024 8")
t("coord-geometry-lines",
  "2-jun2025 1", "2-jun2024 8(a)", "2-jun2024 8(b)", "2-jun2024 8(c)", "2-jun2023 6(a)", "2-jun2023 6(b)",
  "2-jun2023 6(c)", "2-jun2023 6(d)", "1-specimen 3>triangle-trig-rules", "2-nov2021 3(a)")
t("triangle-trig-rules",
  "1-nov2021 1(a)", "1-nov2021 1(b)", "1-nov2021 1(c)", "2-jun2018 1(i)", "2-jun2018 1(ii)", "2-jun2024 2(a)",
  "2-jun2024 2(b)", "2-jun2025 3(a)", "2-jun2025 3(b)", "2-jun2025 3(c)", "2-nov2020 1(a)", "2-nov2020 1(b)",
  "1-jun2024 3", "1-jun2019 6(a)", "1-jun2019 6(b)>circle-tangent-geometry", "2-jun2022 7(b)", "2-jun2022 7(c)")
t("trig-equation-basic",
  "1-jun2018 3(i)", "1-jun2022 4(a)", "1-jun2023 1(b)", "1-nov2020 3(a)>trig-identity-quadratic")
t("trig-identity-quadratic",
  "1-jun2022 4(b)", "2-jun2018 7(i)", "2-jun2019 6(a)", "2-jun2019 6(b)>graphical-solution-roots", "2-nov2021 5(a)",
  "2-specimen 2")
t("trig-multiple-angle",
  "1-jun2018 3(ii)", "1-jun2025 4(b)", "2-jun2018 7(ii)>trig-identity-quadratic", "2-nov2021 5(b)>trig-identity-quadratic")
t("trig-identity-proof",
  "1-jun2023 1(a)", "1-jun2025 4(a)", "1-nov2020 3(b)")
t("trig-model-context",
  "2-jun2023 3(a)(i)", "2-jun2023 3(a)(ii)", "2-jun2023 3(b)", "2-jun2023 3(c)", "2-jun2024 7(a)(i)",
  "2-jun2024 7(a)(ii)", "2-jun2024 7(b)")
t("exponential-model-context",
  "1-jun2022 6(a)(i)", "1-jun2022 6(a)(ii)", "2-jun2018 6(i)", "2-jun2018 6(ii)", "2-jun2018 6(iii)", "2-jun2018 6(iv)",
  "2-jun2018 6(v)", "2-specimen 3(a)", "2-specimen 3(b)", "2-specimen 3(c)", "2-specimen 3(d)",
  "1-jun2026 7(a)", "1-jun2026 7(b)")
t("log-linearise-model",
  "1-jun2022 6(b)(i)", "1-jun2022 6(b)(ii)", "1-jun2022 6(b)(iii)", "1-nov2021 7(a)", "1-nov2021 7(b)",
  "2-specimen 5(a)", "2-specimen 5(b)", "2-specimen 5(c)>exponential-model-context")
t("log-laws-equation",
  "1-jun2024 1", "1-jun2025 6(a)", "1-jun2025 6(b)", "2-jun2019 8(a)", "2-jun2022 6(a)", "2-jun2022 6(b)",
  "2-jun2022 6(c)", "2-nov2020 4(c)(ii)")
t("exponential-equation",
  "1-jun2023 4(a)", "1-jun2025 1(c)", "1-nov2020 6(c)>log-laws-equation", "2-jun2023 5(b)>log-laws-equation")
t("indices-surds",
  "1-jun2018 1(i)", "1-jun2018 1(ii)", "1-jun2024 9", "1-jun2026 1(a)", "1-jun2026 1(b)", "2-jun2019 1",
  "2-jun2023 2", "2-jun2025 2", "1-jun2025 1(a)")
t("binomial-expansion",
  "1-jun2022 1", "1-jun2024 4(a)", "1-jun2025 5(a)", "1-jun2025 5(b)(i)", "1-jun2025 5(b)(ii)", "1-nov2020 4(a)",
  "1-nov2020 4(b)", "2-jun2019 4(a)", "2-jun2019 4(b)", "2-jun2023 4(a)", "2-jun2023 4(b)",
  "1-specimen 10(a)", "1-specimen 10(b)")
t("binomial-expansion-distribution-link",
  "1-jun2024 4(b)(i)", "1-jun2024 4(b)(ii)", "1-jun2022 9(a)(ii)", "1-nov2021 12(a)", "1-specimen 10(c)>binomial-probability")
t("proof-deduction-algebraic",
  "1-jun2018 5", "1-jun2019 5(b)", "1-nov2021 8(b)", "2-specimen 6(b)", "1-jun2023 7(a)(i)", "1-jun2023 7(a)(ii)",
  "1-jun2023 7(b)")
t("disproof-counterexample",
  "1-jun2019 5(a)", "1-nov2021 8(a)", "2-jun2022 3", "2-specimen 6(a)")
t("logic-connectives",
  "2-jun2018 3(i)", "2-jun2018 3(ii)", "2-jun2018 3(iii)")
t("proportion-model",
  "1-nov2021 6")
t("vectors-coordinates",
  "1-jun2024 2(a)", "1-jun2024 2(b)", "1-jun2024 2(c)", "1-nov2020 2(a)", "1-nov2020 2(b)", "1-jun2023 2(a)(i)",
  "1-jun2023 2(a)(ii)", "1-jun2023 2(b)", "1-jun2023 2(c)", "2-jun2019 5(a)", "2-jun2019 5(b)", "2-jun2019 5(c)",
  "2-specimen 4(a)", "2-specimen 4(b)", "1-nov2021 4(a)", "1-nov2021 4(b)", "1-jun2026 4(a)", "1-jun2026 4(b)(i)",
  "1-jun2026 4(b)(ii)", "1-jun2026 4(b)(iii)", "1-jun2026 4(b)(iv)", "2-jun2022 7(a)>triangle-trig-rules")
t("vectors-geometry-proof",
  "1-jun2018 7(a)(i)", "1-jun2018 7(a)(ii)", "1-jun2018 7(b)", "1-jun2025 7(a)", "1-jun2025 7(b)")
t("pure-model-criticise",
  "1-nov2021 5(a)", "1-nov2021 5(c)", "1-nov2021 5(d)>graph-transformations", "2-nov2020 7(d)", "2-nov2021 3(b)",
  "2-jun2022 6(d)>area-under-curve")

# ---------------- STATISTICS ----------------
t("ht-binomial-test",
  "1-jun2018 12", "1-jun2019 11(b)", "1-jun2022 9(b)", "1-jun2023 11(a)", "1-jun2023 11(b)", "1-jun2024 13(b)",
  "1-jun2025 12(a)", "1-jun2025 12(b)", "1-nov2020 10(a)", "1-nov2021 12(b)", "1-nov2021 12(c)", "1-specimen 12(a)",
  "1-jun2026 11(b)(i)")
t("binomial-model-validity",
  "1-jun2018 11(i)", "1-jun2019 11(a)", "1-jun2022 9(a)(i)", "1-jun2022 9(c)>sampling-methods", "1-jun2023 11(c)(i)",
  "1-jun2023 11(c)(ii)", "1-jun2024 13(c)", "1-jun2025 12(c)>sampling-methods", "1-nov2020 10(b)", "1-specimen 12(b)",
  "1-jun2026 11(b)(ii)>sampling-methods")
t("binomial-probability",
  "1-jun2018 11(ii)", "1-jun2018 11(iii)", "1-jun2026 11(a)")
t("discrete-distribution-combined",
  "1-jun2018 10(i)", "1-jun2018 10(ii)", "1-jun2022 11(a)(i)", "1-jun2022 11(a)(ii)", "1-jun2022 11(b)",
  "1-nov2020 11(a)", "1-nov2020 11(b)", "1-nov2021 13(a)", "1-nov2021 13(b)", "1-specimen 9", "1-jun2025 11",
  "1-jun2026 9(a)", "1-jun2026 9(b)", "1-jun2026 9(c)")
t("venn-two-way-conditional",
  "1-jun2019 12", "1-jun2023 9(a)", "1-jun2023 9(b)", "1-jun2024 10(a)", "1-jun2024 10(b)", "1-jun2024 10(c)",
  "1-nov2021 10(a)", "1-nov2021 10(b)(i)", "1-nov2021 10(b)(ii)")
t("sampling-methods",
  "1-jun2018 9(i)", "1-jun2018 9(ii)", "1-jun2024 13(a)", "1-nov2021 10(c)(i)", "1-nov2021 10(c)(ii)",
  "1-specimen 8(a)", "1-specimen 8(b)")
t("histogram",
  "1-jun2019 8(a)", "1-jun2019 8(b)", "1-jun2023 10(a)", "1-jun2023 10(d)", "1-nov2020 8(a)", "1-nov2020 8(b)",
  "1-jun2026 10(a)")
t("summary-statistics",
  "1-jun2019 9(a)", "1-jun2019 9(b)", "1-jun2019 9(c)", "1-jun2023 10(b)(i)", "1-jun2023 10(b)(ii)",
  "1-jun2024 11(a)(i)", "1-jun2024 11(a)(ii)", "1-jun2024 11(b)", "1-jun2022 8(b)", "1-jun2026 10(b)",
  "1-jun2026 10(c)", "1-jun2025 9(c)")
t("outliers-check",
  "1-jun2023 10(c)>summary-statistics", "1-jun2025 9(d)", "1-jun2025 9(e)>scatter-correlation")
t("scatter-correlation",
  "1-jun2022 8(a)", "1-jun2025 9(a)", "1-jun2025 9(b)", "1-jun2023 12(a)", "1-jun2023 12(b)", "1-jun2023 12(c)",
  "1-nov2021 11(c)(i)", "1-nov2021 11(c)(ii)", "1-nov2021 11(d)", "1-specimen 11(a)", "1-specimen 11(b)",
  "1-nov2020 9(e)>lds-table-claims")
t("lds-age-cohort-projection",
  "1-jun2018 13(iv)", "1-jun2022 10(c)", "1-jun2022 10(d)", "1-jun2024 12(a)", "1-jun2024 12(b)", "1-jun2024 12(c)(i)",
  "1-jun2024 12(c)(ii)", "1-jun2024 12(d)", "1-jun2026 12(b)", "1-jun2026 12(c)", "1-jun2026 12(d)",
  "1-nov2021 11(a)", "1-nov2021 11(b)(i)", "1-nov2021 11(b)(ii)>scatter-correlation")
t("lds-table-claims",
  "1-jun2018 13(i)", "1-jun2018 13(ii)", "1-jun2018 13(iii)", "1-jun2019 10(a)", "1-jun2019 10(b)", "1-jun2019 10(c)",
  "1-jun2022 10(a)", "1-jun2022 10(b)", "1-jun2025 10(a)", "1-jun2025 10(b)", "1-jun2025 10(c)", "1-jun2025 10(d)",
  "1-jun2026 12(a)(i)", "1-jun2026 12(a)(ii)", "1-nov2020 9(a)", "1-nov2020 9(b)", "1-nov2020 9(c)", "1-nov2020 9(d)",
  "1-specimen 13(a)", "1-specimen 13(b)(i)", "1-specimen 13(b)(ii)")

# ---------------- MECHANICS ----------------
t("connected-particles-pulley",
  "2-jun2018 10(i)", "2-jun2019 11(a)", "2-jun2019 11(b)", "2-jun2022 12(a)", "2-jun2022 12(b)", "2-jun2023 11(a)",
  "2-jun2023 11(b)", "2-jun2024 10(a)", "2-jun2025 11(a)", "2-jun2025 11(d)", "2-jun2025 11(e)")
t("string-breaks-then-suvat",
  "2-jun2018 10(ii)", "2-jun2019 11(c)", "2-jun2019 11(d)", "2-jun2019 11(e)", "2-jun2022 12(c)", "2-jun2023 11(c)",
  "2-jun2024 10(b)", "2-jun2024 10(c)", "2-jun2025 11(b)")
t("mechanics-model-assumptions",
  "2-jun2019 11(f)", "2-jun2022 12(d)", "2-jun2023 11(d)", "2-jun2024 10(d)", "2-jun2025 11(c)")
t("connected-bodies-in-line",
  "2-nov2020 9(a)", "2-nov2020 9(b)", "2-nov2020 9(c)", "2-nov2021 11(b)", "2-nov2021 11(c)")
t("vector-forces-equilibrium-n2l",
  "2-jun2019 9", "2-jun2022 9", "2-jun2024 9(a)", "2-jun2024 9(b)", "2-nov2020 8", "2-nov2021 9",
  "2-specimen 11(a)", "2-specimen 11(b)", "2-jun2018 9>kinematics-calculus")
t("suvat-constant-acceleration",
  "2-jun2022 10", "2-nov2021 11(a)", "2-specimen 11(c)", "2-jun2018 11(a)(i)", "2-jun2018 11(b)(i)", "2-jun2018 11(ii)")
t("vt-graph-journey",
  "2-jun2023 9(a)", "2-jun2023 9(b)", "2-jun2023 9(c)", "2-nov2021 10(a)", "2-nov2021 10(b)", "2-nov2021 10(c)",
  "2-nov2021 10(d)", "2-specimen 9(a)", "2-specimen 9(b)")
t("two-bodies-meet-overtake",
  "2-nov2020 11(a)", "2-nov2020 11(b)", "2-nov2020 11(c)>stationary-points-nature", "2-jun2025 10(a)>vt-graph-journey",
  "2-jun2025 10(b)>vt-graph-journey", "2-jun2024 11(a)>kinematics-calculus", "2-jun2024 11(b)>cubic-factor-theorem")
t("kinematics-calculus",
  "2-jun2019 10(a)", "2-jun2019 10(b)", "2-jun2022 11(a)", "2-jun2022 11(b)", "2-jun2023 10(a)", "2-jun2025 9(a)",
  "2-jun2025 9(b)", "2-jun2025 9(c)", "2-nov2020 10(a)", "2-nov2021 12", "2-specimen 10(a)", "2-specimen 10(b)",
  "2-specimen 10(c)", "2-specimen 10(d)", "2-jun2018 11(iii)")
t("kinematics-total-distance",
  "2-jun2022 11(c)", "2-jun2023 10(b)", "2-jun2023 10(c)", "2-nov2020 10(b)", "2-nov2020 10(c)")
