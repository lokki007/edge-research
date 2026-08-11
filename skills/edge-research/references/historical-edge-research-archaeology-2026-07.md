# Historical Autoresearch Archaeology — 2026-07

Read-only review of the author's G: drive and Hermes history. This is evidence for the class-level rules in `SKILL.md`, not a runbook tied to one project.

## Corpus shape

- 124,399 non-generated files surveyed across 105+ Git repositories.
- 19 directories named for autoresearch.
- Raw traversal: 21 `results.tsv` files / 234 rows; excluding `$RECYCLE.BIN`: 20 / 230.
- Direct autoresearch-directory corpus: 17 ledgers / 197 rows; after removing the duplicated the project worktree: 16 unique ledgers / 183 rows.
- The earlier 195-row set is a curated analytical corpus, not the unqualified drive total.
- Explicit keep/discard acceptance in that curated corpus was 93.7%, a review signal for weak challenge sets or selective logging.
- `G:/experiments`: 30 prototype directories, 22 project-level README files, only 2 project-level RESULT files and 3 projects with obvious first-party test infrastructure.

## Strong patterns worth preserving

### Multi-objective prompt optimization

`G:/the project-2.0/output/autoresearch/the project-prompt-system-20260624-125617/`

Five disjoint branches optimized examples, schemas, offer rules, call graph, and retry consistency. Static checks ran every iteration; live model suites were reserved for meaningful candidates. Final synthesis moved quality 29/30 → 30/30 while reducing total tokens 71.2%, cost 55.8%, calls 35%, and average wall time 24.9%.

Important caveat: two of five scenarios became 51.1% and 34.9% slower. Aggregate gains must include per-case regression checks.

### Evidence ladder for a release contract

`G:/the project-2.0/autoresearch-the project2-release-contract/`

Combined a frozen scenario matrix with backend tests, UI semantic checks, authenticated live generations, exact-count checks, source-safety checks, and wrong-fit refusal. This is the strongest example of claim-matched evidence.

Its 0/120 baseline was deliberately weak and explicitly did not measure the original product. Treat such artifacts as synthetic negative controls, never as improvement baselines.

### Harness generations

`G:/Client/Brthe author Morris/autoresearch-brand-shopify-umbrella-plan/`

When the requested artifact changed from a conventional plan to an agent-executable goal package, the run started Generation 2 with a new 50-point harness. This is the correct response to contract drift.

Counterexample: `G:/the project-2.0/autoresearch-company-card-generation/results.tsv` expanded the maximum from 25 to 55 inside one ledger. That destroys cross-row comparability unless represented as separate generations.

### Real selection versus checklist completion

`G:/the project-2.0/autoresearch-the project-offer-8020/` compared materially different offer hypotheses and discarded weak ones. This is better selection pressure than a sequence where every small additive checklist mutation is kept.

`G:/the project-2.0/autoresearch-offer-snapshot-pages/results.tsv` contains 29 all-keep micro-passes with changing denominators and no comparable baseline. Useful implementation history, but not a valid optimization curve.

### Subjective copy harnesses

`G:/vicpthe authoro/autoresearch-landing/` and `autoresearch-contact/` used five skeptical personas with binary checks. They improved specificity and objection handling, but need an independent judge, holdouts, or downstream conversion evidence before a perfect score is trusted.

## Repeated failure modes

- User or agent asks to “make the baseline low,” encouraging a rigged curve.
- A synthetic weak baseline is reported as if it were the current product.
- Harness requirements or maximum score grow mid-ledger.
- Mandatory iteration counts continue after saturation instead of escalating the evaluation.
- Static rubrics claim visual, conversion, or production quality they cannot observe.
- High average performance hides severe per-input regressions.
- Near-universal keeps reveal weak exploration or incomplete discard logging.
- “Autoresearch” is confused with generic web research; one historical session completed 20 external searches and replanning rather than an eval-and-mutate loop. It did not fabricate a low numerical score, but it still measured no incumbent artifact.
- Prototype labs preserve code but rarely preserve a verdict or transferable lesson.

## Durable design implications

- Keep generic research gathering separate from autoresearch selection.
- Label baseline provenance and negative controls.
- Version evaluator generations immutably.
- Support lexicographic quality/safety/cost vectors.
- Permit isolated parallel mutation branches with final integrated verification.
- Require holdouts and negative controls after saturation.
- Add lightweight prototype harvest records: hypothesis, proof, result, lesson, continue/kill.
- Schedule a later outcome check when the claimed benefit depends on users, revenue, adoption, or escaped defects.
