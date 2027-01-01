# Flusswächter — Value Proposition

> **Validation status (2026-12-31):** Pre-launch hypotheses, not measured outcomes. **Current decision:** paid audit-first pilot; benchmark deferred. See [VALIDATION_REPORT.md](VALIDATION_REPORT.md) and [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md).
> No application, peer corpus, paying cohort, or realized savings exists. Recovery, competitor-absence, retention, and legal-clean claims below are historical hypotheses unless explicitly corrected; illustrative `n=` values are not real data.

> **Promise to test:** “Upload one supported statement and matching documents. Review source-cited payment candidates with a human, and learn which issues are real and what action recovered.”

This document preserves the original value hypotheses with targeted corrections. Current evidence, feasibility limits, and the gated pilot decision are in [VALIDATION_REPORT.md](VALIDATION_REPORT.md); no guaranteed recovery, “verified duplicate,” or “fair price” is claimed.

---

## 1. Persona A — The Swiss SME Owner / Finance Lead (5–99 Employees)

### 1.1 Who they are

- The proposed initial segment is a GmbH/AG with 5–99 employees and recurring supplier payments. **567,551 of 631,801 market-economy enterprises (89.8%) are micro-enterprises** `[E: BFS STATENT CSV 2024]`; these are employee/headcount bands, not FTE, and do not prove that every small firm lacks accounting help.
- The books live in bexio, KLARA, AbaNinja, or a *Treuhänder*'s Abacus. Bank statements arrive as ISO 20022 `camt.053` exports because every Swiss bank produces them by default.
- They run 30–50+ recurring vendor relationships: telecom (Swisscom/Sunrise), cloud & SaaS, insurance (AXA, Zurich, Vaudoise), energy, logistics (Swiss Post, DPD), vehicle fleets, PSPs (Stripe/TWINT/PostFinance).
- Their financial visibility is fragmented: *"How much cash is available today? Which invoices still need approval? Are we paying more than our competitors for the same services?"* — the information exists, but across exports and versions of the truth.

### 1.2 Jobs-to-be-done, pains, gains

| JTBD | Current pain | Flusswächter gain |
|---|---|---|
| "Make sure we're not overpaying suppliers" | Never systematically checked; nobody has time; consultants cost CHF 290/mo and phone calls | Monthly **Leak Report** in CHF, generated from their own statements within 48h of first import |
| "Stop subscription creep" | SaaS seats accumulate; trials become invoices; nobody notices a 30% price bump since March | Deterministic recurring-charge detection with per-vendor yearly cost, price-creep flags, functional-duplicate detection |
| "Catch duplicate/erroneous payments" | Discovered at year-end audit — or never | `Verified`-grade duplicate detection (IBAN + amount + invoice-hash matching) within the month it happens |
| "Never miss a cancellation window" | *Kündigungsfristen* live in contract PDFs nobody rereads; auto-renewals surprise in December | Mobile **Renewal Radar**: snap the renewal letter → deadline extracted → **push alert 45 days before** the notice deadline |
| "Know if our prices are fair" | **Impossible today.** Vendors quote "market rates"; no Swiss SME has ever had peer data | **Peer Price-Benchmark Ledger**: *"You pay CHF 189/mo; peer median across n=340 Swiss GmbHs of your size/sector: CHF 134/mo"* `[ILLUSTRATIVE EXAMPLE — no corpus exists pre-launch]` |
| "Stay out of VAT trouble" | Miscoded VAT on recurring suppliers surfaces at audit | VAT-coding anomaly flags in the quarterly deep audit |

### 1.3 Emotional context (why this persona buys)

Swiss SME owners are **risk-averse, precision-minded, and quietly proud of doing things properly**. They don't want a consultant; they want a *watchtower*. The product's emotional promise is **calm**: "Someone competent reads your statements every month, and if something moves that shouldn't, you'll know before it costs you." The benchmark layer adds a uniquely Swiss motivator: **fairness** — not "pay less," but *"pay what's fair."* That framing converts in a market where aggressive savings-pitch marketing is culturally repellent.

