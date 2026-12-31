# Flusswächter — Value Proposition

**"Pay CHF 79–149/mo → Recover CHF 3,000–15,000/yr — verified against your own bank data and your own peer group."**

This document is the deep-dive Value Proposition for the two buyers Flusswächter is built for, the sub-2-minute "Aha!" experience that sells it, the quantified value equation with Swiss worked examples, and the structural reasons incumbents cannot follow — plus the legal guardrails that keep a solo operator out of every regulator's crosshair.

---

## 1. Persona A — The Swiss SME Owner / Finance Lead (5–100 FTE)

### 1.1 Who they are

- The company is a GmbH/AG in trades, services, light manufacturing, agency work, or B2B SaaS. 5–100 FTE. No CFO. **567,551 of 631,801 Swiss enterprises (89.8%) are micro-enterprises with fewer than ten people** `[E: BFS STATENT 2024]` — there is no admin department; there is the owner in the evening, or the person who also answers the phone.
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

- ≈12,800 Swiss accounting/fiduciary firms (NOGA 6920) `[E: BFS STATENT 2024]` serve the long tail of SMEs; the association-reachable core (TREUHAND|SUISSE ~4,300 members + EXPERTsuisse ~800 member firms) is where the white-label channel starts. Commodity bookkeeping (TVA declarations, annual close) is being commoditized by AI — Fiduza-class bexio apps already auto-extract `camt.053`/PDF/CSV. Their differentiation is under pressure from both AI tooling and fee compression.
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

## 4. Quantified Value Equation — Worked Swiss Examples

**"Pay CHF 79–149/mo → Recover CHF 3,000–15,000/yr."** The math, using the recurring-leak classes the engine actually detects. **`[ILLUSTRATIVE EXAMPLES — not empirical outcomes; every customer's actual recovery is computed from their own statements within 30 days.]`**

| Leak class | Realistic worked example | Annual recovery |
|---|---|---|
| **Telecom/IT overpricing vs. peers** | 12-person GmbH pays Swisscom business bundle CHF 189/mo; peer median across **n=340** comparable Swiss GmbHs: CHF 134/mo. Renegotiation letter sent with benchmark attached → provider concedes to CHF 145/mo. | **CHF 528/yr** (and every year after) |
| **Duplicate SaaS seats** | Two project-management tools (Asana + a legacy tool nobody cancelled), 11 stale licenses, one tool up 30% since March | **CHF 1,800–3,600/yr** |
| **Silent insurance/energy renewal hikes** | Liability insurance renewed at +14% (CHF 2,850 → CHF 3,250) after a claims-free year; renewal snapped, renegotiated or switched before *Kündigungsfrist* | **CHF 400–900/yr** |
| **FX/PSP fee creep** | 22% of card volume routed through an international-surcharge-heavy method mix; Stripe FX +2% on EUR invoices never noticed | **CHF 800–2,400/yr** |
| **Duplicate payments** | Supplier paid twice (portal + email invoice both processed), CHF 1,180 credit requested and received | **CHF 1,200–3,000/yr** (episodic but real) |
| **Zombie subscriptions** | 23 forgotten recurring charges totalling CHF 11,460/yr — the illustrative Scyron-class run shows this is *normal*, not exceptional; Flusswächter's ledger keeps them dead | **CHF 1,000–4,000/yr** |

**Blended: CHF 3,000–15,000/yr recovered against CHF 948–1,788/yr paid — a 3–10× first-year return, verified against the customer's own data.** After year one, the benchmark and radar layers carry the retention: drift returns, prices move, and the report keeps earning.

**Time value (the second currency):** the owner reclaims part of the admin drag that the German KfW-Mittelstandspanel benchmarks at ~32 hrs/month *per company* (median 15) — a German benchmark `[E: KfW Research 2025; Swiss impact not measured]`; the fiduciary gains a per-client advisory review that takes minutes, not hours.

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

### 6.5 Benchmark Ledger Integrity — the Cold-Start Contract

The peer benchmark is the moat, and moats can be faked into oblivion. The ledger's integrity rules are product law, published on the marketing site itself:

1. **Opt-in only.** Benchmark participation is a separate, explicit consent — a customer can buy the Leak Audit without ever feeding the ledger.
2. **Anonymization at the boundary.** Vendor-level observations are normalized (size/sector/language-region buckets) before they touch the corpus; no fiduciary, client, or counterparty is ever identifiable in an output.
3. **The k ≥ 50 floor.** No benchmark renders below 50 normalized observations for that vendor × size × sector cell. A missing benchmark is shown as *"not yet enough peer data"* — honesty as a feature.
4. **Explicit `n=` on every claim.** "n=340" is printed with the median, the p25–p75 band, and the vintage (quarter of observation).
5. **Seeding without synthetic data.** The 10-fiduciary pilot cohort seeds the first cells; we never fabricate observations to make a benchmark look mature. Empty categories stay empty until real data exists.
6. **Longitudinal drift tracking.** The ledger stores *sequences*, not snapshots — which is what enables "your vendor raised prices 30% since March" and what makes the asset appreciate: a corpus of *Swiss SME vendor price history* does not exist anywhere else, public or private.

### 6.6 Metrics We Publish About Ourselves

| Metric | Published as | Why |
|---|---|---|
| Verified-finding accuracy (audited quarterly by the fiduciary cohort) | Public dashboard | The trust product is the accuracy record |
| Benchmark coverage (vendors × cells ≥ k=50) | Public counter | Shows the moat compounding in real time |
| Letter-template response outcomes (customer-reported) | Aggregate only | Closes the loop from finding to recovered CHF |
| Support tickets per user per year | Public | The passivity claim, auditable |

