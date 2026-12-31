# `flusswaechter` — Technical Architecture

> **Validation status (2026-12-31):** Proposed validation outcome, not implementation approval. **Current decision:** paid audit-first pilot; benchmark and broad platform deferred. See [VALIDATION_REPORT.md](VALIDATION_REPORT.md) and [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md).
> Diagrams, schemas, agents, stack, and roadmap below are historical unless explicitly corrected. No external LLM is in the MVP; the row-level benchmark design is stopped; technology selection and qualified legal/privacy review remain open.
**kvasir-inc/flusswaechter · Swiss SME spend-audit concept**
Owner: IT Architect · Status: Proposed validation outcome, not implementation approval · 2026-12-31

> Design contract: deterministic normalization and comparison, source citations, and human confirmation. No LLM computes money or assigns verdicts; no external LLM is in the MVP.

---

## 1. Architectural Philosophy

1. **Deterministic evidence first.** Normalization, technical deduplication, date/amount comparisons, and source citations are versioned deterministic functions. No LLM computes money or assigns verdicts. Hashes prove provenance, not that a payment was erroneous, avoidable, or recoverable; human confirmation separates match from error.
2. **AI agents for the un-machine-readable ~10%.** Multimodal extraction from PDF/photo AP invoices, vendor entity resolution ("Swisscom AG" vs "SWISSCOM (SUISSE) SA" vs "Swisscom Schweiz GmbH"), format self-healing, quadrilingual templating, and tier-1 support. All agent output is **confidence-gated and review-queued**; nothing an agent produces reaches a customer artifact unreviewed if confidence < threshold.
3. **Minimal input and retention.** Start with one bank/product’s version-tested `camt.053` and matching AP/contract documents. SIX defines `camt.053` as the account statement and `camt.054` as a debit/credit notification in SPS 2026 Cash Management IG v2.3 / Business Rules v3.3 (2026-02-20, effective 2026-11-14). Fields and implementations vary; CSV has no established common Swiss dictionary. Add other formats only for a demonstrated use case.
4. **Benchmark deferred.** No cross-client projection is approved. The former row-level price plus tenant-pseudonym design is stopped; distinct SME/mandate contributors, comparability, separate opt-in, and independent privacy review are required before any later test.
5. **Zero human negotiators, zero custody.** The system produces letter templates the user sends themselves. No funds custody or agent-side vendor contact is proposed; regulatory characterization requires qualified review.

---

## 2. Historical End-to-End Pipeline — Superseded

> Panel-era diagram only; it includes external LLM extraction and the stopped benchmark flow. Current sequence: ingest one tested `camt.053` + matching documents → validate → normalize → booking-level deduplication → candidate detection → human confirm/reject → report exposure separately from confirmed error, estimated avoidance, and realized savings.

```mermaid
flowchart TD
    subgraph IN["Ingest (zero-migration)"]
        A1["camt.053 / camt.054 XML\n+ bank CSV upload"]
        A2["AP invoice PDF upload\n(e-mail alias ingest@...)"]
        A3["Mobile capture PWA:\nrenewal notice / price-letter photo,\npush alerts 45d before Kündigungsfrist"]
    end
    subgraph X["Confidence-Gated Multimodal Extractor"]
        B1["camt parser\n(ISO 20022, QRR/SCOR extraction)"]
        B2["PDF/photo OCR + VLM extraction\n→ structured line spans + confidence"]
        B3{"confidence"}
        B4["≥ 0.93 auto-post"]
        B5["0.80–0.92 batched review queue\n(≤ 3 questions per tenant per month)"]
        B6["< 0.80 field-precise rejection"]
    end
    subgraph C["Deterministic Core (pure functions, versioned)"]
        C1["Transaction Normalizer\n(SIG per camt entry: sha256)"]
        C2["Recurring-Payment Segmenter\n(clustering on payee+amount+rhythm)"]
        C3["Anomaly Engine:\nduplicates · price-creep breakpoints ·\nzombie SaaS · FX/PSP fee drift · VAT miscoding"]
        C4["Renewal-Radar:\nKündigungsfrist calendar from contract ledger"]
    end
    subgraph L["Peer Benchmark Ledger (k ≥ 50 k-anonymized)"]
        D1["Normalization:\n(vendor_canonical_id, tier_sku,\nheadcount_band, region, quarter)"]
        D2["Percentile computation\nin-DB, aggregate-only views"]
    end
    subgraph OUT["Delivery"]
        E1["SME Dashboard:\nLeak Report (Verified/Probable/Verify)\n+ CHF quantification + benchmark charts"]
        E2["Fiduciary White-Label Portal\n(up to 15 mandates, branded PDFs)"]
        E3["Mobile push: renewal + drift alerts;\n1-click letter templates (user sends)"]
    end
    A1 --> B1 --> C1
    A2 --> B2 --> B3
    A3 --> B2
    B3 --> B4 --> C1
    B3 --> B5 --> C1
    B3 --> B6
    C1 --> C2 --> C3
    C1 --> C4
    C2 --> D1 --> D2
    C3 --> E1
    D2 --> E1
    E1 --> E2
    E1 --> E3
    C4 --> E3
```