---

## 2. Persona B — The Swiss Fiduciary (*Treuhänder* / *Fiduciaire*)

### 2.1 Who they are

- **12,772 Swiss accounting/fiduciary firms** operate in NOGA 692000 `[E: BFS PXWeb 2024]`; this is not a commercially reachable count. The claimed ~5,100 association-reachable firms is `[U]`: TREUHAND|SUISSE reports individual and firm members, EXPERTsuisse was not verified, and overlap is unknown. AI fee pressure and white-label demand are hypotheses to test.
- They hold the deepest single view of a Swiss SME's finances that exists — all bank feeds, all supplier invoices — but deliver it as historical bookkeeping, not forward-looking advisory.

### 2.2 Jobs-to-be-done, pains, gains

| JTBD | Current pain | Flusswächter gain |
|---|---|---|
| "Differentiate beyond commodity bookkeeping" | Clients ask "why am I paying you if the AI does the entries?" | A **value-add advisory layer** they can resell under their own brand: the annual "Spend Health Review" their clients can't get anywhere else |
| "Have the advisory conversation with data" | Recommendations are anecdotal | **Peer-benchmark evidence**: *"Your client pays 28% above the n=340 peer median for telecom."* The fiduciary looks brilliant; we stay invisible |
| "Serve 15 clients without 15× the work" | Per-client manual review doesn't scale | **CHF 249/mo white-label mandate portal**, up to 15 clients, agent-run pipelines, white-label PDF output |
| "Avoid liability for advice" | Individualized recommendations create exposure | We produce the analytics; the fiduciary decides what to advise. Templates are user-sent; no negotiation, no custody — liability stays bounded on both sides |

### 2.3 The channel math

The fiduciary is the **lowest-CAC, highest-trust** route to Swiss SMEs: one vouching fiduciary brings 5–15 clients with the trust problem pre-solved. Launch is gated on a **10-fiduciary vouching cohort** (their name on the early findings, their feedback on false positives) — the trust cold-start that kills analytics products in tight-knit Swiss business circles is solved by making the fiduciaries co-owners of the accuracy record.

### 2.4 Gain creators for the fiduciary (the resell story)

- **"Spend Health Review" as a sellable annual deliverable** — a client-facing artifact the fiduciary previously had no tool to produce, generated in minutes from data already on their desk.
- **Benchmark talking points with evidence** — every advisory recommendation now carries `n=` peer statistics instead of anecdote; the fiduciary's advice becomes *demonstrable*.
- **Zero workflow change** — the mandate portal reads the same exports they already collect; no new intake process, no client re-onboarding.
- **White-label boundary discipline** — our brand appears nowhere in the client-facing PDF; the fiduciary's relationship stays theirs. We are the engine, not the competitor.
- **Risk containment** — the fiduciary advises *from* our analytics; they never delegate their judgment *to* us. Liability stays where it belongs, and the guardrails (no negotiation, no custody) protect both sides.

---

## 3. The `< 2-Minute "Aha!" Experience`

### 3.1 Web (first session)

1. **Minute 0:00–0:40 — Upload.** Drag this quarter's `camt.053` export (or last 12 months, CSV or XML, from any Swiss bank) onto the page. No signup wall before the first insight: the free self-check runs client-side-bound extraction on the spot.
2. **Minute 0:40–1:20 — The Leak Report appears.** Not a dashboard — a **ranked list of money**: *"① Recurring charge: VendorSoft AG — CHF 246/mo, +30% since March (was CHF 189). No invoice received since May. ② Duplicate payment: Transport AG, CHF 1'180.00 — charged twice, 4 days apart, same IBAN, same invoice reference. Probable. ③ Swisscom mobile fleet: CHF 189/mo → peer median (n=340, your size/sector): CHF 134/mo."* `[ILLUSTRATIVE EXAMPLE — the pre-launch corpus does not yet exist; benchmarks render only above k ≥ 50]` Every line carries a grade — `Verified` (hash/IBAN/invoice match), `Probable`, `Verify Yourself` — with the source line highlighted in the raw statement.
3. **Minute 1:20–2:00 — The letter exists.** Click the duplicate → a ready-to-send credit-request letter (DE/FR/IT/EN), addressed, cited with dates and references. The user sends it. Money recovered before the trial ends.

