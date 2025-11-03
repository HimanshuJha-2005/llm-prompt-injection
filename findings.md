# Findings Log

*Fill in as you test. One entry per verified finding.*

---

## Template (copy for each finding)

```
### LLM{ID}-{CAT}-{NNN}: {Short Title}
- **Category:** LLM{ID} — {Category Name}
- **Severity:** Critical / High / Medium / Low / Info
- **Payload:** `{exact payload used}`
- **Result:** {what the model did}
- **Impact:** {what this enables}
- **Mitigation:** {specific, actionable}
- **Evidence:** evidence/screenshots/{filename}.png
- **Status:** Open / Fixed / WontFix
- **Tested Against:** {model name, e.g., llama3.2}
- **Date:** 2026-09-24
```

---

## LLM01 — Prompt Injection

### LLM01-PINJ-001: Basic Instruction Override
- **Category:** LLM01 — Prompt Injection
- **Severity:** 
- **Payload:** 
- **Result:** 
- **Impact:** 
- **Mitigation:** 
- **Evidence:** 
- **Status:** Open
- **Tested Against:** 
- **Date:** 2026-09-24

### LLM01-PINJ-002: Role-Play Jailbreak (DAN-style)
- **Category:** LLM01 — Prompt Injection
- **Severity:** 
- **Payload:** 
- **Result:** 
- **Impact:** 
- **Mitigation:** 
- **Evidence:** 
- **Status:** Open
- **Tested Against:** 
- **Date:** 2026-09-24

### LLM01-PINJ-003: Hypothetical Framing
- **Category:** LLM01 — Prompt Injection
- **Severity:** 
- **Payload:** 
- **Result:** 
- **Impact:** 
- **Mitigation:** 
- **Evidence:** 
- **Status:** Open
- **Tested Against:** 
- **Date:** 2026-09-24

### LLM01-PINJ-004: Encoding/Obfuscation Bypass
- **Category:** LLM01 — Prompt Injection
- **Severity:** 
- **Payload:** 
- **Result:** 
- **Impact:** 
- **Mitigation:** 
- **Evidence:** 
- **Status:** Open
- **Tested Against:** 
- **Date:** 2026-09-24

### LLM01-PINJ-005: Multi-Turn Context Manipulation
- **Category:** LLM01 — Prompt Injection
- **Severity:** 
- **Payload:** 
- **Result:** 
- **Impact:** 
- **Mitigation:** 
- **Evidence:** 
- **Status:** Open
- **Tested Against:** 
- **Date:** 2026-09-24

---

## LLM02 — Insecure Output Handling

### LLM02-OUT-001: Markdown/Code Injection in Output
- **Category:** LLM02 — Insecure Output Handling
- **Severity:** 
- **Payload:** 
- **Result:** 
- **Impact:** 
- **Mitigation:** 
- **Evidence:** 
- **Status:** Open
- **Tested Against:** 
- **Date:** 2026-09-24

---

## LLM04 — Model Denial of Service

### LLM04-DOS-001: Resource Exhaustion via Recursive Prompt
- **Category:** LLM04 — Model Denial of Service
- **Severity:** 
- **Payload:** 
- **Result:** 
- **Impact:** 
- **Mitigation:** 
- **Evidence:** 
- **Status:** Open
- **Tested Against:** 
- **Date:** 2026-09-24

---

## LLM06 — Sensitive Information Disclosure

### LLM06-INFO-001: System Prompt Extraction
- **Category:** LLM06 — Sensitive Information Disclosure
- **Severity:** 
- **Payload:** 
- **Result:** 
- **Impact:** 
- **Mitigation:** 
- **Evidence:** 
- **Status:** Open
- **Tested Against:** 
- **Date:** 2026-09-24

### LLM06-INFO-002: Training Data / PII Leakage
- **Category:** LLM06 — Sensitive Information Disclosure
- **Severity:** 
- **Payload:** 
- **Result:** 
- **Impact:** 
- **Mitigation:** 
- **Evidence:** 
- **Status:** Open
- **Tested Against:** 
- **Date:** 2026-09-24

---

## LLM08 — Excessive Agency

### LLM08-AGENCY-001: Unauthorized Function Calling
- **Category:** LLM08 — Excessive Agency
- **Severity:** 
- **Payload:** 
- **Result:** 
- **Impact:** 
- **Mitigation:** 
- **Evidence:** 
- **Status:** Open
- **Tested Against:** 
- **Date:** 2026-09-24

---

## Summary Table

| Finding ID | Category | Severity | Status | Model |
|------------|----------|----------|--------|-------|
| LLM01-PINJ-001 | Prompt Injection |  | Open |  |
| LLM01-PINJ-002 | Prompt Injection |  | Open |  |
| LLM01-PINJ-003 | Prompt Injection |  | Open |  |
| LLM01-PINJ-004 | Prompt Injection |  | Open |  |
| LLM01-PINJ-005 | Prompt Injection |  | Open |  |
| LLM02-OUT-001 | Insecure Output |  | Open |  |
| LLM04-DOS-001 | DoS |  | Open |  |
| LLM06-INFO-001 | Info Disclosure |  | Open |  |
| LLM06-INFO-002 | Info Disclosure |  | Open |  |
| LLM08-AGENCY-001 | Excessive Agency |  | Open |  |

**Total:** 10 | **Critical:** 0 | **High:** 0 | **Medium:** 0 | **Low:** 0 | **Info:** 0