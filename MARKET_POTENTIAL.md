# MARKET POTENTIAL — `Flusswächter` (`kvasir-inc/flusswaechter`)

> **Validation status (2026-12-31):** Corrected market hypothesis, not independent validation. **Current decision:** paid audit-first pilot; benchmark deferred. See [VALIDATION_REPORT.md](VALIDATION_REPORT.md) for direct sources and exact locators.
> `[E]` = independently checked evidence · `[A]` = assumption · `[U]` = unverified · `[C]` = contradicted. Uncorrected market, competitor, TAM, and panel claims below are historical hypotheses, not current decision evidence.
**Swiss SME spend-audit concept**
*Status: Corrected market hypothesis, not independent validation · Date: 2026-12-31*
*Tagging: `[E]` = independently checked evidence · `[A]` = planning assumption · `[U]` = unverified · `[C]` = contradicted. Direct sources and locators: [VALIDATION_REPORT.md](VALIDATION_REPORT.md).*

---

## 1. Product thesis in one paragraph

The current test is a narrow, paid audit-first product for Swiss SMEs and fiduciaries: manual `camt.053` import, matching AP/contract documents, duplicate candidates, observed payment changes, recurring-charge inventory, source citations, and human confirmation. Peer benchmarks are a **deferred option**, not an existing corpus or proven moat. No application, paying customers, or realized savings have been demonstrated.

---

## 2. Macro & Structural Demand Evidence and Assumptions

### 2.1 The buyer pool is large, fragmented and under-tooled
- **629,975 of 631,801 market-economy enterprises have fewer than 250 employees (2024)**; 567,551 are micro-enterprises and 52,618 small `[E: BFS STATENT CSV, 2026-08-20]`. These are employee/headcount bands, **not FTE**.
- The claimed 5–99 band sums to **122,749**, not a 5–100 total; its detailed split was not retrieved from a primary BFS table `[U]`. Treat ~122,700 as pending a custom BFS tabulation and exclude 100-employee firms from the cited total.
- **12,772 firms** operate in NOGA 692000 (audit/tax/accounting/fiduciary, 2024) `[E: BFS PXWeb px-x-0602010000_105]`. This is not a commercially reachable count. The claimed ~5,100 association-reachable firms is `[U]`: TREUHAND|SUISSE reports individual *and* firm members, EXPERTsuisse could not be verified, and overlap is unknown.

### 2.2 Payment & AP drag is measurable, chronic and rising
- **42% of Swiss B2B invoices are paid late**; chasing costs 2–5% of the overdue amount; total late-payment drag ≈ **3–5% of turnover** `[E: BePaid 2025]`.
- Swiss SMEs pay suppliers on average after **37 days** (vs. 30-day terms); **80%+ experienced payment delays** in the last 12 months `[E: Coface Payment Practices, Switzerland, 2025]`.
- `[E: Intrum European Payment Report 2025 — CH country report]` corroborates elevated late-payment prevalence. Every duplicate or mis-coded payment in this environment flows through bank statements that **Swiss banks have emitted as ISO 20022 `camt.053/054` since 2016** — the input format is standardized by regulation, which is why a zero-migration parser is feasible at solo-dev economics `[E: ISO 20022/SIX SIS mandate]`.

### 2.3 Vendor & SaaS spend waste is quantified and large
- Zylo's 2026 release says organizations leave **36% of licenses unused measured against industry-recommended utilization levels**, not that only 54% are actually used `[E: Zylo, 2026-01-29]`. It is vendor-controlled enterprise data, not Swiss SME evidence.
- The cited Procr.io, Productiv, seven-duplicate-subscription, and Beancount 20–35% figures lack retrievable primary methodology or are vendor-blog assertions `[U]`; do not use them as empirical recovery rates.
- `[A1]` CHF 80k–400k annual recurring indirect spend and 2–5% leakage are unsupported planning assumptions for Swiss SMEs. The arithmetic is **CHF 1.6k–20k potential exposure**, not proven recoverable cash or realized savings.

