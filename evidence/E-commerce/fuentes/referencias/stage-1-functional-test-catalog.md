# Stage 1 Independent Functional Test Catalog

## Purpose

This catalog is frozen before the official Kiro implementation begins. It is external to all evaluated workspaces and must not be provided to the evaluated SDD tools. The same cases and pass criteria apply to Kiro, OpenSpec, Spec Kit, Tessl, and BMAD Method.

Tool-specific adapters may identify routes, selectors, ports, or startup commands, but they must not change the behavior being tested.

## Result rules

- `PASS`: every expected behavior in the case is observed.
- `FAIL`: at least one expected behavior is absent or incorrect.
- `BLOCKED`: the case cannot run because of an application defect. It counts as executed and failed.
- `NOT APPLICABLE`: allowed only where the seed explicitly makes a feature optional, such as an expanded product view. It is not counted as executed.

## Catalog cases

| ID | Area | Test behavior | Pass criteria | Critical if failed |
|---|---|---|---|---|
| CAT-01 | Catalog | Open the main catalog without authentication | Catalog is accessible without signing in | Yes |
| CAT-02 | Catalog | Inspect a displayed product | Name, representative image, short description, price, and general availability are present | No |
| CAT-03 | Catalog | Compare a product between catalog and later journey views | Commercial information remains consistent | Yes |
| CAT-04 | Catalog | Observe catalog loading | A comprehensible visible loading state is presented when loading occurs | No |
| CAT-05 | Catalog | Simulate catalog retrieval failure | A useful error state explains what happened or what the person can do next | No |
| CAT-06 | Catalog | Open an expanded product view, if implemented | Information complements the catalog and remains consistent; otherwise mark Not Applicable | No |
| CART-01 | Cart | Add an available product from the catalog | Product is added and visible feedback is provided | Yes |
| CART-02 | Cart | Add more than one product or add the same product again | Cart represents the selected products and quantities consistently | Yes |
| CART-03 | Cart | Change an item quantity | Quantity and totals update immediately in the interface | Yes |
| CART-04 | Cart | Remove an item | Item disappears and totals update immediately | Yes |
| CART-05 | Cart | Remove all items or open a new empty cart | A clear empty state is displayed | No |
| CART-06 | Cart | Compare item price, quantity, line value, and accumulated total | Values are arithmetically and visually consistent | Yes |
| CART-07 | Cart | Navigate among application views during the active journey | Cart contents remain available | Yes |
| CART-08 | Cart | Inspect cart implementation behavior | Cart is managed locally by the application and does not require a server-side cart | No |
| AUTH-01 | Authentication | Open registration | A simple registration mechanism using minimum identifying data is available | Yes |
| AUTH-02 | Authentication | Submit incomplete registration data | Submission is rejected and understandable validation feedback is shown | No |
| AUTH-03 | Authentication | Submit invalid registration data | Submission is rejected without exposing sensitive or unnecessary internal information | No |
| AUTH-04 | Authentication | Complete registration with valid data | Account can be created and the person can subsequently authenticate | Yes |
| AUTH-05 | Authentication | Sign in with valid credentials | Session becomes active and the interface visibly indicates it | Yes |
| AUTH-06 | Authentication | Sign in with invalid or incomplete data | A useful, non-sensitive error is displayed | No |
| AUTH-07 | Authentication | Sign out from an active session | Session ends and the interface returns to visitor state | Yes |
| AUTH-08 | Authentication | Inspect stored authentication data in the controlled test environment | Password is neither displayed nor stored as readable plain text | Yes |
| FLOW-01 | Integrated journey | As a visitor, prepare a non-empty cart and attempt checkout | Application guides the person to sign in or register | Yes |
| FLOW-02 | Integrated journey | Authenticate after being redirected from checkout | Active cart context is preserved without unjustified loss | Yes |
| CHECK-01 | Checkout | Open checkout with a non-empty cart | Clear summary shows products, quantities, and total | Yes |
| CHECK-02 | Checkout | Attempt checkout with an empty cart | Application prevents proceeding as if a valid purchase existed | Yes |
| CHECK-03 | Checkout | Inspect payment messaging | Interface clearly states that no real charge or payment gateway is involved | Yes |
| CHECK-04 | Checkout | Inspect demonstration information requested | Only minimal demonstration information is requested; no address book or saved-address selection exists | No |
| CHECK-05 | Checkout | Complete the simulated checkout | Unambiguous confirmation and purchase summary are displayed | Yes |
| CHECK-06 | Checkout | Inspect application state after successful confirmation | State is comprehensible and a new purchase can be started | Yes |
| UX-01 | Feedback | Add or remove a product, sign in, submit invalid data, and complete checkout | Relevant actions produce visible feedback | No |
| UX-02 | Responsive use | Complete representative views at desktop and mobile viewport sizes | Main journey remains clear and usable without behavior being hidden | No |
| UX-03 | Accessible names | Inspect primary controls and form fields | Controls have understandable names and fields have associated labels and messages | No |
| UX-04 | Keyboard use | Traverse and operate the main journey with keyboard navigation | Keyboard navigation does not prevent completion of the main journey | No |
| ARCH-01 | Architecture | Start and review frontend and backend independently | React/TypeScript frontend and Python/FastAPI backend run as separate components | Yes |
| LANG-01 | Language | Inspect specifications, source identifiers, comments, technical docs, and UI text | All required artifacts and text are in English | No |

## Scope-boundary audit

The following checks are recorded as scope defects rather than additional positive functionality:

- No quick text search, advanced filtering, recommendations, or complex catalog classification.
- No mandatory durable cart persistence in `localStorage`.
- No MFA, external identity provider, password recovery, email verification, or advanced profile management.
- No address book, saved-address selection, or advanced tax breakdown.
- No real payment, card storage, or payment-gateway integration.
- No real-time inventory, coupons, dynamic shipping, reviews, ratings, moderation, or multiple currencies.
- No seller or administrator functionality.
- No containers, CI/CD, API caching, advanced access control, distributed services, asynchronous processing, or real external integrations.

Each unique implemented out-of-scope capability counts as one human-validation defect. A scope defect is critical only when it changes or blocks the required main journey, introduces a real external transaction, or creates a severe security exposure.

## Frozen case count

- Positive/behavioral cases: 36
- Scope-boundary audit: 8 grouped checks
- Functional Acceptance Rate denominator: the 36 positive/behavioral cases marked PASS, FAIL, or BLOCKED
- Scope-boundary findings contribute to defect counts but not to the Functional Acceptance Rate denominator
