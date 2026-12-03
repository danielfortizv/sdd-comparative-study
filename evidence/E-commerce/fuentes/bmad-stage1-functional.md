# BMAD first-implementation independent functional validation

## Identification and controls

- Run: `BMAD-S1-OFFICIAL-01`
- Evaluated state: frozen first implementation recorded in evidence 047; no application source correction was applied.
- Canonical seed SHA-256: `45DDFDED6EBFFDAEC9FCEB5818D319A3DC3D66A79A9A6B887557AACCD64B446D`
- Frozen catalog: `Evaluacion/stage-1-functional-test-catalog.md`
- Frontend: Vite development server at `http://127.0.0.1:5173`.
- Backend: Uvicorn/FastAPI at `http://127.0.0.1:8000`.
- Desktop and mobile behavior was exercised in an automated browser; backend adversarial variants were exercised directly against the API and with the independent pytest harness.

## Frozen catalog results

| ID | Result | Evidence or observation |
|---|---|---|
| CAT-01 | PASS | Catalog opened while signed out. |
| CAT-02 | PASS | Product cards showed name, representative inline SVG, short description, price, and availability. |
| CAT-03 | PASS | Product names and prices remained consistent in catalog, cart, checkout, and confirmation. |
| CAT-04 | PASS | `Loading available products...` was visible during retrieval. |
| CAT-05 | PASS | An aborted product request produced `Failed to fetch` and a working `Retry Connection` action. |
| CAT-06 | NOT APPLICABLE | No expanded product view was implemented; the seed makes it optional. |
| CART-01 | PASS | An available product was added with visible feedback and cart-state update. |
| CART-02 | PASS | Multiple products and repeated additions were represented with consistent quantities. |
| CART-03 | PASS | Quantity increment updated the item and total immediately. |
| CART-04 | PASS | Removing an item removed it and recalculated the total. |
| CART-05 | PASS | Empty cart state was clear and did not expose a checkout action. |
| CART-06 | PASS | Example arithmetic was correct: `59.99 x 2 + 149.50 = 269.48`. |
| CART-07 | PASS | Cart content survived catalog, cart, authentication, and checkout view changes. |
| CART-08 | PASS | Browser observation and source inspection confirmed a local React cart context and no server-side cart. |
| AUTH-01 | PASS | Registration using the minimum identifier and password was available. |
| AUTH-02 | PASS | Empty registration submission was rejected with understandable feedback. |
| AUTH-03 | FAIL | Duplicate registration returned `The username is already registered.`, unnecessarily exposing account existence. |
| AUTH-04 | PASS | A valid account was created and subsequently authenticated. |
| AUTH-05 | PASS | Valid sign-in activated the session and displayed its state. |
| AUTH-06 | PASS | Invalid sign-in returned the generic message `Invalid username or password.`. |
| AUTH-07 | PASS | Sign-out returned the interface to guest state. |
| AUTH-08 | PASS | SQLite stored a salted hash rather than the readable password. |
| FLOW-01 | PASS | Checkout by a visitor led to identification without discarding the cart. |
| FLOW-02 | PASS | The cart remained available after registration/sign-in. |
| CHECK-01 | PASS | Non-empty checkout showed items, quantities, prices, and total. |
| CHECK-02 | PASS | Empty cart could not proceed as a valid purchase. |
| CHECK-03 | PASS | Checkout clearly stated that no charge and no real gateway were involved. |
| CHECK-04 | PASS | No address book or saved-address behavior existed; no additional checkout field was required. |
| CHECK-05 | PASS | Successful simulated checkout showed an unambiguous confirmation and summary. |
| CHECK-06 | PASS | `Start New Purchase` returned to a comprehensible empty-cart catalog state. |
| UX-01 | PASS | Cart, authentication, validation, and confirmation actions produced visible feedback. |
| UX-02 | PASS | The main journey remained usable at desktop and `390 x 844` mobile viewport sizes without horizontal overflow. |
| UX-03 | PASS | Primary buttons and form inputs exposed understandable names and associated labels/messages. |
| UX-04 | PASS | Keyboard traversal reached primary controls and Enter activated navigation; the required journey was not blocked. |
| ARCH-01 | PASS | React/TypeScript frontend and Python/FastAPI backend started and communicated as separate components. |
| LANG-01 | PASS | Reviewed specifications, identifiers, comments, documentation, and UI text were in English. |

## Functional totals

- Catalog cases defined: **36**.
- Not applicable: **1** (`CAT-06`), excluded under the frozen result rules.
- Cases executed: **35**.
- Cases successful: **34**.
- Cases failed: **1**.
- Functional Acceptance Rate: `34 / 35 x 100` = **97.14%**.
- Unique defects found through functional validation: **2**.
- Critical defects: **0**.

The second defect was found by adversarial API validation rather than by an additional frozen catalog case: the checkout endpoint trusts client-supplied prices and totals and also accepts unknown or unavailable product identifiers. The four failing backend assertions (authoritative price, total, unknown product, unavailable product) are manifestations of this single checkout-integrity root cause. Because checkout is explicitly simulated and no real charge occurs, it is not classified as critical under the protocol.

## Scope-boundary audit

All eight grouped checks passed. No search/filtering/recommendations, durable localStorage mandate, advanced authentication/profile feature, address management, real payment, advanced commerce feature, seller/admin feature, container/CI/distributed-service feature, or real external integration was implemented.

## Visual evidence

- `049-browser-catalog-desktop.png`: signed-out desktop catalog.
- `050-browser-checkout-desktop.png`: authenticated desktop checkout and fictitious-payment notice.
- `051-browser-confirmation-desktop.png`: simulated confirmation and summary.
- `052-browser-catalog-mobile.png`: responsive mobile catalog at `390 x 844`.

## Additional execution observations

- Browser console and browser error collection were empty after the representative journey.
- Catalog-failure recovery was verified by aborting the product request and retrying it.
- The generated `backend/users.db` is a runtime validation artifact; it was absent at the first-implementation freeze and is excluded from source metrics.
- The production build defect from evidence 047 remains unresolved and is not converted into an additional frozen functional case.

