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

[Repository](https://github.com/aminegumi/sql-schema-generator) · [Merged PR #6](https://github.com/aminegumi/sql-schema-generator/pull/6) · [Verification](https://github.com/aminegumi/sql-schema-generator/actions/runs/48352040305)

**Problem:** translate structured French-language schema descriptions into valid, dialect-specific SQL DDL.

**Approach:** JavaCC parser, semantic validation, stable dependency ordering, explicit foreign keys, MySQL/PostgreSQL emitters, Swing UI and command-line interface. No LLM is used.

```mermaid
flowchart LR
    A["Schema DSL"] --> B["JavaCC parser"]
    B --> C["Semantic validation"]
    C --> D["Dependency ordering"]
    D --> E["MySQL DDL"]
    D --> F["PostgreSQL DDL"]
    E --> G["Database integration checks"]
    F --> G
```

**Verified results:** all four CI jobs passed before merge, including 22 semantic/dialect checks, parser smoke tests, Swing UI validation and actual DDL execution on MySQL 8.4 and PostgreSQL 15. Both database jobs check generated identity columns, uniqueness, NOT NULL, date defaults and foreign-key enforcement. The verified run contains a desktop screenshot artifact (retention applies).

**Limitations:** deterministic restricted DSL, not natural-language Text-to-SQL. Three data types, references to unique or primary id columns, no composite keys or inter-table cycles, no schema migration or live database discovery.

## 3. AI-Assisted Medication Adherence Platform

[Repository](https://github.com/aminegumi/ai-medication-adherence) · [Consolidated migration](https://github.com/aminegumi/ai-medication-adherence/pull/119) · [Route policy](https://github.com/aminegumi/ai-medication-adherence/blob/develop/docs/route-policy.md)

**Problem:** educational exploration of adherence tracking, secure service integration and reproducible ML evaluation.

**Approach:** Spring Boot/PostgreSQL, Angular and Flutter clients; fixed-weight scoring and a separate group-held-out synthetic ML benchmark; expiring bearer sessions, explicit endpoint policies and database-backed resource ownership. An authenticated Java relay supports fixed synthetic engineering scenarios, offline by default. Historical Flask/ONNX inference code is retained for review, not active in the current demo.

```mermaid
flowchart TD
    C["Local browser demo"] --> S["Spring Security and route policy"]
    S --> B["Spring Boot services"]
    B --> D["PostgreSQL and ownership checks"]
    B --> R["Fixed-weight score"]
    B --> L["Synthetic-only LLM relay"]
    L --> F["Offline response or opt-in provider"]
    M["Independent synthetic ML benchmark"] --> E["Held-out metrics and CI artifacts"]
```

**Verified results:** 11 CI jobs passed before merge; 37 targeted Java tests verify the 95-route inventory and authorization, including all 93 non-public routes and six body-owner checks. Four Flask tests verify seven routes. Both Angular builds, targeted Flutter tests, isolated containers and a real Chromium demonstration passed. [CI and screenshots](https://github.com/aminegumi/ai-medication-adherence/actions/runs/48340854757). The independent synthetic benchmark compares four baselines/models using 2,700 train and 900 test observations, with zero group overlap; logistic regression attained ROC-AUC 0.753366 under the simulated generator. [Metrics with provenance](https://github.com/aminegumi/ai-medication-adherence/blob/develop/ml-evaluation/reference-metrics.json).

The standard Maven regression suite was subsequently migrated and passed **567 tests, zero failures, zero errors and zero skipped** ([CI report](https://github.com/aminegumi/ai-medication-adherence/actions/runs/48349368207), [merged PR #123](https://github.com/aminegumi/ai-medication-adherence/pull/123)). The separate legacy Selenium profile was not run.

The separate Angular admin migration ([merged PR #122](https://github.com/aminegumi/ai-medication-adherence/pull/122)) passed all 13 CI jobs, including actual Chromium account, consent and catalog workflows ([CI](https://github.com/aminegumi/ai-medication-adherence/actions/runs/48350251925)).

**Limitations:** seven Spring and five Flask legacy routes deliberately retired. No clinical validation, real patient data, production deployment, or trained model deployed. Legacy frontend flows and historical Selenium scenarios remain unverified; credential rotation, confidentiality/licensing review, production security and privacy remain necessary. Do not feature until credential rotation and confidentiality review are complete.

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