**Current finding and money semantics:**

| Label | Permitted meaning | Prohibited shortcut |
|---|---|---|
| `Verified match` | Deterministic evidence matches the stated rule and links to source entries | Does not mean verified duplicate, confirmed error, or recovered money |
| `Probable match` | Heuristic candidate with alternatives still open | Must not be promoted automatically |
| `Verify yourself` | Low-signal candidate shown outside headline totals | No CHF headline inclusion |
| `Confirmed error` | Contextual evidence and human review resolve the alternatives | Still does not prove recovery |
| `Estimated avoidable spend` | Action-specific counterfactual with horizon, volume, costs, and uncertainty | Not realized savings |
| `Realized savings` | Refund/credit received or verifiably applied, or measured like-for-like reduction net of costs | Requires subsequent outcome evidence |

For duplicates, same IBAN + amount + **same invoice reference** is stronger evidence than distinct references, but still requires context and confirmation. Distinct references may represent separate invoices and must not be promoted by the former `Verified` rule. Source hashes prove provenance, not the real-world conclusion. Detected exposure, confirmed error, estimated avoidable spend, and realized savings are reported separately.

---

## 3. Historical Schemas — Not Implementation-Ready

> No production schema or stack is approved. Examples are retained only to explain review findings. Raw documents require a documented purpose and retention period; default “retention-proof” storage is withdrawn. Benchmark tables are stopped.

