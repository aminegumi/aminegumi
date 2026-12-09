# Portfolio engineering case studies

These case studies record observable repository features and verified automated checks. They are a starting point for the portfolio, not a claim of sole authorship or production readiness. Individual contributions, dates and screenshots must be confirmed before external presentation.

## 1. Linear Programming & Simplex Solver

[Repository](https://github.com/aminegumi/linear-programming-solver) · [Verification](https://github.com/aminegumi/linear-programming-solver/actions/runs/48316260910)

**Problem:** explore constrained linear optimization and intermediate simplex tableaux in an educational web interface.

**Approach:** a custom NumPy tableau algorithm with slack variables, pivot selection and a Django form. The reference solver is used for testing, not as the implementation.

```mermaid
flowchart LR
    A["Linear objective and constraints"] --> B["Django input validation"]
    B --> C["NumPy simplex tableaux"]
    C --> D["Solution and iterations"]
    E["SciPy HiGHS"] --> F["Objective and feasibility comparison"]
    C --> F
```

**Verified results:** 60 deterministic comparisons on 30 bounded feasible problems in 2, 3 and 5 dimensions, for max/min. Objective tolerance 1e-7; feasibility checked. Seven initial regression tests plus expanded reference and degeneracy checks.

**Limitations:** no general Phase I, numerical scaling and anti-cycling need work. Chromium now verifies the sample solution with objective 10. Genuine screenshots are retained in the [browser workflow artifact](https://github.com/aminegumi/linear-programming-solver/actions/runs/48318970133) for 30 days.

## 2. SQL Schema Generator

[Repository](https://github.com/aminegumi/sql-schema-generator) · [Verification](https://github.com/aminegumi/sql-schema-generator/actions/runs/48316330364)

**Problem:** translate structured French-language schema descriptions into SQL DDL.

**Approach:** JavaCC grammar, Java Swing UI, table/column representations and deterministic SQL generation. No LLM is used.

```mermaid
flowchart LR
    A["Schema DSL"] --> B["JavaCC parser"]
    B --> C["Table and column model"]
    C --> D["SQL DDL"]
    D --> E["MySQL 8.4"]
    E --> F["Constraint checks"]
```

**Verified results:** Java 17 compilation, parser smoke checks, actual MySQL execution, insertion and rejection of duplicate unique or null required values. Auto-increment checked. Other dialects and foreign keys not established. The Swing application also passed a desktop UI check, with a genuine screenshot in the [workflow artifact](https://github.com/aminegumi/sql-schema-generator/actions/runs/48319412242).

## 3. AI-Assisted Medication Adherence Platform

[Repository](https://github.com/aminegumi/ai-medication-adherence) · [AI service verification](https://github.com/aminegumi/ai-medication-adherence/actions/runs/48316584580)

**Problem:** educational exploration of adherence tracking and AI-assisted interactions.

**Approach:** Spring Boot backend, PostgreSQL, Angular and Flutter clients; fixed-weight adherence scoring and rule-based explanations; standalone Flask service with third-party ONNX facial-expression inference and an external LLM integration.

```mermaid
flowchart TD
    W["Angular clients"] --> B["Spring Boot API"]
    M["Flutter client"] --> B
    B --> D["PostgreSQL"]
    B --> R["Heuristic scoring and explanations"]
    P["Standalone Flask AI service"] --> O["Third-party ONNX inference"]
    P --> L["External LLM, server credential"]
```

The diagram represents component responsibilities, not a verified end-to-end deployment.

**Verified results:** four offline smoke tests pass with no live API key or webcam. The numerical scoring contract passes tests on 1,000 seeded vectors. A separate synthetic ML experiment uses a group-separated holdout (2,700 train / 900 test observations) and compares four baselines/models; logistic regression attained ROC-AUC 0.753366 under the simulated generator. See [benchmark results and provenance](https://github.com/aminegumi/ai-medication-adherence/blob/develop/ml-evaluation/reference-metrics.json). These are not clinical performance estimates.

**Limitations:** no clinical validation, no proven trained adherence predictor, no public deployment, frontend integration and licensing/privacy review outstanding. Spring Boot/PostgreSQL and the separate AI container passed isolated startup checks. Admin bootstrap is opt-in and password hashes are excluded from JSON. Authentication on develop remains simulated; an unmerged [migration draft](https://github.com/aminegumi/ai-medication-adherence/pull/119) adds expiring bearer sessions, reviewed ownership checks and a synthetic-only relay. Direct mobile provider calls remain disabled. Synthetic data only. Do not feature until credential rotation and confidentiality review are complete.

## 4. Hospital Management

[Repository](https://github.com/aminegumi/ai-hospital-management) · [Build verification](https://github.com/aminegumi/ai-hospital-management/actions/runs/48106191193)

**Problem:** educational hospital-management desktop application with an API-based chat feature.

**Approach:** JavaFX, JDBC/MySQL and a basic OpenAI API client. Maven verification on Java 23; credential configuration externalized and request serialization handled with Jackson.

**Verified result:** Maven verification passed. Live API, database connectivity and UI flows not verified. No clinical use or real patient records.

## Next portfolio evidence

- Download the verified Simplex and SQL Generator screenshot artifacts before expiration; capture other UIs using synthetic data.
- Confirm individual contributions and project dates.
- Record dependencies and reproducible commands.
- Document authorized, anonymized professional case studies only.
- Publish future AI engineering projects when implementation and evaluation are complete.
