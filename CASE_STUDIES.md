# Portfolio engineering case studies

These case studies record observable repository features and verified automated checks. They are a starting point for the portfolio, not a claim of sole authorship or production readiness. Individual contributions, dates and screenshots must be confirmed before external presentation.

## 1. Linear Programming & Two-Phase Simplex Solver

[Repository](https://github.com/aminegumi/linear-programming-solver) · [Merged PR #6](https://github.com/aminegumi/linear-programming-solver/pull/6) · [Verification](https://github.com/aminegumi/linear-programming-solver/actions/runs/48353349752)

**Problem:** explore constrained linear optimization, feasibility and intermediate simplex tableaux in an educational web interface.

**Approach:** a custom NumPy two-phase tableau solver supporting signed RHS, mixed inequalities/equalities and max/min with nonnegative variables. Phase I removes artificial variables; Phase II optimizes the original objective. Bland pivots, bounded iterations and final feasibility/objective checks. SciPy HiGHS is used only as a test reference.

```mermaid
flowchart LR
    A["Linear objective and mixed constraints"] --> B["Normalize and find feasible basis"]
    B --> C["Phase II simplex"]
    C --> D["Final numerical checks"]
    D --> E["Solution and phase-labeled trace"]
    F["SciPy HiGHS"] --> G["Reference comparisons"]
    C --> G
```

**Verified results:** 15 Django tests passed, including 180 deterministic max/min comparisons with HiGHS (60 original bounded cases and 120 new mixed-constraint cases), infeasibility, unboundedness, Beale's cycling example, redundant equalities and iteration budget. Both CI jobs passed; Chromium verified maximum 10, minimum 4 and infeasible status. The workflow retains genuine screenshots for a limited period.

**Limitations:** educational dense floating-point solver, not a production optimizer; no integer/free-variable support, sparse scaling or rigorous numerical certificates. Tolerances can affect ill-conditioned inputs. The validation applies to the tested domain.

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

## 4. Hospital Management — Engineering Demo

[Repository](https://github.com/aminegumi/ai-hospital-management) · [Merged PR #3](https://github.com/aminegumi/ai-hospital-management/pull/3) · [Maven verification](https://github.com/aminegumi/ai-hospital-management/actions/runs/48355265771)

**Problem:** isolate a small reproducible engineering demonstration from a historical JavaFX hospital application.

**Approach:** JavaFX assistant, two fixed synthetic software scenarios, deterministic offline mode, opt-in provider transport with bounded timeout and response parsing, explicit fallback labels. MySQL configuration moved to environment variables; historical administrator login uses prepared SQL, and legacy staff roles are disabled.

**Verified results:** Maven build and four assistant tests passed, including offline responses, mocked provider, invalid/oversized payloads and transport failure.

**Limitations:** no live model call, GUI automation or complete historical database workflow tested. Legacy password storage and permissions are not production-ready. No clinical claims or real patient data.

## 5. Spring Boot CI/CD Starter

[Repository](https://github.com/aminegumi/spring-boot-cicd-starter) · [Merged PR #16](https://github.com/aminegumi/spring-boot-cicd-starter/pull/16) · [Maven verification](https://github.com/aminegumi/spring-boot-cicd-starter/actions/runs/48355548112) · [Docker runtime verification](https://github.com/aminegumi/spring-boot-cicd-starter/actions/runs/48355548104)

**Problem:** provide a minimal reproducible stateless service and verified CI/container foundation without unnecessary database dependencies.

**Approach:** Java 17, Spring Boot, explicit HTTP allowlist, minimal Actuator health endpoint, Maven/JUnit and JaCoCo, multi-stage non-root Docker image, read-only container filesystem and local port mapping.

**Verified results:** both CI jobs passed; Maven HTTP tests and actual container startup, health and hello responses, denied sensitive Actuator endpoint, non-root image user. A tested container image was archived by CI (seven-day retention).

**Limitations:** infrastructure scaffold rather than a full business application; no external deployment, Sonar scan, CodeQL result or registry publication verified in these runs.

## 6. Academic Certification Platform

[Repository](https://github.com/aminegumi/academic-certification-platform) · [Merged PR #2](https://github.com/aminegumi/academic-certification-platform/pull/2) · [CI evidence](https://github.com/aminegumi/academic-certification-platform/actions/runs/48357401885)

**Approach:** focused modernization of the historical PHP/MySQL login paths: prepared lookups, password hash verification, session regeneration and environment-based configuration.

**Verified results:** eight authentication checks against MySQL 8.4 and six PHP syntax checks passed before merge. The owner confirms that the two school CSV examples are fictional.

**Limitations:** full database schema, browser workflows, CRUD authorization, exports, uploads and dependencies remain unverified. Local synthetic tests only.

## 7. Internship Management System

[Repository](https://github.com/aminegumi/internship-management-system) · [Merged PR #2](https://github.com/aminegumi/internship-management-system/pull/2) · [CI evidence](https://github.com/aminegumi/internship-management-system/actions/runs/48357650320)

**Approach:** shared parameterized login contract, password hash verification, portal role separation, session regeneration and environment configuration for login.

**Verified results:** eight authentication checks against MySQL 8.4 and eight PHP syntax checks passed before merge.

**Limitations:** old plaintext accounts need reset, legacy secretary access and historical registration/password mutation POSTs are disabled. FTP, uploads, other database connections, direct route authorization and full legacy interface remain unreviewed. Not deployable as a production service.

## 8. HR Management Platform

[Repository](https://github.com/aminegumi/hr-management-platform) · [Merged PR #3](https://github.com/aminegumi/hr-management-platform/pull/3) · [CI evidence](https://github.com/aminegumi/hr-management-platform/actions/runs/48357158751)

**Approach:** Django REST Framework staff-only resource access, password validation, token revocation, basic business validation, clean SQLite migrations and React/Vite bundle build.

**Verified results:** both CI jobs passed, including five API tests covering access control, registration without privilege escalation, token revocation and basic employee/department creation. Vite produced the frontend bundle.

**Limitations:** no complete browser journey, TypeScript type check or frontend logout integration verification. Fine-grained HR roles, real data protection and dependency security review remain necessary.

## Next portfolio evidence

- Download the verified Simplex and SQL Generator screenshot artifacts before expiration; capture other UIs using synthetic data.
- Confirm individual contributions and project dates.
- Record dependencies and reproducible commands.
- Document authorized, anonymized professional case studies only.
- Publish future AI engineering projects when implementation and evaluation are complete.