```sql
-- Tenant-scoped (never leaves tenant boundary)
CREATE TABLE txn_raw (
  id uuid PRIMARY KEY, tenant_id uuid NOT NULL,
  source_kind text CHECK (source_kind IN ('camt053','camt054','csv','pdf','photo')),
  source_sha256 bytea NOT NULL,          -- dedup + audit anchor
  booking_dt date NOT NULL, amount_cents bigint NOT NULL, currency char(3) NOT NULL,
  creditor_name_raw text, creditor_iban text,   -- raw, tenant-scoped only
  e_ref text,                             -- QRR/SCOR/isr reference
  camt_entry_xml xml,                     -- original entry (retention-proof)
  imported_at timestamptz DEFAULT now(),
  UNIQUE (tenant_id, source_sha256)
);

CREATE TABLE txn_normalized (
  id uuid PRIMARY KEY, tenant_id uuid NOT NULL, raw_id uuid REFERENCES txn_raw,
  vendor_canonical_id uuid,              -- FK to shared ledger (no PII travels)
  direction text CHECK (direction IN ('debit','credit')),
  category_code text, is_recurring boolean, segment_key text,
  sig_sha256 bytea NOT NULL,             -- normalized-entry signature
  extracted_from jsonb                   -- pdf span / camt path provenance
);

CREATE TABLE finding (
  id uuid PRIMARY KEY, tenant_id uuid NOT NULL, run_id uuid,
  kind text CHECK (kind IN ('duplicate','price_creep','zombie_saas','fee_drift','vat_coding')),
  grade text CHECK (grade IN ('verified','probable','verify_yourself')),
  amount_cents_chf bigint,               -- annualized leakage estimate
  evidence jsonb NOT NULL,               -- [{raw_id, line_hash, span}]
  rule_pack_id text NOT NULL,            -- e.g. "dup@1.3.0"
  created_at timestamptz DEFAULT now()
);

CREATE TABLE contract_renewal (
  id uuid PRIMARY KEY, tenant_id uuid NOT NULL, vendor_canonical_id uuid,
  notice_period_days int, auto_renew_on date, next_notice_deadline date,
  source_doc_id uuid,                    -- photo/PDF of the renewal clause
  confirmed_by_user boolean DEFAULT false
);

-- WITHDRAWN historical example only: row-level price plus tenant pseudonym is
-- not aggregate-only or anonymous; count(*) is not contributor coverage;
-- key rotation breaks deduplication/erasure. Do not implement.
-- Shared benchmark ledger (aggregate-only; NO tenant ids, NO raw amounts)
CREATE TABLE ledger_observation (
  id bigserial PRIMARY KEY,
  vendor_canonical_id uuid NOT NULL,
  tier_sku text NOT NULL,                -- e.g. "mobile_fl_5u", "saas_crm_seat"
  headcount_band text NOT NULL CHECK (headcount_band IN ('5-9','10-19','20-49','50-99','100+')),
  region_code text NOT NULL,             -- CH-DE | CH-FR | CH-IT  (canton → language-region)
  period text,                        -- (year, q)
  monthly_cents_chf bigint NOT NULL,     -- normalized unit/month price
  tenant_pseudonym bytea NOT NULL,       -- HMAC(k_ledger, tenant_uuid) — unlinkable raw
  ingested_at timestamptz DEFAULT now(),
  UNIQUE (tenant_pseudonym, vendor_canonical_id, tier_sku, period)
);

CREATE MATERIALIZED VIEW ledger_benchmark AS
SELECT vendor_canonical_id, tier_sku, headcount_band, region_code, period,
       count(*) AS n,
       percentile_cont(0.5) WITHIN GROUP (ORDER BY monthly_cents_chf) AS p50,
       percentile_cont(0.25) WITHIN GROUP (ORDER BY monthly_cents_chf) AS p25,
       percentile_cont(0.75) WITHIN GROUP (ORDER BY monthly_cents_chf) AS p75
FROM ledger_observation
GROUP BY 1,2,3,4,5;
```

**API surface (v1):** `POST /ingest/camt`, `POST /ingest/pdf`, `POST /ingest/photo` (mobile), `GET /report?run=` , `GET /benchmark?vendor=&sku=`, `POST /letters/cancellation` (template render only), `POST /fiduciary/mandates`, webhooks for BullMQ job completion.

---

## 4. Benchmark Boundary — Deferred and Current Design Stopped

Do **not** implement the former `ledger_observation` design. A contributor is a **distinct SME/mandate deduplicated across fiduciaries**, not a row, fiduciary tenant, or rotatable HMAC. Repeated observations must be pre-aggregated to one value per SME per cell after final pooling. HMAC and `k ≥ 50` are not anonymization or legal safe-harbor proof.

A later manual pilot is limited to one vendor, exact SKU/unit, and quarter, with separate documented opt-in/legal basis, two independent reviewers, no new raw bank rows, and no public percentile. Proposed `[A]` gate: at least 90% agreement on at least 30 records spanning at least 10 distinct SMEs; smaller samples are inconclusive. The manual pilot needs a restricted contributor roster and erasure procedure, not a production KMS/key hierarchy. Scale-up requires comparability and selection-bias analysis, formal singling-out/linkability/inference assessment (including dominant contributors and overlapping releases), processor evidence, paid demand, and independent security and qualified legal review. Key-rotation design is required only if a future pseudonymous system is used.

### Historical Design Below — Do Not Implement

