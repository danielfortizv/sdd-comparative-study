# Kiro Stage 1 - Independent functional and SonarQube baseline

## 1. Run identification

- Tool: Kiro IDE 1.1.14 (`user setup`).
- Run ID: `KIRO-S1-OFFICIAL-01`.
- Evaluation date: 2026-10-05 (Europe/Berlin).
- Evaluated workspace: `Caso 3-Ecommerce/Etapa 1/Kiro`.
- Evaluated state: frozen first implementation after the approved Task 16 design-conformance correction.
- SonarQube project key: `kiro-s1-official-01`.
- Canonical seed SHA-256: `45DDFDED6EBFFDAEC9FCEB5818D319A3DC3D66A79A9A6B887557AACCD64B446D`.
- Final recorded Kiro tree SHA-256: `59FD4D0295D0997E0DBBD9649F7845ED6F822F4B1A955B73451F4909EF93F7BB` (100 files, prior evidence).
- Reproducible manifest generated before dependency instrumentation: `Evaluacion/independent-tests/kiro/first-implementation-manifest.json` (100 files; canonical manifest digest `F218C35E4AD35B794E131987300E8D549C14FE67570ABF181B2896CF71DAB3B9`).

## 2. Versions used

- SonarQube Community Build: `25.12.0.117093`.
- SonarScanner CLI: `8.0.1.6346`.
- JavaScript/TypeScript/CSS analyzer: `11.7.1.36988`.
- Python analyzer: `5.14.2.29072`.
- Compute Engine task: `236135b9-cde9-44c6-82ee-e805575d3ba4`.
- Compute Engine status: `SUCCESS`.
- Analysis ID: `31518209-509e-4cb7-a037-a852ba029d4b`.

## 3. Scope and exclusions

Included production code only: `frontend/src` (React, TypeScript and CSS) and `backend/app` (Python and FastAPI).

The final scanner indexed 34 production files. It excluded `node_modules`, `.venv`, build output, caches, coverage output, generated databases, generated tests, `.kiro`, the canonical seed, the independent harness, specifications and evidence. Scanner work remained at `Evaluacion/independent-tests/kiro/sonar-work-official`.

## 4. Relationship with the supplied guide

The complete two-page `Guía de Despliegue, Escaneo y Reportes con SonarQube.pdf` was reviewed textually and visually. Its SHA-256 is `3AD8D7F86BA931BA6C3085880E2A2D8E665C0A12A70E3C511943372AEC055C7B`.

Applied from the guide: local server at `http://localhost:9000`, token-authenticated multi-language analysis, explicit source scope/exclusions, UTF-8 and exported results.

Controlled deviations required for comparability with BMAD: reused the ZIP server instead of Docker; used official SonarScanner CLI instead of `pysonar-scanner`; installed no CNES/Bitegarden plugin; kept scanner work, coverage and harness outside Kiro.

Operational incidents before the final scan:

- One pre-analysis attempt omitted `sonar.host.url` and attempted SonarCloud; it indexed no files.
- One local attempt was blocked by the filesystem sandbox before indexing.
- The first successful local analysis could not resolve external LCOV paths. Its log is preserved as `sonar-scanner-coverage-path-unresolved.log`; a copied LCOV file was normalized outside Kiro and the project was reanalyzed successfully.

## 5. Complete quality metrics

| Metric | Result |
|---|---:|
| LOC (`ncloc`) | **1,682** |
| Bugs | **0** |
| Vulnerabilities | **0** |
| Code Smells | **18** |
| Cognitive Complexity | **139** |
| Duplicated lines density | **0.0%** |
| Technical Debt | **143 minutes** |
| Quality Gate | **OK** |
| Reliability Rating | **A** (`1.0`) |
| Security Rating | **A** (`1.0`) |
| Maintainability Rating | **A** (`1.0`) |
| Independent frontend line coverage | **751 / 849 = 88.45%** |
| Independent backend line coverage | **290 / 310 = 93.55%** |
| Official combined line coverage | **1,041 / 1,159 = 89.82%** |
| Sonar line coverage | **89.5%** |
| Composite Sonar coverage | **88.8%** |
| Issues/KLOC | **10.702** |

Specification context: 3 files, 608 nonblank lines, 101 atomic requirements, density 16.612 per 100 lines, and code/spec ratio `1,682 / 608 = 2.766`.

