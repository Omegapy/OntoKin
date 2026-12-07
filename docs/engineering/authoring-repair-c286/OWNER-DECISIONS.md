# The owner's decisions of C286

TASK-017; REQ-012, REQ-001. The question was asked in one message, in the session, through the client's question
dialog, after the day-1 report. It is reproduced word for word below, with its options and the owner's answer, read
back from the session record. The times are those of the session record (UTC): the question was asked at 23:38:37 on
2026-12-06 and answered at 06:51:46 on 2026-12-07, America/Denver.

- Asked: 2026-12-07T06:38:37Z
- Answered: 2026-12-07T13:51:46Z

The authorization is dated after the scripted checks of PHASE-005 were committed (`406a899f`, pushed at about
06:38Z) and before any attempt of a model in this scope: no attempt has started, and this record is committed before
the sequence script's first launch, which reads [evidence/AUTHORIZATION.json](evidence/AUTHORIZATION.json) from the
checkout's HEAD.

## D1. The authorization of the model attempts (REQ-012; the plan's DEC-010)

Question, as asked:

> C286 authorization of model attempts (REQ-012; the plan's DEC-010). On your subscription: claude-opus-5-5 at effort medium, through the kept client 2.1.332 (SHA-256 5b8214f8…700f), with C285's limits of an attempt: a construction 50 tool calls, 900 s, 25,000 output tokens and 1,600,000 cache-read tokens; every other kind 30 calls, 600 s, 15,000 and 1,000,000. Numbers: up to 20 development attempts on the ten practice cases (one round of 10, at most 10 more to check repairs); 30 after-attempts on the ten spent variants (A01–A30, C284's pilot order); up to 30 for one second after-measurement, used only after a missed exit measure and a revised design; and 6 further launches, used only for a launch that started no attempt. Ceiling: 12,000,000 counted tokens over all attempts of the scope; after it no launch starts. For scale, with 0.2 C285's 30 OntoKin attempts counted at least 9,059,018 tokens and C284's ten practice attempts 2,490,830. Neither figure nor the ceiling is a price or a guarantee. No attempt starts before your answer is committed, and each run is announced in a message of its own first. Do you authorize these attempts?

Options, as offered:

- **Authorize as stated (Recommended)**: Recorded word for word in OWNER-DECISIONS.md and AUTHORIZATION.json and committed before any attempt. The development round (10 attempts, about 10 minutes at C285's pace) then follows a notice of its own.
- **Do not authorize**: No attempt starts. The record says so, and the scope closes under REQ-001 with the scripted checks as its result, in the decision record.

The owner's answer: **Authorize as stated (Recommended)**

## What the decision puts on record

D1 authorizes, on the owner's subscription:

- the model `claude-opus-5-5` at effort `medium`;
- the kept client 2.1.332, SHA-256 `5b8214f8f082f3187420b27b4063b9b4f4d9412cd66ea436d6d1966ad582700f`, the
  executable that C285 used, beside the clone under `OntoKin-local/tools/`; nothing is installed, updated or removed;
- the limits of an attempt that C285 used, from C284's pilot plan: a construction 50 tool calls, 900 s, 25,000 output
  tokens and 1,600,000 cache-read tokens; every other kind 30 tool calls, 600 s, 15,000 output tokens and 1,000,000
  cache-read tokens;
- up to 20 development attempts on the ten practice cases: one round of 10 (DEC-012) and at most 10 more that check
  repairs;
- 30 after-attempts on the ten spent variants, A01 to A30 in C284's pilot order for the OntoKin route (DEC-011);
- up to 30 attempts of one second after-measurement, used only after a missed exit measure and a revised design;
- 6 further launches, used only for a launch that started no attempt;
- a ceiling of 12,000,000 counted tokens over every attempt of the scope, after which the sequence script starts no
  further launch.

The estimate given with the question (C285's 30 OntoKin attempts counted at least 9,059,018 tokens; C284's ten
practice attempts 2,490,830) is neither a price nor a guarantee. No figure in money is stated. Each run is announced
to the owner in a message of its own before it starts.