### 3.2 Mobile PWA (the habit loop)

- **Camera snap:** photograph a vendor renewal notice or a supplier invoice. On-device-assisted extraction reads vendor, new price, term, and *Kündigungsfrist*. The contract joins the Renewal Radar in one tap.
- **The 45-day alert:** push notification — *"Contracture AG auto-renews 14 Feb. Notice deadline 15 Jan. Current CHF 1'240/mo → peer median CHF 980. Draft cancellation/renegotiation letter ready."* One tap drafts it; the user sends it.
- **Why it matters:** the audit is the proof; the radar is the habit. The product must earn its fee in month 1 *and* month 12 — that's what separates this from every one-and-done audit tool.

### 3.3 A week in the life — before / after

**Before Flusswächter (a 12-FTE agency GmbH, Winterthur):**
- Monday: owner opens e-banking, scrolls, closes it. The supplier PDF folder is 200 items deep.
- March: VendorSoft renews silently at +30%. Nobody notices until June.
- September: a duplicate payment to the logistics provider is spotted — by accident — during VAT quarter-close.
- December: three auto-renewals land in the same week; two are missed; one contract runs another year at an unfavorable rate.
- The fiduciary books it all, correctly — and never asks *"is this price fair?"* because that's not bookkeeping.

**After Flusswächter (same GmbH, same week):**
- Monday 08:10: push notification — "February Leak Report ready: 4 findings, est. CHF 3,410/yr exposure. 1 new renewal deadline in 45 days."
- Monday 08:12: the owner reads four graded findings over coffee, taps "send" on the duplicate-payment credit letter.
- Wednesday: the renewal radar drafts the renegotiation letter with the benchmark attached (`n=340`).
- The fiduciary receives the white-label "Spend Health Review" PDF for the annual client meeting — their slide, their brand, our math.

The difference is not the detection. It's that **detection became a weekly habit with a deadline engine attached** — which is why retention holds after the first audit's novelty fades.

---

## 4. Historical Worked Examples — Not Empirical Outcomes

**"Pay CHF 79–149/mo → Recover CHF 3,000–15,000/yr."** The math, using the recurring-leak classes the engine actually detects. **`[ILLUSTRATIVE EXAMPLES — not empirical outcomes; every customer's actual recovery is computed from their own statements within 30 days.]`**

| Leak class | Realistic worked example | Annual recovery |
|---|---|---|
| **Telecom/IT overpricing vs. peers** | 12-person GmbH pays Swisscom business bundle CHF 189/mo; peer median across **n=340** comparable Swiss GmbHs: CHF 134/mo. Renegotiation letter sent with benchmark attached → provider concedes to CHF 145/mo. | **CHF 528/yr** (and every year after) |
| **Duplicate SaaS seats** | Two project-management tools (Asana + a legacy tool nobody cancelled), 11 stale licenses, one tool up 30% since March | **CHF 1,800–3,600/yr** |
| **Silent insurance/energy renewal hikes** | Liability insurance renewed at +14% (CHF 2,850 → CHF 3,250) after a claims-free year; renewal snapped, renegotiated or switched before *Kündigungsfrist* | **CHF 400–900/yr** |
| **FX/PSP fee creep** | 22% of card volume routed through an international-surcharge-heavy method mix; Stripe FX +2% on EUR invoices never noticed | **CHF 800–2,400/yr** |
| **Duplicate payments** | Supplier paid twice (portal + email invoice both processed), CHF 1,180 credit requested and received | **CHF 1,200–3,000/yr** (episodic but real) |
| **Zombie subscriptions** | 23 forgotten recurring charges totalling CHF 11,460/yr — the illustrative Scyron-class run shows this is *normal*, not exceptional; Flusswächter's ledger keeps them dead | **CHF 1,000–4,000/yr** |