> The aggregation, suppression, rounding, hosting, and erasure claims below are panel-era hypotheses, not current guarantees. Actual processor regions, onward transfers, support access, and erasure coverage remain unknown. FADP Art. 24 does not support a blanket customer-notice-within-72h rule. See [VALIDATION_REPORT.md §5](VALIDATION_REPORT.md#5-benchmark-feasibility-and-privacy-decision).

**Aggregation boundary (the load-bearing guarantee):** raw transaction rows live in tenant-scoped tables. The *only* writer into `ledger_observation` is a one-way projection job; the *only* reader of benchmarks is the aggregate view. No API, export, or agent prompt can select from `ledger_observation` by tenant pseudonym; the `tenant_pseudonym` column exists solely for `UNIQUE` de-duplication of a tenant's own repeated observations.

**Legal note (Round-5 audit):** the normalization/apples-to-apples discipline of this section is also a **legal requirement** — under **UWG Art. 3 Abs. 1 lit. e (SR 241)** and **BGE 132 III 414**, price comparisons must be objective, truthful and — for prices — "mengen- und qualitätsmässig" comparable, with the comparison bases disclosed. The `tier_sku` model, `n=` disclosure, numeric blunting and neutral phrasing implement that statutory duty in code.

1. **Quasi-identifier generalization** before projection:
   - `headcount_band`: exact headcount → 5 bands (`5-9, 10-19, 20-49, 50-99, 100+`).
   - `region_code`: 26 cantons → 3 language-region buckets (CH-DE / CH-FR / CH-IT) — never raw canton in the ledger (small cantons would be identifying).
   - `period`: quarter granularity; publishing lag ≥ 1 full quarter.
   - `vendor × tier_sku`: only tiers with ≥ 1 recurring observation pattern; ad-hoc one-offs never projected.
2. **Suppression rule:** a `(vendor, tier_sku, headcount_band, region, quarter)` cell is released **only if `n ≥ 50`**. Below that, the cell is *pooled upward* (band → band+1; region → all-CH; quarter → trailing 4 quarters) until `n ≥ 50`, else `n = 0` ("insufficient peer data" shown honestly — never a fabricated median). Every released benchmark displays its exact `n=`.
3. **Numeric blunting:** released values are rounded to 2 significant figures (CHF 134 → CHF 130) and truncated to the nearest CHF 5 below p50 / above p75 in the UI — a peer cannot reverse-engineer an individual's exact price from the released percentile pair.
4. **Re-identification resistance:** combos like "only SaaS vendor in region CH-IT, band 100+" cannot exist in releases because band/region pooling is applied *jointly* (a cell must satisfy `n ≥ 50` in its own band×region; if not, both generalize). Optional second-layer ε-noise (Laplace, ε=0.5) can be enabled on p25/p75 behind a config flag without touching `Verified`/`Probable` findings, which never cite the ledger.
5. **Crypto & hosting:** per-tenant HMAC key `k_ledger` (KMS-held, rotated yearly) for pseudonyms; TLS 1.3 everywhere; at-rest encryption via managed-disk KMS; **Postgres on Exoscale CH-GVA-2 or Infomaniak, or GCP `europe-west6` (Zürich)** — data never leaves Switzerland or the EEA-adequate Zürich region. revDSG/nFADP: processing basis = explicit consent clause at upload ("anonymized, non-reversible contribution to peer benchmarks"), documented in the consent ledger table with versioned clause text; user can switch a tenant to *private mode* (no projection, benchmark features read-only from pool they don't feed — flagged "non-contributing").
6. **Right to erasure:** tenant deletion cascades `txn_*` + `ledger_observation` rows by `tenant_pseudonym`; historical *released* aggregates are irreversibly blended (by design, k ≥ 50) — documented in the privacy notice, not an edge case.

---

## 5. Historical Background AI Agents — Not Approved

> No external LLM or autonomous agent is in the current MVP. The roster and <3 hrs/week claim below are unvalidated panel-era hypotheses.

| # | Agent | Cadence | Autonomy contract | Human touch |
|---|---|---|---|---|
| 1 | **Vendor Canonicalization & SKU-Drift Agent** | nightly batch | Clusters `creditor_name_raw` variants (LLM fuzzy + IBAN co-occurrence graph) → proposes merges into `vendor_canonical`; detects SKU drift (same vendor, price step + contract change) → drafts `tier_sku` re-mapping. High-precision auto-merge (score ≥0.95, ≥3 co-observed tenants); 0.80–0.95 lands in a weekly review batch | 15 min/week merge review |
| 2 | **Bank/PDF Format-Healing Agent** | on parser failure | When a camt/CSV upload fails schema validation, the agent diffs the parse errors against known bank profiles, patches the parser *config* (never core code) in a branch, runs the 3,000-file golden regression suite, and opens a PR with failing-case fixtures. Unknown banks → guided "export as camt.053" UX fallback | 10 min/month PR merge |
| 3 | **Quadrilingual DE/FR/IT/EN Template & Content Agent** | weekly | Maintains letter templates (cancellation/renegotiation/query), report narratives, SEO pages per vendor × canton × band, from the structured finding objects only — never free-generates legal claims; every template links the deterministic evidence bundle | 20 min/month copy review |
| 4 | **Trace-Grounded Tier-1 Support Agent** | async | Answers "why is this flagged?" only from the finding's `evidence` bundle + rule-pack docs with citations; refuses anything touching tax/legal judgment (hard-coded boundary phrases, DE/FR/IT/EN). Tickets it can't ground → weekly human digest | 30–45 min/week digest |

Failure posture: agent outage degrades to *parser-only* mode (deterministic core keeps running on camt inputs); extraction queue drains with backoff; no customer-visible SLA breach without a status page note.

---

## 6. Historical Shared Rails & Stack — Technology Selection Deferred

> The former shared-module list and sibling-archive claim are historical `[U]`; `round5_market_analyst.md` is unavailable. No Next.js, Drizzle, BullMQ, Redis, cloud, billing, email, or LLM provider is approved. Technology introduction requires a separate MADR and security review; actual processors, regions, contracts, subprocessors, logs, and support access must be inventoried.

**Shared modules (single codebase; the second deployable was archived in the Round-5 audit — the rails are retained for any future Slot-#2 product):** file-ingest API + sha256 dedup; confidence-gated extraction service (VLM + OCR, structured-output prompts); camt.053/054 parser + QRR extraction; PDF/A-3 + Swiss **QR-bill generator** (ISO 20022 QR-IBAN payload, SIX-compliant reference layout); BullMQ job fabric; Paddle MoR billing + tax handling; auth/tenant model; Swiss-hosted Postgres+object storage; l10n pipeline; support-agent runtime.

**Stack:** TypeScript / Next.js (App Router) web + API · Drizzle ORM · Postgres 16 (Exoscale/Infomaniak/Zürich) · BullMQ + Redis · Exoscale SOS object storage · **PWA-first mobile capture** (Expo shell only if push-critical; camera + push work via PWA in v1) · Paddle as Merchant of Record · Postmark email · Claude/GPT via API for extraction/agents with JSON-schema structured outputs · GitHub Actions CI running the golden regression suite on every parser/agent PR.

---

## 7. Delivery Sequence — Current Boundary and Historical Roadmap

**Current sequence:** (1) six-month paid concierge pilot with 5 fiduciary design partners and 10–15 distinct SMEs on one bank/product; (2) narrow software pilot only after accuracy, paid value, per-mandate COGS, and tenant-isolation evidence; (3) separate one-SKU benchmark option after opt-in and privacy/processor review; (4) defer external LLMs, agents, mobile/PWA, VAT/FX/zombie verdicts, white-label GA, DACH, and public index. Gates: [VALIDATION_REPORT.md §6](VALIDATION_REPORT.md#6-smallest-next-experiment-and-kill-criteria).

### Historical Ten-Week Roadmap — Superseded

| Week | Deliverable | Exit criterion |
|---|---|---|
| 1 | Repo, CI, Postgres schema v0, auth/tenants, Paddle sandbox | Tenant can sign up (test mode) |
| 2 | camt.053/054 + CSV parser, dedup, normalizer, `sig_sha256` | 3 banks' real exports parse; golden suite green |
| 3 | Recurring segmenter + duplicate rule (`Verified` path) | First duplicate found on seeded fixture set |
| 4 | PDF/photo extraction service + confidence gate + review queue | ≥85% of 100-sample AP invoices auto-post at ≥0.93 |
| 5 | Anomaly engine v1 (price-creep breakpoints, zombie SaaS, FX/fee) + grading | Report renders with hash-cited evidence |
| 6 | Ledger projection job + k ≥ 50 suppression + benchmark UI charts | Seeded 60-tenant synthetic pool produces honest `n=` outputs |
| 7 | Renewal-radar + mobile capture PWA + push (45-day alerts) | Photo → contract_renewal row → alert fires |
| 8 | Fiduciary white-label portal (15 mandates, branded PDF) + letter templates | Fiduciary pilot export matches spec |
| 9 | Agents 1–4 wired with budgets/dashboards; support boundary phrases | All four run ≥1 cycle unattended |
| 10 | Hardening: consent ledger, deletion cascade, status page, 10-fiduciary vouching cohort onboarding | Pilot sign-off; public launch gate |

---

## 8. Security & Privacy Baseline

Controls are proportionate to the pilot stage. CAMT/CSV/XML, AP/contracts, normalized bookings, findings/review rationales, logs, and exports are **confidential and potentially personal**; hashes prove provenance only. Audit authorization does not permit benchmark reuse.

- **Manual concierge pilot:** restricted contributor roster, encrypted transport/storage, least-privilege access, documented retention, deletion verification, minimized email content, and processor/storage/support/billing/backup inventory.
- **Before software upload:** STRIDE, server-side cross-tenant isolation tests, short-lived signed uploads/downloads, malware scanning, secure XML parsing, strict output encoding, and deletion verification across primary storage, replicas, logs, exports, and backups.
- **Both stages:** record controller/processor roles, fiduciary authority, natural-person versus corporate confidentiality, legal basis, and cross-border disclosures for qualified review. No blanket “end-to-end Swiss,” “anonymous,” “revDSG-compliant,” or “100% outside FINMA” claim. FADP Art. 24 does not support the former blanket 72-hour customer-notice wording.

### Historical Runbook Below — Superseded

- **Secrets:** KMS-held (`k_ledger`, DB creds); no secrets in code/env-commits; Paddle webhook signature check mandatory.
- **Least privilege:** agent runtimes get read-only on `txn_normalized` and write only to agent-owned staging schemas; no agent role can read `creditor_iban` raw column (column-level grant).
- **Incident ladder:** P1 (data exposure/leak suspicion) → disable projection job + rotate `k_ledger` + customer notice within 72h (revDSG duty); P2 (parser regression) → auto-rollback PR + status page; P3 (agent drift) → pin model version, replay last 24h.
- **Backup/restore:** PITR 7 days; quarterly restore drill into a scrubbed staging tenant.
- **Cost guards:** extraction spend per tenant capped (config `extract_budget_chf_per_month`); runaway BullMQ loops killed by idempotency keys on `(tenant, source_sha256, job_kind)`.
- **Change control:** every rule pack and parser profile is semver'd; reports embed `rule_pack_id` + parser version for reproducibility.

---

[VALIDATION_REPORT.md](VALIDATION_REPORT.md) · [MADR-0001](docs/adr/0001-gated-audit-first-pilot.md) · [README](README.md) · [Business Plan](BUSINESS_PLAN.md) · [Value Proposition](VALUE_PROPOSITION.md) · [Market Potential](MARKET_POTENTIAL.md) · [Financial Model](FINANCIAL_MODEL.md) · [Wargaming & Consensus](WARGAMING_CONSENSUS.md)