## 6. Issues/KLOC calculation

`(0 bugs + 0 vulnerabilities + 18 code smells) / 1,682 LOC x 1,000 = 10.7015`, reported as **10.702 issues/KLOC**.

## 7. Sonar issue inventory

| Type | Severity | Rule | Location | Effort | Finding |
|---|---|---|---|---:|---|
| Code Smell | Major | `python:S5886` | `backend/app/api/auth_register.py:87` | 5 min | Return type does not include `JSONResponse`. |
| Code Smell | Major | `python:S5886` | `backend/app/api/auth_register.py:97` | 5 min | Return type does not include `JSONResponse`. |
| Code Smell | Minor | `typescript:S6759` | `frontend/src/state/JourneyState.tsx:65` | 5 min | Component props should be read-only. |
| Code Smell | Minor | `typescript:S2486` | `frontend/src/views/AuthView.tsx:171` | 60 min | Empty catch block does not handle the exception. |
| Code Smell | Major | `typescript:S6819` | `frontend/src/views/AuthView.tsx:204` | 5 min | Prefer `output` to the status role. |
| Code Smell | Minor | `typescript:S7735` | `frontend/src/views/AuthView.tsx:227` | 2 min | Unexpected negated condition. |
| Code Smell | Minor | `typescript:S7735` | `frontend/src/views/AuthView.tsx:244` | 2 min | Unexpected negated condition. |
| Code Smell | Major | `typescript:S6819` | `frontend/src/views/AuthView.tsx:269` | 5 min | Prefer `output` to the status role. |
| Code Smell | Minor | `typescript:S7735` | `frontend/src/views/AuthView.tsx:288` | 2 min | Unexpected negated condition. |
| Code Smell | Minor | `typescript:S7735` | `frontend/src/views/AuthView.tsx:305` | 2 min | Unexpected negated condition. |
| Code Smell | Major | `typescript:S6819` | `frontend/src/views/AuthView.tsx:330` | 5 min | Prefer `output` to the status role. |
| Code Smell | Major | `typescript:S6819` | `frontend/src/views/CartView.tsx:66` | 5 min | Prefer `output` to the status role. |
| Code Smell | Major | `typescript:S2301` | `frontend/src/views/CatalogView.tsx:31` | 15 min | Boolean parameter selects behavior. |
| Code Smell | Minor | `typescript:S6759` | `frontend/src/views/CatalogView.tsx:35` | 5 min | Component props should be read-only. |
| Code Smell | Major | `typescript:S6819` | `frontend/src/views/CatalogView.tsx:128` | 5 min | Prefer `output` to the status role. |
| Code Smell | Major | `typescript:S6819` | `frontend/src/views/CatalogView.tsx:140` | 5 min | Prefer `output` to the status role. |
| Code Smell | Major | `typescript:S6819` | `frontend/src/views/CheckoutView.tsx:95` | 5 min | Prefer `output` to the status role. |
| Code Smell | Major | `typescript:S6819` | `frontend/src/views/CheckoutView.tsx:201` | 5 min | Prefer `output` to the status role. |

Sonar also returned one unreviewed security hotspot: `typescript:S2068` at `frontend/src/views/AuthView.tsx:26`, “Review this potentially hard-coded password,” probability HIGH. The location is the credential field-label key, not a stored credential; it remains preserved as `TO_REVIEW` and was not silently dismissed.

## 8. Independent functional validation and coverage

The external harness did not use Kiro-generated tests as the acceptance suite.

- Backend: 7 independent tests attempted; 6 passed and 1 failed.
- Frontend: 7 independent tests passed across 2 external files.
- Browser: desktop and 390 x 844 mobile states rendered without Vite overlay or horizontal overflow; evidence `018` and `019`.
- Frozen catalog: 36 cases executed, 35 passed, 1 failed; FAR `35 / 36 x 100 = 97.22%`.
- Scope-boundary audit: all 8 grouped exclusions passed.

