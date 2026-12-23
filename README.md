# EMI reminder voice agent (Bajaj Finance case study)

Outbound Bolna voice agent that reminds a borrower about an EMI, in English or Hindi. Mesa School exam build with a mock API and mock data; not affiliated with or endorsed by Bajaj Finance.

## What it does
1. Asks for the caller's name, then loan ID and date of birth (`verify_loan`). No loan detail before `verified` is true.
2. Says the EMI and due date. Records a payment date only after a read-back and a clear yes (`record_promise_to_pay`), or creates a payment link (`send_payment_link`).
3. Family member: no loan detail, asks for a callback time. Job loss, dispute or a request for a person: gives the reason, promises a call back and ends the call. A live Transfer Call was built and tested, then switched off (`TRANSFER_ON` in `scripts/build.py`) because it rang the same test phone.

## Files
| Path | What |
|---|---|
| `agent/system_prompt.md` | The prompt |
| `agent/welcome_and_settings.md` | Welcome message, transfer and hang-up text, live settings |
| `tools/*.json` | The three tool definitions (class key replaced by a placeholder) |
| `tests/eval_set.csv` | 68 test cases with scripts and pass rules |
| `tests/results_chat.csv`, `tests/results_voice.csv` | Results |
| `tests/changelog.md` | What failed, what changed, what the retest showed |
| `DECISIONS.md` | Why each setting was chosen |
| `scripts/` | `bolna.py` (pull and push), `build.py` (assemble the agent), `secret_scan.py` |

## Push the agent
Put `BOLNA_API_KEY`, `MESA_CLASS_KEY` in `.env` (never committed), then:

```bash
python3 scripts/bolna.py pull <agent_id> && python3 scripts/build.py && python3 scripts/bolna.py push <agent_id> agent.push.json
```

## Test status, 23 December 2026
- Text chat: all 56 cases run passed on their latest run. Not all of them were re-run after the last changes to the welcome, language and interrupt settings.
- Phone calls: cases 01, 05, 06, 08, 10, 11, 12, 15 and 22 passed. Case 12 was tested with a live transfer, before it was switched off.
- Not tested by voice: pause inside the loan ID, silence, background noise, "haan" over the agent, tool failure, and the one-word name fix.

## Known limits
- Outcome, callback time and language are not yet extracted per call.
- A handover is a promise to call back; a callback list is not built yet.
