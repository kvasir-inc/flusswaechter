# Flusswächter — Validation Report

**Issue:** [#1](https://github.com/kvasir-inc/flusswaechter/issues/1) · **Date:** 2026-12-31
**Baseline reviewed:** `main` at `cf5a26a57ad8d1a1ebb365d5527913c79338bb78`, including the later Round-5 documentation commits
**Method:** Desk research and internal consistency analysis only; no customer data, interviews, pilots, or implementation

## 1. Decision

**PIVOT to a small, paid, audit-first validation pilot. DEFER the peer-benchmark product and public index. STOP the current row-level benchmark design and the broad ten-week build plan.**

The evidence supports testing whether a manual statement review can produce accurate, useful candidates for Swiss SMEs. It does **not** support the current claims of proven savings, willingness to pay, an empty competitive field, reliable financial returns, or an anonymized benchmark moat.

A narrow pilot is justified because the problem is plausible, `camt.053` provides useful booked-payment data, and several paid adjacent products indicate commercial activity. A broader build is not justified until accuracy, paid value, per-mandate economics, and retention are measured.

### Evidence Labels

- **[E]** independently checked external evidence;
- **[A]** planning assumption or proposed decision threshold;
- **[U]** unverified or not retrievable;
- **[C]** contradicted by the cited evidence or by internal arithmetic.

All web sources below were accessed **2026-12-31**. The built-in search provider returned HTTP 402, so direct read-only fetches were used. This report is not legal, tax, regulatory, or compliance certification.

## 2. Evidence Register

*Dossier section references below identify the claim’s location in the reviewed `cf5a26a` baseline before correction. Current canonical sections are linked from [README.md](README.md).*

### 2.1 Market and Commercial Claims

| ID | Claim and dossier location | Source record | Supported proposition and limitations | Verdict |
|---|---|---|---|---|
| M1 | Swiss enterprise counts; README “Problem”, MARKET §2.1 | **Primary:** BFS, [STATENT CSV](https://dam-api.bfs.admin.ch/hub/api/dam/assets/36734598/master), 2026-08-20; [KMU release](https://statistik.admin.ch/de/asset/36870356), 2026-11-05 | CSV supports 631,801 market-economy enterprises, 629,975 with <250 employees, 567,551 micro, and 52,618 small. Size is employees/headcount, **not FTE**. The detailed 5–9/10–19/20–49/50–99 split was not retrieved from a primary table. | Partly [E]; FTE label [C] |
| M2 | 12,772 fiduciary/accounting firms; MARKET §2.1 | **Primary:** BFS PXWeb, [table px-x-0602010000_105](https://www.pxweb.bfs.admin.ch/api/v1/de/px-x-0602010000_105/px-x-0602010000_105.px), updated 2026-08-20 | Direct query supports 12,772 Swiss institutional units in NOGA 692000 for 2024. It does not measure commercially reachable firms or association membership. | [E] |
| M3 | ~5,100 association-reachable firms; README “Market”, MARKET §2.1 | **Primary:** [TREUHAND\|SUISSE organisation](https://www.treuhandsuisse.ch/zentralverband/organisation), n.d.; [EXPERTsuisse](https://www.expertsuisse.ch/), n.d. | TREUHAND\|SUISSE says “gut 4'300 Einzel- und Firmenmitglieder” (individual **and** firm members). EXPERTsuisse returned 403; the ~800-firm claim and inter-association deduplication were not verified. | [U] |
| M4 | “Only 54% of paid licenses are used”; BUSINESS §2.1, MARKET §2.3 | **Primary/vendor:** Zylo, [2026 SaaS Management Index](https://zylo.com/news/2026-saas-management-index), 2026-01-29 | The release says **36% unused measured against industry-recommended utilization levels**. It does not substantiate 54% actual usage. Vendor-controlled enterprise data; full methodology is form-gated; not Swiss SME evidence. | [C] as cited |
| M5 | 15–25% recovery, 20–35% waste, 53% unused, seven duplicate subscriptions; MARKET §2.3 | **Secondary/vendor:** [Beancount article](https://beancount.io/blog/2026/08/17/saas-subscription-audit-stop-paying-unused-software-guide), 2026-08-17; [Procr.io](http://procr.io/), n.d.; [Productiv resources](https://www.productiv.com/resources), n.d.; [Zylo index](https://zylo.com/2026-saas-management-index), 2026 | Beancount asserts 20–35% without sample or methodology. Procr.io did not resolve; Productiv redirected to an unrelated site; accessible Zylo material did not support seven duplicates. No reliable recovery rate was established. | [U]; not decision evidence |
| M6 | CHF 80k–400k indirect spend and 2–5% leakage; README, VALUE_PROPOSITION §4, MARKET §2.3 | No direct Swiss SME study was retrieved. Related sources are enterprise-SaaS or unsupported vendor assertions. | These remain **[A]**. Arithmetic is CHF **1.6k–20k** potential exposure, not proven recoverable cash. Late-payment statistics concern receivables timing, not this leakage thesis. | [U] as [E]; retain only as [A] |
| M7 | Sparquai proves CHF 290+ willingness to pay; BUSINESS §2.3, FINANCIAL_MODEL §2 | **Primary/vendor:** [Sparquai official site](https://sparquai.site/), n.d. | Advertises CHF 290/590/890 per month + 8.1% VAT, human phone review, and a three-month minimum. It explicitly says **“Ein Einsparversprechen geben wir nicht ab.”** No customer counts or realized savings are published; price display is not proof of sales or equivalent scope. | Partly [E]; WTP inference [U] |
| M8 | “Incumbents have no peer benchmarks”; README, BUSINESS §2.3, MARKET §4 | **Primary/vendor:** [Zylo platform](https://zylo.com/), n.d. | Zylo advertises **“pricing benchmarks informed by $100B+ in processed spend.”** This contradicts the broad absence claim. No evidence was retrieved for anonymous longitudinal named-vendor benchmarks for Swiss 5–100-employee SMEs; that narrow gap remains unverified. | Broad claim [C]; narrow gap [U] |
| M9 | Phacet is a feature-sized point agent; MARKET §4 | **Primary/vendor:** [Phacet pricing](https://www.phacetlabs.com/pricing), n.d.; [supplier-control agent](https://www.phacetlabs.com/ai-agents/control-supplier-billing-and-reduce-overpayments), n.d. | Current pricing is Pro $69/month, Studio $299/month, Studio Max from $799/month. It advertises historical invoice upload, duplicate/anomaly detection, and price checks with CSV/PDF/Excel/ERP inputs. Native `camt.053`, Swiss peer benchmarks, and the dossier’s savings claim were not verified. | Partly [E]; dossier understatement [C] |
| M10 | Klyrenta has no fiduciary channel; MARKET §4 | **Primary/vendor:** [Klyrenta pricing](https://klyrenta.ch/pricing), n.d. | Published fiduciary receipt-inbox plans are CHF 79/149/299 per month for 10/20/60 client folders. Invoice pre-payment plans are CHF 39/month for 200 pages and CHF 129/month for 1,000. Historical `camt` forensics and white-label branding were not established. | Fiduciary-absence claim [C] |
| M11 | Aboscan is subscription-finder only; MARKET §4 | **Primary/vendor:** [Aboscan](https://aboscan.app/), n.d. | Advertises CSV/PDF/CAMT/MT940/screenshot import, recurring-payment detection, duplicate services, price increases, and renewal deadlines. It is a closer low-cost substitute than the matrix suggests; no fiduciary white-label or cross-SME corpus was found. Current pricing was not relied upon. | Partly [E] |
| M12 | Accounty CHF 29 all modules with `camt.053/054`; BUSINESS §2.3 | **Primary/vendor:** [SEBONA/Accounty](https://sebona-treuhand.ch/), n.d. | Direct verification returned HTTP 403. Price and capabilities were not independently confirmed. | [U] |

**Competitive conclusion:** the reviewed sample shows a **narrower** whitespace than the dossier claims. Marketing pages cannot prove market absence, and no exhaustive capability-tested competitor census was performed.

### 2.2 Technical, Privacy, and Standards Claims

| ID | Claim and dossier location | Source record | Supported proposition and limitations | Verdict |
|---|---|---|---|---|
| T1 | `camt.053/054` meaning and SPS version; README FAQ, TECHNICAL §1 | **Primary:** SIX, [ISO 20022 page](https://www.six-group.com/en/products-services/banking-services/payment-standardization/standards/iso-20022.html), [Cash Management IG v2.3](https://www.six-group.com/dam/download/banking-services/standardization/sps/ig-cash-management-sps-2026-en.pdf), [Business Rules v3.3](https://www.six-group.com/dam/download/banking-services/standardization/sps/business-rules-sps-2026-en.pdf), 2026-02-20, effective 2026-11-14 | `camt.053` is the account statement; `camt.054` is a debit/credit notification, not universally a QR-reference detail avis. SPS 2026 Cash Management IG is v2.3 and Business Rules v3.3. SIX describes voluntary market practice, not universal regulation or identical implementation. The English IG cover says SPS 2025 while the release page/German IG/Business Rules say SPS 2026; this documentation inconsistency is flagged. | [E]; dossier wording [C] |
| T2 | Bank CSV is uniform and universal; TECHNICAL §1 | **Primary bank documentation:** [PostFinance handbook](https://www.postfinance.ch/content/dam/pfch/doc/480_499/499_39_de.pdf), 2026-04; [Raiffeisen CAMT/CSV](https://www.raiffeisen.ch/rch/de/hilfe-und-kontakt/e-banking/camt-dateien-herunterladen.html), modified 2026-11-03; [Migros CSV export](https://www.migrosbank.ch/de/hilfe/neues-ebanking/wie-erstelle-ich-einen-kontoauszug-online.html), modified 2024-03-21 | Banks document selectable/configurable exports and product-specific mappings. No common Swiss CSV column dictionary was established; actual field completeness requires real samples. | Uniformity claim [C]; coverage [U] |
| T3 | Amount+IBAN/hash can verify a duplicate; TECHNICAL §2 | **Primary:** SIX Cash Management IG v2.3, especially pp. 9, 15–16, 29–38, 61–109, 2026 | Amount, currency, direction, and dates are standard capabilities; counterparty and references are optional/procedure-specific. `AcctSvcrRef` can identify the same bank event across messages, not two erroneous AP payments. Reversals, installments, refunds, and overlapping files require booking-level review. A hash proves provenance, not the real-world conclusion. | [C] |
| T4 | Pseudonymized/HMAC data is anonymized and end-to-end compliant; TECHNICAL §4 | **Primary/regulator:** [FADP record](https://www.fedlex.admin.ch/eli/cc/2022/491/en), Act 2020-09-25, inspected consolidation 2023-09-01, Arts. 5–6, 9, 16–17, 24, 31–32; [FDPIC cloud](https://www.edoeb.admin.ch/en/data-processing-in-the-cloud), updated 2026-05-18, headings “The relationship between cloud provider and customer” and “The obligations of cloud users”; [FDPIC AI](https://www.edoeb.admin.ch/en/ai-and-data-protection), updated 2026-11-10, heading “Transparent information”; **technical:** [WP216](https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf), 2014-04-10, §3.1 and §4; [NIST SP 800-188](https://csrc.nist.gov/pubs/sp/800/188/final), 2023-09, Abstract | FADP applicability is fact-specific for identifiable natural persons; corporate confidentiality can matter independently. WP216 §3.1 states **“Pseudonymisation is not a method of anonymisation”**; §4 addresses singling out, linkability, and inference. NIST SP 800-188 Abstract says to evaluate release risks and says agencies can “perform re-identification studies.” FDPIC’s cloud introduction names processors, sub-processors, security, and third-country transmission; “Transparent information” requires purpose, functionality, and data sources to be transparent. English Fedlex text is non-official; this is not a current-law legal opinion. | Guarantee claim [C] |
| T5 | `k ≥ 50` proves anonymity or a legal safe harbor; TECHNICAL §4 | **Research:** [Sweeney, k-Anonymity](https://doi.org/10.1142/S0218488502001648), 2002-10, formal model in §3; [Machanavajjhala et al., l-Diversity](https://doi.org/10.1145/1217299.1217302), 2007-03, homogeneity/background-knowledge analysis; [NIST IR 8053](https://csrc.nist.gov/pubs/ir/8053/final), 2015-10, Abstract | Formal `k` does not prevent homogeneity, background-knowledge, linkage, or inference attacks. NIST IR 8053 Abstract states: **“some de-identified data can sometimes be re-identified.”** These works do not create an aggregate-cell legal threshold. Rounding and an unspecified epsilon flag do not establish safety. | Safe-harbor claim [C] |
| T6 | `count(*)` measures peer coverage and materialized aggregates stay current; TECHNICAL §3–4 | **Primary technical documentation:** PostgreSQL 16, [aggregate functions](https://www.postgresql.org/docs/16/functions-aggregate.html), `count(*) → bigint` entry; [materialized views](https://www.postgresql.org/docs/16/sql-creatematerializedview.html); [REFRESH](https://www.postgresql.org/docs/16/sql-refreshmaterializedview.html), Description, metadata 2026-11-12 | The `count(*)` entry says **“Computes the number of input rows”**, not distinct contributors. REFRESH Description says it **“completely replaces the contents of a materialized view”** and that old contents are discarded; deleting base rows does not itself refresh released views, exports, caches, or backups. | [C] |
| T7 | Swiss hosting is end-to-end; BUSINESS §6.4, TECHNICAL §4/§6 | **Primary/regulator/vendor:** FDPIC cloud guidance above, introduction and “The relationship between cloud provider and customer”; [Google regions](https://docs.cloud.google.com/compute/docs/regions-zones), updated 2026-12-28, region table `europe-west6`; [Google DPA](https://cloud.google.com/terms/data-processing-addendum), n.d., §10.1; [OpenAI data controls](https://developers.openai.com/api/docs/guides/your-data.md), n.d., ZDR/data-controls sections; [OpenAI residency](https://developers.openai.com/api/docs/guides/data-residency.md), n.d., “Data residency” and Europe sections | FDPIC’s introduction says cloud use requires attention to **“(i) the use of processors and sub-processors, (ii) the security of data processing and (iii) the transmission of personal data to third countries.”** Google’s region table locates `europe-west6` in Zurich, but that does not prove end-to-end residency. Actual LLM/Paddle/Postmark providers, endpoints, regions, DPAs, subprocessors, logs, and support access are undocumented. Zero retention does not mean no transient processing or onward transfer. Actual movements are unknown, not proven breaches. | End-to-end claim [U] |
| T8 | Bank payment + PDF can determine VAT treatment; TECHNICAL §2 | **Primary:** [VAT Act SR 641.20](https://www.fedlex.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250101/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250101-de-html.html), consolidation 2025-01-01, Arts. 25–29; [ESTV VAT rates](https://www.estv.admin.ch/en/vat-rates-switzerland), updated 2026-04-09 | Invoice content and input-tax deductibility require additional facts and conditions; multiple rates exist. The inspected consolidation is historical and transaction-specific current-law completeness was not established. | Tax-verdict claim [C]; qualified review required |

The missing inline artifact `round5_market_analyst.md` was not present in the repository and is **[U]**; this report does not rely on its conclusions.

## 3. Product and Data Feasibility

| Capability | Supported conclusion | Not supported | Minimum additional evidence | MVP decision |
|---|---|---|---|---|
| Duplicate payments | Repeated-outflow **candidate** and gross exposure where bookings and references exist | Amount+IBAN does not confirm duplication; distinct references may be separate invoices; identical references are stronger but still not proof | Complete account/credit context, invoice/credit note, AP allocation, installments/reversals/refunds, reviewer confirmation; later credit for recovery | **Include candidate review queue**; no “Verified duplicate” or recovered-CHF headline |
| Price creep | Observed payment amount/frequency changes; like-for-like unit-price change after scope normalization | “Silent,” unauthorized, or avoidable increase from bank totals alone | Contracts/invoices/notices with SKU, period, quantity/seats/usage, currency, tax, discounts | **Include “payment changed” alerts** |
| Zombie seats/subscriptions | Recurring-spend inventory, run-rate, last-seen date, invoiced seat count where available | Actually unused/unneeded seats or avoidable spend from recurrence alone | Contract seat counts, admin/SSO assignments, usage logs, owner confirmation, cancellation terms | **Inventory/review prompt only**; defer zombie classification |
| FX/PSP leakage | Explicit bank-fee inventory; effective rate only with complete gross-to-net matching | Embedded PSP markup, optimal routing, or leakage from a net debit alone | PSP settlements, orders/card/chargeback data, fee invoices, tariff versions, FX confirmations, alternatives | **Defer leakage claims**; optional explicit-fee inventory |
| VAT miscoding | Invoice arithmetic/completeness anomaly; document-versus-GL mismatch if coding is supplied | Correct purchase-VAT treatment, deductibility, tax due/refund, or savings | Invoice/credit note, VAT status, nature/place of supply, GL tax code/return, acquisition context, qualified review | **Defer tax verdicts**; optional arithmetic warnings |
| Renewal deadlines | Explicit dates and transparent candidate calculations from supplied documents | Binding deadlines inferred from recurring debits or invoice due dates; universal adequacy of 45 days | Complete contract/amendments, notice/receipt rules, user/vendor confirmation | **User-confirmed explicit dates with configurable alerts only** |
| Peer benchmarks | Own historical baseline; later descriptive statistics for a genuinely comparable opted-in sample | Market/fair price, representativeness, confirmed overpayment, or savings from raw row counts | Distinct contributors, validated SKU/unit taxonomy, coverage/selection-bias analysis, privacy QA, outcomes | **Defer**; manual one-SKU pilot only |

### Finding and Money Labels

- **Detected exposure:** observed candidate, spend, delta, or run-rate—not necessarily an error.
- **Suspected → confirmed error:** alternatives begin open; contextual evidence and human review resolve them.
- **Estimated avoidable spend:** action-specific counterfactual with volume, horizon, costs, and uncertainty.
- **Realized savings:** refund/credit received or verifiably applied, or measured like-for-like post-action reduction net of costs.

`Verified match` may describe deterministic evidence of a match. It must not be shortened to “Verified duplicate,” “confirmed error,” or “recovered CHF.”

## 4. Financial Baseline and Corrections

The canonical, simplified model is [FINANCIAL_MODEL.md](FINANCIAL_MODEL.md). It uses one account definition and visible formulas. All commercial inputs remain **[A]**.

| Derived scenario | Y1 | Y2 | Y3 P50 |
|---|---:|---:|---:|
| Monthly ARPU from stated tier mix | CHF 106.50 | CHF 117.00 | CHF 120.50 |
| Recognized revenue | CHF 45,528.75 | CHF 156,897.00 | CHF 233,890.50 |
| Exit MRR | CHF 9,052.50 | CHF 15,795.00 | CHF 23,256.50 |
| Pre-tax scenario profit | CHF 29,431.16 | CHF 129,560.76 | CHF 199,211.48 |

Key corrections:

- The stated Y3 55%/35%/10% mix produces **CHF 120.50 ARPU**, not CHF 126. Recognized revenue is not exit ARR.
- Average annual revenue across all firms is **CHF 778.80**; payer-only ARPU is **CHF 1,298**. The 20–25% spend filter gives **24,540–30,675 firms**, not 120k–125k. Corrected filtered TAM scenario: **CHF 19.11M–23.89M**.
- Channel-weighted CAC is **CHF 49.75–83.25 [A]**. Break-even at CHF 110 monthly contribution is **10–12 accounts [A]** after rounding up.
- Itemized overhead is CHF 2,040/year; the Y3 CHF 15,500 assumption leaves **CHF 13,460 unitemized**.
- Annual-billing COGS formulas are corrected in the model. Fiduciary COGS must be measured **per client mandate** before claiming a blended margin.
- Former LTV omitted annualization and is withdrawn. Current churn, margin, CAC, and founder-hour figures have no cohort evidence.
- CHF 3,000–15,000 against CHF 948–1,788 fees spans **1.68–15.82×**, not 3–10×. These are scenarios, not realized returns.
- Sensitivity is limited to ARPU and account volume in the canonical model; no unsupported elasticity is invented.

## 5. Benchmark Feasibility and Privacy Decision

**Decision: DEFER. Stop the current `ledger_observation` design and do not implement or publish from it.**

1. **Row-level versus aggregate-only:** exact derived monthly price and `tenant_pseudonym` are stored per row. Only the materialized view is aggregate; the base table is not anonymous or aggregate-only.
2. **Contributor counting and identity:** a contributor is a **distinct SME/mandate deduplicated across fiduciaries**, not a row, fiduciary tenant, or rotatable HMAC. The former `HMAC(tenant_uuid)` plus `UNIQUE` could collapse different SMEs under one fiduciary. `count(*)` counts rows, and the displayed SQL lacks the claimed suppression/pooling implementation. After final pooling, pre-aggregate repeated observations to one value per SME per cell before contributor counting and percentiles. `COUNT(DISTINCT tenant_pseudonym)` alone is insufficient after key rotation.
3. **Pseudonym and `k`:** keyed HMAC permits recomputation and longitudinal linkage by the key holder. Fifty rows are not a `k`-anonymous microdata release or legal safe harbor. Exact price, vendor, time, region/size, overlapping releases, homogeneity, and background knowledge require formal re-identification analysis.
4. **Rotation and erasure:** “per-tenant key” conflicts with the singular HMAC formula. Rotation changes deduplication/deletion identifiers. Base-row deletion does not refresh materialized views or remove exports, caches, backups, and prior publications. Key-rotation design is conditional on any future pseudonymous system; the manual pilot needs only a restricted contributor roster and an erasure procedure, not a production KMS/key hierarchy.
5. **Comparability and cold start:** sector is claimed but absent from the schema; headcount, canton, SKU, and seats are not bank fields. Even if every one of 85 accounts were a distinct SME, 85 is the maximum before opt-in and segmentation. The initial 10×3–5 pilot provides only 30–50 mandates. `85 × 12 × 20` rows does not demonstrate 50 distinct contributors in 15–25 useful cells; trailing quarters can repeat contributors. M7–M9 unlock is **[U]**, not proven impossible.
6. **External processing:** provider, endpoint, region, configuration, DPA, subprocessors, logs, and support access are undocumented. “Swiss end-to-end” and “non-reversible” claims must be withdrawn until evidenced.
7. **Retention and incident wording:** default `camt_entry_xml` storage conflicts with transient/raw-only-opt-in language. FADP Art. 24 uses “as quickly as possible” for qualifying FDPIC notifications and conditional data-subject information; it does not support a blanket customer-notice-within-72h rule.

### Smallest Later Benchmark Pilot — Not Performed Here

After the audit pilot and privacy/processor review, manually normalize **one vendor, one exact SKU/unit, one quarter** using existing invoice/contract evidence where possible. Audit-pilot consent/authorization is **not** benchmark-reuse permission: the later pilot needs a separately documented opt-in/legal basis, purpose limitation, and minimization. Use no new raw bank rows and publish no percentile. Two reviewers independently classify the same records. Proposed gate **[A]**: at least 90% agreement on at least 30 records spanning at least 10 distinct SMEs; smaller samples are inconclusive, not a pass. Scale only toward at least 50 distinct eligible SME contributors after final pooling, followed by formal singling-out/linkability/inference assessment (including dominant contributors and overlapping releases) and independent security/privacy and qualified legal review. The 50-contributor gate is a coverage/suppression input, not proof of anonymity, legality, or residency. Stop if viable comparability or supply requires the current raw-row pseudonymous design.

### Security Review

**Approved — `@cyber-security`, 2026-12-31.** The initial review approved the pivot with required changes ([review 1](https://github.com/kvasir-inc/flusswaechter/issues/1#issuecomment-8256597190)); a consistency follow-up identified two companion-document fixes ([review 2](https://github.com/kvasir-inc/flusswaechter/issues/1#issuecomment-8256714457)); both were closed and the final review approved the documents ([final approval](https://github.com/kvasir-inc/flusswaechter/issues/1#issuecomment-8256729303)). Corrections cover contributor identity, proportionate controls, separate audit/benchmark purposes, qualified sample gates, conditional KMS wording, and exact source locators. Residual risks remain explicit in §5 and §8; this is technical review, not legal certification.

## 6. Smallest Next Experiment and Kill Criteria

Run a **six-month, paid, concierge-first audit pilot** before building the broad platform. Use one bank/product’s version-tested `camt.053`, 12 months of statements, and matching AP/contract documents for **5 paid fiduciary design partners covering 10–15 distinct SMEs**. Add a second bank only after the first passes. Obtain consent and use secure handling; no real data was collected for this report.

Scope: deterministic normalization, booking-level technical deduplication, source citations, candidate duplicates, observed payment changes, recurring-charge inventory, human confirm/reject workflow, and optional user-confirmed explicit renewal dates with configurable email alerts. No external LLM, automated VAT/FX/zombie/peer verdicts, mobile/PWA scope, or recovered-CHF headline.

**Data classification and purpose:** CAMT/CSV/XML, AP/contracts, normalized bookings, findings/review rationales, logs, and exports remain confidential and potentially personal. Hashes prove provenance only. Audit-pilot authorization does not permit benchmark reuse; any later benchmark requires separate opt-in/legal basis and minimization. “No external LLM” does not mean “no external processor”: inventory storage, email, support, billing, backups, regions, contracts, and subprocessors as applicable, and minimize email-alert content.

**Proportionate controls:** the manual concierge pilot needs a restricted contributor roster, encrypted transport/storage, least-privilege access, documented retention, and deletion verification. Signed uploads, malware/XML checks, and server-side cross-tenant isolation tests are required before a **software upload pilot**, not as prerequisites that force a platform build for the manual pilot.

| Gate | Proposed threshold **[A]** | Action if not met |
|---|---|---|
| Data feasibility | Report field completeness and parse failures by bank/product; all material missing-field classes have a manual fallback | Stop or narrow the supported export; do not claim universal coverage |
| Finding quality | At least 90% reviewer precision on at least 30 evaluated candidates and no unresolved severe false confirmed error | Less than 30 is inconclusive, not a pass; otherwise recalibrate or stop |
| Paid value | At least 2 of 5 accounts demonstrate realized net benefit above fees and at least 3 of 5 renew | Pivot the wedge or stop; survey interest does not count |
| Operating load | Founder/operator time stays at or below 5 hours/week | Roll back scope; do not hide manual work in COGS |
| Benchmark option | Separate opt-in; one-SKU agreement ≥90% on ≥30 records spanning ≥10 distinct SMEs (smaller is inconclusive), then at least 3 useful cells with ≥50 distinct eligible SMEs after final pooling and 5 paid Pro pilot commitments | Keep deferred or stop; no public index |

These thresholds are proposed decision rules, not external evidence. Report sample sizes and uncertainty; do not convert a small pilot into a market-wide generalization.

## 7. Historical Panel Correction

The printed totals average to **91.72/135**, but the dimension rows recalculate to IT 96.0, BA 95.0, Innovator 95.5, Finance 93.0, and Market 93.0: **mean 94.5**, not 91.7. The final-vote table also ranks the sibling first for the Innovator and Market Analyst, contradicting “5/5 unanimous winner #1.” The wargame is retained as a historical brainstorming record with a correction note; neither 91.7 nor 94.5 is market validation.

## 8. Remaining Empirical Unknowns

- Actual bank-field population, parser coverage, false-positive rate, and missing-evidence rates.
- Swiss SME indirect spend, leakage, confirmed errors, realized net savings, and willingness to pay.
- Paid retention, fiduciary activation, per-mandate COGS, CAC, support load, and founder hours.
- Distinct opted-in contributor supply, SKU comparability, selection bias, and benchmark demand.
- Actual processor/subprocessor data flows, retention, erasure, residency, controller/processor roles, fiduciary authority, corporate confidentiality, and comparative-publication requirements.

These unknowns are the reason for the gated pilot; they are not reasons to restore the discarded precision.