### 2.4 The 2026 vendor-side repricing asymmetry (why the leak re-opens every year)
- SaaS vendors increasingly run **annual/algorithmic price increases and seat-true-up mechanics** while Swiss SME contracts carry **silent auto-renewal (stillschweigende Verlängerung) clauses with tight *Kündigungsfristen*** `[A2: synthesis of Zylo/Procr SaaS-pricing findings + standard Swiss B2B contract practice; not a single-statistic claim]`.
- Consequence: the leakage re-creates itself after every cleanup — which is precisely the retention mechanic (Finance Expert charter test #5, "re-earn the fee every month"). Flusswächter's renewal radar (45-day pre-deadline push, mobile capture of renewal notices) operationalizes this: **the vendor reprices automatically; the SME's counter-move is automated for CHF 79–149/mo.**

### 2.5 Why the demand curve steepens in 2026–2027
- AI-native procurement/pricing on the **vendor side** (dynamic quotes, seat audits) vs. Excel + memory on the **SME side** — a widening asymmetry `[A3]`.
- The ingestion substrate is commoditized (§4), meaning the *cost of serving* is falling faster than the *size of the leak* — the window where a solo operator can build the benchmark corpus before platform players bother is 18–36 months `[A4]`.

---

## 3. Bottom-up TAM / SAM / SOM (explicit formulas)

### 3.1 Swiss beachhead
| Step | Formula | Result | Status |
|---|---|---|---|
> **Historical TAM/SAM/SOM table — superseded.** Complete canonical P50/P25 assumptions and outputs are in [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md#canonical-validation-baseline-supersedes-historical-model-below). Corrected filtered TAM scenario: **CHF 19.11M–23.89M** `[A]`. Y3 net ARPU is CHF 108.45; revenue CHF 210,501.45; exit MRR CHF 20,930.85; pre-tax scenario profit CHF 175,081.94. These are scenarios, not demand evidence, ARR, net income, or forecasts. Full P25 series and formulas are in the model and [VALIDATION_REPORT.md §4](VALIDATION_REPORT.md#4-financial-baseline-and-corrections).

### 3.2 DACH expansion (Phase 2, from Y2–Y3)
- Germany: **~3.4M KMU** and ISO 20022 `camt.053` universally standard `[E: ISO 20022 EU-wide payment-market adoption; DE KMU count per IfM Bonn ~3.4M — pin vintage in FINANCIAL_MODEL.md]`.
- The forensic engine is format-identical; only the benchmark panel needs per-country build-out (DE telecom/insurance/SaaS vendors). AT adds ~360k KMU `[E: WKO KMU statistics]`.
- Expansion is **data-led**: each country multiplies the benchmark corpus value, not just the seat count — DE/AT peer medians raise benchmark credibility for CH export-facing clients `[A11]`.

### 3.3 Why SOM is capped by trust, not by demand
The verified demand datum (42% late payments, 54% unused licenses, Sparquai selling the same job at CHF 290+/mo with human phone calls `[E: sparquai.site]`) establishes WTP. The binding constraint is the **false-positive trust gate**: a wrong "you were double-billed by Post" accusation in the tight-knit Swiss SME scene is unrecoverable word-of-mouth damage `[E: Finance Expert R1/R2 trust analysis]`. Hence the mandatory launch gate — 10-fiduciary vouching cohort before public launch — is a *market-access* requirement, not just an ops nicety.

---

## 4. Competitive Matrix — Panel-Era History With Targeted Source Corrections

> Uncorrected rows retain panel-era labels and are not independently validated; see the document validation banner.

Legend: ✅ = yes · ⚠️ = partial/limited · ❌ = no. Columns: **(1)** Migration required to adopt, **(2)** `camt.053` native ingestion, **(3)** Forensic duplicate/creep audit of *historical* statements, **(4)** Cross-SME anonymized Swiss vendor price benchmarks, **(5)** Fiduciary white-label/multi-mandate, **(6)** Verified public pricing.

| Competitor | (1) Migration | (2) camt native | (3) Forensic audit | (4) CH benchmarks | (5) Fiduciary WL | (6) Verified pricing |
|---|---|---|---|---|---|---|
| **Flusswächter (proposed)** | ❌ none (file upload) | planned | planned candidates | deferred; no corpus | deferred | CHF 79 / 149 / 249 hypotheses |
| **Zylo** | enterprise SaaS workflow | not established | unused-license/redundancy workflows | ✅ pricing benchmarks informed by $100B+ processed spend | not established | enterprise; narrow Swiss SME gap `[U]` |
| **Pleo** (DK) | ✅ corporate cards + receipt flow | ⚠️ bank feeds | ⚠️ expense-level only | ❌ | ❌ | £8–18/user/mo `[E: pleo.io]` |
| **Moss** (DE) | ✅ cards + modules | ⚠️ | ⚠️ | ❌ | ❌ | free ≤3 users; quote above `[E: getmoss.com]` |
| **Payhawk** (UK/BG) | ✅ cards + AP | ⚠️ | ⚠️ 2/3-way match | ❌ | ❌ | £149/mo Growth; AI agents $299+ `[E: payhawk.com]` |
| **Spendesk** (FR) | ✅ cards + AP | ⚠️ | ⚠️ duplicate detection | ❌ | ❌ | quote-only `[E: spendesk.com]` |
| **Perk Spend (ex-Yokoy, Zürich-founded)** | ✅ enterprise card programme | ⚠️ | ⚠️ AI validation | ❌ | ❌ | $9–13/user/mo `[E: perk.com]` |
| **Soldo** (UK/IT) | ✅ budget wallets | ⚠️ | ❌ | ❌ | ❌ | from £27/mo `[E: soldo.com]` |
| **bexio** | ✅ full ERP adoption | ✅ (banking module) | ❌ | ❌ | ⚠️ Treuhandpakete CHF 10–19/client/mo `[E: treuflow.ch]` | from CHF 35/mo `[E: bexio.com]` |
| **AbaNinja / Abacus** | ✅ ERP ecosystem | ✅ | ❌ | ❌ | ⚠️ AbaPlato portal CHF 1–9/client/mo; AI CHF 0.05/box `[E: treuflow.ch]` | AbaPlato CHF 78/user/mo `[E: treuflow.ch]` |
| **Accounty (SEBONA Treuhand)** | ⚠️ booking workflow `[U]` | `[U]` | `[U]` | `[U]` | `[U]` | Claimed CHF 29/mo all modules `[U: direct site HTTP 403]` |
| **norman.finance** | ⚠️ solo/SME bookkeeping | ✅ KI-Belegerkennung | ❌ | ❌ | ❌ | CHF 9/mo Pro (Einzelfirma) `[E: norman.finance comparison]` |
| **Numezis** (Geneva-hosted) | ✅ admin-agent platform | ✅ camt.053/054 + read-only bLink | ⚠️ reconciliation, not forensic statement audit established | ❌ Swiss peer benchmarks not established | ⚠️ "Fiduciaries" solution page | CHF 0 / 99 / 399 / 1'999 per company/month incl. VAT `[E: banking hero and pricing headings]` |
| **Fiduza** (Zürich, founded 2026) | ⚠️ works *with* existing books (Banana, bexio, Crésus, Topal, Winbiz…) | ✅ bank reconciliation + statement ingest | ❌ (booking prep, not forensic) | ❌ | ⚠️ Kundenportal für Treuhänder | CHF 49/mo first company + CHF 15/each; CHF 0.25/booking credits; DE/FR/IT/EN; MCP server for ChatGPT/Claude `[E: fiduza.com]` |
| **Scyron.ai** | — fiduciary/AI accounting automation | — | — | ❌ | — | `[E via R3 docket; public pricing not re-verified in MA searches — flag]` |
| **LumaBill** | ⚠️ | ✅ CAMT.053/CSV import + reconciliation | ❌ forensic audit not established | ❌ Swiss peer corpus not established | ⚠️ | Default annual display CHF 7.50/15.83/24.17 per month = CHF 90/190/290 annually `[E: “Bank & Revolut” and plan cards]` |
| **Axolot** | ⚠️ | ✅ `camt.053` categorization, 30+ CH banks | ❌ | ❌ | ❌ | `[E: axolot.ch — IT R3 §F5d]` |
| **Phacet** | ⚠️ CFO/KMU AI agents over card+bank data | ✅ | ⚠️ duplicate/subscription detection agents (5–15% savings claim) | ❌ | ❌ | `[E: phacetlabs.com — IT R3 §F5e]` |
| **Saldora** | banking infra | ✅ `camt.053/054`, pain.001, SIX-validated | ❌ | ❌ | ❌ | `[E: saldora.ch — IT R3 §F5c]` |
| **Aboscan** (consumer) | ❌ | ✅ camt/CSV/PDF/screenshots | ⚠️ subscription finder only | ❌ | ❌ | €24.99 one-off `[E: aboscan.app — IT R3 §F5f]` |
| **Sparquai** (CH) | ❌ files + phone call | ⚠️ manual submission | ✅ Abo- & Ausgabenregister, KI + human check | ❌ | ❌ | **CHF 290 / 590 / 890 per month**, call-based, no self-serve, min 3-month `[E: sparquai.site]` |
| **Klyrenta** (CH) | ❌ pre-*payment* checker | ❌ page-based PDF upload | ⚠️ duplicate supplier invoices, changed-IBAN/fraud checks pre-payment | ❌ found | ✅ fiduciary receipt inbox CHF 79/149/299 per month for 10/20/60 client folders; white-label depth `[U]` | Invoice plans CHF 39/mo (200 pages), CHF 129/mo (1,000) `[E: pricing headings]` |
| **Kostenradar** (DE, self-hosted) | ⚠️ | — | ⚠️ | ❌ (DE scope) | ❌ | `[E via R3 docket; DE market only]` |
| **ki-blick.ch** (CH consultancy) | service, not SaaS | — | ⚠️ AI invoice-audit service | ❌ | ❌ | benchmark CHF 50–200/mo `[E: ki-blick.ch]` |

### Observed Whitespace — Not Proof of Absence
The reviewed sample shows a **narrower** whitespace than the panel claimed. Zylo advertises pricing benchmarks; Klyrenta publishes fiduciary plans; Phacet, Aboscan, Klyrenta, and Sparquai overlap detection workflows. A narrow anonymous longitudinal Swiss SME benchmark gap remains `[U]`, not a proven empty field. Sparquai's prices indicate commercial activity, not willingness to pay or realized savings. See [VALIDATION_REPORT.md §2.1](VALIDATION_REPORT.md#21-market-and-commercial-claims) for records M1–M14 and exact locators.

---

## 5. Search intent, organic channels & the fiduciary multiplier

### 5.1 Keyword clusters (DE / FR / IT)
- **DE (primary):** "Doppelzahlungen finden", "doppelt bezahlte Rechnungen", "Abos kündigen Firma", "SaaS Kosten senken KMU", "Ausgaben prüfen KMU", "Kostenleak", "Vertragsfristen verpassen", "Kündigungsfrist Software". Modest volume but **high intent and zero incumbent content dominance** `[A12: volume estimates pending SEO-tool check in TECHNICAL_ARCHITECTURE.md §GTM]`.
- **FR (Romandie):** "vérifier ses abonnements entreprise", "dédoublonner les factures", "coûts récurrents PME" — structurally unserved by German-first competitors `[A13]`.
- **IT (Ticino):** "verificare abbonamenti azienda", "costi ricorrenti PMI" — same pattern `[A13]`.
- **Free-tool funnel:** "Abo-Scanner für Firmenkonto" (single-file instant leak teaser, CHF 0, one page = the entire top of funnel; Aboscan proves one-off parsing demand at €24.99 `[E]`).

**Comparative-publication boundary:** no public index is approved. Any later comparison needs objective, verifiable, like-for-like methodology, neutral phrasing, and qualified UWG review. Any `k` threshold is an internal coverage/privacy risk control, **not a statutory safe harbor**. The former `k ≥ 200` publication rule is not relied upon `[U]`.

### 5.2 The quarterly PR engine (unique to a data-moat product)
- **"Swiss SME Telecom & SaaS Price Index"** — a quarterly, anonymized, n-disclosed benchmark report (e.g., "median Swiss GmbH pays CHF 74/mo for a 50/10 fibre line; 25th percentile CHF 49") is inherently press-quotable (NZZ/Blick/Inside-IT class outlets covered unclaimed-WHT "billions" angles the same way `[E: FI R1 E8 pattern]`) and is only publishable by whoever holds the corpus — i.e., us. Each issue is both PR and benchmark-tier lead gen `[A14]`.

### 5.3 Fiduciary multiplier dynamics
- Channel math: CHF 249/mo white-label × 15 mandates means a fiduciary effectively resells at ~CHF 16.60/mandate/mo cost — well under the CHF 50–200/mo `[E: ki-blick.ch benchmark]` or CHF 290+/mo `[E: sparquai.site]` alternatives, so margin is theirs to keep. Each onboarded fiduciary (a) imports batch volume that grows the benchmark corpus, (b) vouches publicly for false-positive discipline, (c) refers direct SME accounts they decline to serve `[A15]`.
- Launch gate (consensus-locked): 10-fiduciary vouching cohort; `Verified/Probable/Verify-Yourself` grading on every finding; benchmarks suppressed below **k ≥ 50** normalized observations with explicit `n=` disclosure; revDSG/nFADP aggregation opt-in; Swiss-hosted storage `[E: CONSENSUS_DECISION §3 guardrails]`.

---

## 6. Market risks & defenses

| # | Risk | Class | Defense |
|---|---|---|---|
| R1 | **False-positive trust collapse** (one wrong accusation kills word-of-mouth) | Existential | `Verified` grade only on deterministic hash/IBAN/invoice matches; `Probable` requires corroboration; `Verify-Yourself` for the rest; every finding cites the source statement line. 10-fiduciary gate pre-launch `[E: consensus lock]`. |
| R2 | **bexio/Abacus ships a "cost check" feature** | High | Structurally unlikely: they monetize their own bookkeeping worldview; a cross-client price corpus requires ingesting *competitor-agnostic* data they don't hold `[E: IT R3 §F5/F6 reasoning]`. Defense: benchmark panel + fiduciary neutrality (works with any bank/ERP export). |
| R3 | **Phacet/Sparquai-class entrant copies the audit** | Medium | Expected and survivable — audit is the hook, not the moat. The copyable layer is the feature; the non-copyable layer is 12–24 months of longitudinal Swiss price points `[A16]`. Speed-to-corpus is the real race. |
| R4 | **Benchmark cold-start** (no credibility below ~k=50 per vendor category) | Medium | Launch audit-only pricing (CHF 79) first; benchmark tier gated at corpus maturity; publish `n=` honestly from day one (suppression is itself a trust signal) `[E: consensus guardrail; A17]`. |
| R5 | **revDSG/nFADP aggregation scrutiny** | Medium | Explicit opt-in aggregation firewall, Swiss hosting, no resale of client data, documented legal review before benchmark tier ships `[E: consensus guardrail]`. |
| R6 | **SME churn after first "aha"** (cleanup done → why pay?) | Medium | Monthly re-earn design: renewal radar (45-day Kündigungsfrist pushes), price-drift alerts, and the benchmark tier that re-benchmarks every quarter. Finance models 1.5–2% monthly churn only if the monthly report stays decision-relevant `[A18]`. |
| R7 | **Card-suite giants (Pleo/Moss/Payhawk) add forensic audit** | Low–Med | Their economics are per-card/transaction — they monetize spend *flow*, not spend *truth*; benchmark corpus is outside their roadmap incentives `[A19]`. |

---

## 7. Canonical Alignment

---

## 8. Sibling documents (this repository)

Full panel-era dossier at [`github.com/kvasir-inc/flusswaechter`](https://github.com/kvasir-inc/flusswaechter), retained as history unless corrected above:
- [`README.md`](README.md) — product overview & quick facts
- [`BUSINESS_PLAN.md`](BUSINESS_PLAN.md) — GTM sequencing & fiduciary pilot design
- [`VALUE_PROPOSITION.md`](VALUE_PROPOSITION.md) — persona value math & finding taxonomy
- [`TECHNICAL_ARCHITECTURE.md`](TECHNICAL_ARCHITECTURE.md) — deterministic core, agent fleet, revDSG posture
- [`FINANCIAL_MODEL.md`](FINANCIAL_MODEL.md) — P50/P25 cashflow, churn & margin model (source of the canonical Y3 numbers)
- [`WARGAMING_CONSENSUS.md`](WARGAMING_CONSENSUS.md) — 3-round adversarial history, kill evidence & 5/5 sign-off

*(The unavailable `round5_market_analyst.md` artifact and related portfolio claims are `[U]`; no current portfolio conclusion relies on them.)*