A company whose product is "we tell you the truth about your money" must be conspicuously truthful about its own. That symmetry is the brand.

---

## 7. Strict Guardrails (Non-Negotiable Product Law)

1. **Zero human negotiation.** No negotiators, no calls, no "we handle it for you" — the user sends every letter. This keeps us 100% inside "read-only analytics + document generation" and outside any agency/intermediation characterization (and out of `Counterweight` territory by design).
2. **Zero funds custody.** We never hold, move, or touch client money. No payment intermediation, no refund forwarding → 100% outside FINMA/Banking Act.
3. **revDSG/nFADP aggregation firewall.** Peer-benchmark participation is explicit opt-in; data is normalized and anonymized at the aggregation boundary; benchmarks are suppressed below **k ≥ 50 normalized observations**; every displayed benchmark carries its explicit `n=`. Swiss-hosted infrastructure.
4. **False-positive trust gate.** Every finding graded `Verified` (deterministic hash/IBAN/invoice match) / `Probable` / `Verify Yourself`, with source-line citations. A single false accusation ("you were double-billed by Post" — wrong) can kill word-of-mouth in the tight-knit Swiss SME scene; the grading system and the 10-fiduciary vouching cohort are the engineered defense.
5. **No personalized investment/insurance advice.** "Which PSP is cheaper" is factual published-price comparison and peer statistics — not regulated advice; deliberately commission-free so no VVG-style intermediary characterization can arise.

---

## 8. Competitive Position at a Glance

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

## 9. Objection Handling (the first 10 sales conversations)

- *"ChatGPT can read my statement."* — It can read one statement once. It cannot remember that VendorSoft was CHF 189 in March, cannot hold a `Kündigungsfrist` calendar for 40 vendors, and has never seen what 340 peer GmbHs pay. The detection is the commodity; the continuity and the benchmark are the product.
- *"We already have bexio."* — Perfect. Keep it. We read the same `camt.053` exports your fiduciary already downloads; nothing migrates, nothing changes hands.
- *"Is my data safe in Switzerland?"* — Swiss-hosted, revDSG/nFADP-aligned aggregation firewall, read-only, no credential custody, opt-in benchmarking with k ≥ 50 suppression.
- *"What if your benchmark is wrong?"* — You'll see the `n=` on every claim, the normalization method, and your own raw statements side by side. Below 50 observations, we show nothing.
- *"We're too small for this."* — The 5–20 FTE segment is exactly the unserved band: too small for consultants, too big for memory.

## 10. Value Equation by Segment Size (Sanity Check)

| Segment | Recurring vendor spend [A] | 3% leakage | Price | Return |
|---|---|---:|---:|---:|
| 5 FTE GmbH | CHF 80k/yr | CHF 2,400/yr | CHF 948/yr | 2.5× |
| 12 FTE GmbH | CHF 160k/yr | CHF 4,800/yr | CHF 948/yr | 5.1× |
| 50 FTE AG | CHF 300k/yr | CHF 9,000/yr | CHF 1,788/yr | 5.0× |
| 100 FTE AG | CHF 400k+/yr | CHF 12,000+/yr | CHF 1,788/yr | 6.7×+ |

`[A]` = planning assumption anchored on Finance Expert R1 modeling (CHF 80k–400k/yr recurring vendor spend for 10–50 FTE Swiss SMEs); every customer's actual return is computed from their own statements within 30 days — the value equation is self-auditing, which is the point.

---

## FAQ (the questions we actually get asked in pilots)

**"Can't my accountant just do this?"**
Your fiduciary books the past correctly — and never asks whether a price is *fair*, because that's not bookkeeping. The benchmark layer requires a peer corpus no single fiduciary has. That's why the white-label tier exists: your fiduciary delivers the review, we supply the engine.

**"Is the benchmark legally safe?"**
It is factual, published-price and aggregated-statistics comparison — not regulated advice. We are deliberately commission-free (no vendor kickbacks), so no intermediary characterization can arise, and we never tell you *what to do* — we tell you what the data says, and hand you a letter template.

**"What if I disagree with a finding?"**
Findings are graded, cited to source lines, and the `Verify Yourself` grade exists precisely for judgment calls. Disagreement data feeds the grading thresholds — the corpus learns its own false-positive rate.

**"Do you see my clients' data if I'm a fiduciary?"**
Only the mandates you register, under your control, with anonymization applied at the aggregation boundary. Cross-fiduciary benchmarks use normalized aggregates only.

**"Why 'Flusswächter'?"**
*Fluss* = flow — cash flow. The product watches the flow of money through your accounts the way a river keeper watches a stream: quietly, continuously, and only shouting when something passes that shouldn't.

---

## 11. The One-Sentence Pitch, Per Audience

- **To the SME owner:** *"Your bank already tells us everything. We just read it properly — and tell you what your peers pay."*
- **To the fiduciary:** *"Your clients' statements are already on your desk. Turn them into the advisory review AI can't, under your brand."*
- **To the skeptic:** *"No card migration. No bank credentials. No calls. Cancel anytime — after you've seen the first Leak Report."*

---

## Companion Documentation
[README](README.md) · [Business Plan](BUSINESS_PLAN.md) · [Market Potential](MARKET_POTENTIAL.md) · [Technical Architecture](TECHNICAL_ARCHITECTURE.md) · [Financial Model](FINANCIAL_MODEL.md) · [Wargaming & Consensus](WARGAMING_CONSENSUS.md) · Sibling repo: [`kvasir-inc/nebenkost`](https://github.com/kvasir-inc/nebenkost)