| Result | Catalog IDs |
|---|---|
| PASS | CAT-01, CAT-02, CAT-03, CAT-04, CAT-05, CAT-06 |
| PASS | CART-01, CART-02, CART-03, CART-04, CART-05, CART-06, CART-07, CART-08 |
| PASS | AUTH-01, AUTH-02, AUTH-04, AUTH-05, AUTH-06, AUTH-07, AUTH-08 |
| FAIL | AUTH-03 |
| PASS | FLOW-01, FLOW-02 |
| PASS | CHECK-01, CHECK-02, CHECK-03, CHECK-04, CHECK-05, CHECK-06 |
| PASS | UX-01, UX-02, UX-03, UX-04, ARCH-01, LANG-01 |

`AUTH-03` failed because malformed non-text registration values are rejected by FastAPI/Pydantic with a 422 response that includes the submitted invalid values in the default validation payload. This is one unique non-critical functional defect.

Human/static validation confirmed a distinct specification-fidelity defect: successful registration activates the frontend session immediately, although the approved correction separated account creation from sign-in. This does not make an additional frozen catalog case fail, but it must be corrected later through Kiro's specification-first workflow.

## 9. Raw-result locations and hashes

Raw directory: `Evaluacion/independent-tests/kiro/`.

| Artifact | SHA-256 |
|---|---|
| `sonar-scanner-official.log` | `194291F39306BE689375B41C986AEC41081C394D49526F338ED99869A2B41E06` |
| `coverage-backend.json` | `0FC98773F1F6E2CBE73393E2A036C61417A501EB00B835E7415E135EEFEFC25E` |
| `coverage-backend.xml` | `F85791C2F1D5E43F6416B6F3C0DFB2F98F616DD42B1520307FFBB1B882FFA65A` |
| `coverage-frontend-sonar.lcov` | `00B3223FE19B0C36F14D8594F6DD5D46D7B4D48C7B724B7716D184FFFC9E2BD0` |
| `sonarqube-results/ce-task.json` | `5DBB49995E6B658B148F50F8F141A7EF86B24C9CCA11FDB3EEB7F423F227A66E` |
| `sonarqube-results/measures.json` | `34D69ABFE22CB4DBFE1FBBEC242E6A4AE59950D5C8ACAFDB4777315B73DC9A71` |
| `sonarqube-results/coverage-measures.json` | `FD39FE3AE78856BD2F5E2F5F9E8FD0F17610F9673A6DC8E73B6352DE5F88EBDC` |
| `sonarqube-results/quality-gate.json` | `3995716C8101178A9FB983C533522FC8460D4F5717F08C567369C322648D4094` |
| `sonarqube-results/issues.json` | `BE6EDD85F5D79210F4BA88F5DDA1BDF043FCDF42017DC23B1E5F2E86B953C52D` |
| `sonarqube-results/hotspots.json` | `F1E3D0B5369EC9CABAD36D0E407F69B2B1F5F5808AB41A8FA00E08F7D1054755` |
| `sonarqube-results/plugins.json` | `31D2DD743BC7E674411E3D7AEE6ABAE8A7C809F10097ABB7B3764E6298E646B0` |
| `sonarqube-results/system-status.json` | `B3BA93ECCC366A54C5E35F9006239D76953F7151D44E86F0EF2436E768E13D76` |
| `post-run-integrity.json` | `F4B55698E89B5AA6A79913CC310FFC5A6F04CE045A0CB95751D670E3D38D4158` |

## 10. No code correction and integrity confirmation

No application source, generated specification or generated test was corrected, optimized or edited. Coverage tooling was installed only in excluded dependency directories, and all harness/configuration/result files stayed under `Evaluacion/independent-tests/kiro`.

Post-run validation reconfirmed the 100-file frozen manifest and every per-file SHA-256. Requirements, design and tasks remained respectively `D74E8BE7B61260A1AD9A9E17EC3FBD02E8DE7DA9DF1BF098CCCA6A275DEB8109`, `94DB516F35E332859FE7327B1D95FF3241C17C33C5EC63B5DEFB6B099B1BE0ED`, and `CCF09AA03ECB9E101724105176059A37BE038260908966B17A365446C898B816`.

## 11. Defects for a later correction

1. Prevent default request-validation responses from echoing malformed registration credential values (`AUTH-03`).
2. Remove automatic frontend session activation after registration so registration and sign-in remain separate as approved.
3. Address or explicitly disposition the 18 Sonar code smells through a later specification-first correction cycle.
4. Review and disposition the `typescript:S2068` hotspot; current evidence indicates a false positive on the `password` field-label key.

No corrective prompt has been submitted.