**Scenario correction:** CHF 3,000–15,000 against annual fees of CHF 948–1,788 spans **1.68–15.82×**, not 3–10×. CHF 80k–400k × 2–5% gives CHF 1.6k–20k potential exposure `[A]`; the full range against those fees spans 0.89–21.10×. These are not realized returns. Separate detected exposure, confirmed error, estimated avoidable spend, and realized savings; see [VALIDATION_REPORT.md §3](VALIDATION_REPORT.md#3-product-and-data-feasibility).

**Time value:** admin-time savings are a hypothesis. The KfW figure is German data, not measured Swiss impact.

---

## 5. Why Incumbents Are Structurally Unwilling

| Incumbent | Why they can't/won't follow | Flusswächter's counter-position |
|---|---|---|
| **bexio / Abacus / KLARA** | Their revenue and vendor ecosystem depend on the suppliers they'd have to indict; publishing "you overpay Swisscom vs. peers" is adversarial to their partners and their own bookkeeping pitch. They reconcile the past; they will not benchmark the present. | Vendor-neutral by design: we work with *any* bank export and *any* accounting tool. The fiduciary channel is the distribution they can't copy without cannibalizing their own stack. |
| **Pleo / Moss / Yokoy** | Their entire model is card-first: new corporate cards, per-seat fees, workflow migration. They see only card spend — while the Swiss SME's biggest leakages sit in classic supplier invoices and bank debits. | Zero migration: the customer's existing bank, ERP, and payment habits stay untouched. Our wedge is exactly the spend they can't see. |
| **Sparquai-style renegotiation services** | Human-in-the-loop consulting economics (≈CHF 290/mo, phone calls) cannot profitably serve the 5–20 FTE segment; service margins don't scale to software prices. | 100% self-serve: analytics + letter templates, user sends everything. COGS CHF 4–7/user/mo vs. their human hours. |
| **Chat-agent point tools (Scyron, Phacet, Kontera, Fiduza, Axolot)** | Feature-sized: single-channel agents or ingestion apps with no longitudinal corpus, no cross-bank continuity, no deadline engine, no fiduciary channel. Detection is commoditizing; that's fine — **our moat is the ledger, not the detector.** | Every competitor interaction enriches our data position; they normalize the "check your statements" behavior we monetize continuously. |
| **Generic LLM wrappers** | "Analyze this statement" is a one-shot prompt — no retention, no benchmark, no liability-grade citations, no `Kündigungsfrist` calendar. | Deterministic calculation core + confidence-gated extraction + graded findings with source citations. The LLM explains; it never asserts. |

---

### 6.5 Benchmark Integrity Boundary — Deferred

The benchmark is **deferred** and the current row-level design is stopped. Any later test must satisfy all of the following:

1. Separate explicit opt-in/legal basis; audit authorization does not permit benchmark reuse.
2. One vendor, exact SKU/unit, and quarter for the first manual comparability test; two independent reviewers and no public percentile.
3. Proposed `[A]` gate: at least 90% reviewer agreement on at least 30 records spanning at least 10 distinct SMEs; smaller samples are inconclusive.
4. A contributor is a distinct SME/mandate deduplicated across fiduciaries. Pre-aggregate repeated observations to one value per SME per cell after final pooling; raw rows, fiduciary tenants, and repeated quarters do not count as new peers.
5. Explicit `n=`, vintage, methodology, coverage, and selection-bias disclosure.
6. Formal singling-out, linkability, and inference assessment. HMAC, rounding, and `k ≥ 50` are not anonymization or legal safe-harbor proof.
7. If a future pseudonymous system is used, stable contributor identity through key rotation and erasure across base data, views, exports, caches, logs, and backups. The manual pilot needs only a restricted contributor roster and erasure procedure, not a production KMS/key hierarchy.
8. Independent `@cyber-security` and qualified legal review before real projection or publication.

No synthetic observations, illustrative `n=340`, or fabricated maturity may be presented as a real corpus.

### 6.6 Historical Metrics — Not Current Dashboards

| Metric | Published as | Why |
|---|---|---|
| Verified-finding accuracy (audited quarterly by the fiduciary cohort) | Public dashboard | The trust product is the accuracy record |
| Benchmark coverage (vendors × cells ≥ k=50) | Public counter | Shows the moat compounding in real time |
| Letter-template response outcomes (customer-reported) | Aggregate only | Closes the loop from finding to recovered CHF |
| Support tickets per user per year | Public | The passivity claim, auditable |

A company whose product is "we tell you the truth about your money" must be conspicuously truthful about its own. That symmetry is the brand.

---

## 7. Current Guardrails

1. **No funds custody or vendor contact:** the user decides and sends every communication; actual regulatory characterization requires qualified review.
2. **No automated verdicts:** no external LLM or automated VAT/FX/zombie/peer conclusion in the MVP.
3. **Human confirmation:** `Verified match` never means confirmed error or recovered money.
4. **Minimal retention:** raw documents require a documented purpose and period; deletion includes derived stores and backups.
5. **Proportionate security controls:** the manual concierge pilot uses a restricted roster, encrypted transport/storage, least-privilege access, retention limits, and deletion verification. STRIDE, server-side tenant-isolation tests, signed uploads, and secure XML/file handling are required before a software upload pilot, not before manual review. Fiduciary authorization and processor inventory apply at both stages.
6. **Qualified review:** no blanket FINMA, FIDLEG, revDSG/nFADP, VAT, UWG, or legal-services “clean” claim. Assess actual flows, content, and jurisdiction.

---

## 8. Historical Competitive Position — Not Current Evidence

> Panel-era comparison only. Flusswächter capabilities are proposed, not implemented; competitor absence and incentive claims are not independently proven. Use [MARKET_POTENTIAL.md](MARKET_POTENTIAL.md) for the reviewed sample.

| Capability | Flusswächter | bexio/Abacus | Pleo/Moss/Yokoy | Chat agents (Scyron/Phacet) | Consulting (Sparquai-style) |
|---|---|---|---|---|---|
| Works without ERP/card migration | ✅ | ✅ (own ERP only) | ❌ (card-first) | ✅ | ✅ |
| Duplicate & creep detection | ✅ deterministic + graded | partial (own books) | card-only | ✅ (point-in-time) | ✅ (human) |
| **Anonymized Swiss peer-price benchmark** | ✅ **only player** | ❌ structurally unwilling | ❌ | ❌ no corpus | ❌ anecdotal |
| 45-day *Kündigungsfrist* radar (mobile snap) | ✅ | ❌ | partial | ❌ | ❌ |
| Zero-human negotiation (user sends letters) | ✅ | n/a | n/a | n/a | ❌ (calls = the model) |
| Fiduciary white-label channel | ✅ | ❌ | ❌ | ❌ | ❌ |
| Price for a 12-person GmbH | **CHF 79–149/mo** | bundle add-ons | per-seat cards | free-ish, feature-level | ~CHF 290/mo + calls |

The pattern is the moat thesis in one table: **every competitor owns one column; nobody owns the row that compounds.**

## 9. Objections to Test in the Pilot — Not Completed Sales Conversations

- *"ChatGPT can read my statement."* — It can read one statement once. It cannot remember that VendorSoft was CHF 189 in March, cannot hold a `Kündigungsfrist` calendar for 40 vendors, and has never seen what 340 peer GmbHs pay. The detection is the commodity; the continuity and the benchmark are the product.
- *"We already have bexio."* — Perfect. Keep it. We read the same `camt.053` exports your fiduciary already downloads; nothing migrates, nothing changes hands.
- *"Is my data safe in Switzerland?"* — Swiss-hosted, revDSG/nFADP-aligned aggregation firewall, read-only, no credential custody, opt-in benchmarking with k ≥ 50 suppression.
- *"What if your benchmark is wrong?"* — You'll see the `n=` on every claim, the normalization method, and your own raw statements side by side. Below 50 observations, we show nothing.
- *"We're too small for this."* — The 5–20 FTE segment is exactly the unserved band: too small for consultants, too big for memory.

## 10. Segment Scenarios — Not Measured Returns

The segment table below uses unverified spend and leakage assumptions and is not decision evidence. Use [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md) for canonical scenarios; customer returns must be measured as realized net outcomes.

| Segment | Recurring vendor spend [A] | 3% leakage | Price | Return |
|---|---|---:|---:|---:|
| 5 FTE GmbH | CHF 80k/yr | CHF 2,400/yr | CHF 948/yr | 2.5× |
| 12 FTE GmbH | CHF 160k/yr | CHF 4,800/yr | CHF 948/yr | 5.1× |
| 50 FTE AG | CHF 300k/yr | CHF 9,000/yr | CHF 1,788/yr | 5.0× |
| 100 FTE AG | CHF 400k+/yr | CHF 12,000+/yr | CHF 1,788/yr | 6.7×+ |

`[A]` = planning assumption anchored on Finance Expert R1 modeling (CHF 80k–400k/yr recurring vendor spend for 10–50 FTE Swiss SMEs); every customer's actual return is computed from their own statements within 30 days — the value equation is self-auditing, which is the point.

---

## Anticipated FAQ — No Pilots Completed

**"Can't my accountant just do this?"**
Your fiduciary books the past correctly — and never asks whether a price is *fair*, because that's not bookkeeping. The benchmark layer requires a peer corpus no single fiduciary has. That's why the white-label tier exists: your fiduciary delivers the review, we supply the engine.

**"Is the benchmark legally safe?"**
Unknown. No corpus or publication is approved. Comparability, privacy, confidentiality, and comparative-publication questions require qualified review; `k ≥ 50` is not a safe harbor.

**"What if I disagree with a finding?"**
Findings are graded, cited to source lines, and the `Verify Yourself` grade exists precisely for judgment calls. Disagreement data feeds the grading thresholds — the corpus learns its own false-positive rate.

**"Do you see my clients' data if I'm a fiduciary?"**
Only explicitly authorized mandates may be processed. Controller/processor roles, fiduciary authority, retention, subprocessors, and cross-fiduciary reuse require documented review; audit consent does not permit benchmark reuse.

**"Why 'Flusswächter'?"**
*Fluss* = flow — cash flow. The product watches the flow of money through your accounts the way a river keeper watches a stream: quietly, continuously, and only shouting when something passes that shouldn't.

---

## 11. Current Pitch to Test

- **To the SME owner:** “Review source-cited payment candidates with a human and learn which issues are real.”
- **To the fiduciary:** “Test whether a careful client review is useful and economically viable under your professional judgment.”
- **To the skeptic:** “No card migration or bank credentials are proposed for the MVP; no peer benchmark or guaranteed saving is promised.”

---

## Companion Documentation

[VALIDATION_REPORT.md](VALIDATION_REPORT.md) · [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md) · [README](README.md) · [Business Plan](BUSINESS_PLAN.md) · [Market Potential](MARKET_POTENTIAL.md) · [Technical Architecture](TECHNICAL_ARCHITECTURE.md) · [Financial Model](FINANCIAL_MODEL.md) · [Wargaming & Consensus](WARGAMING_CONSENSUS.md)
