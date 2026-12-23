# One pager: Bajaj Finance EMI reminder voice agent

Outbound Bolna agent. It asks the caller's name, verifies loan ID and date of birth, says what is due, then records a payment date after a clear yes or creates a payment link. Family members get no loan detail. Job loss, disputes and requests for a person are handed over.

- [Prompt](prompt.md)
- [Tool JSON](tools/) (class key replaced by a placeholder)
- [Test log](test_log.md): 9 cases passed by phone, including a live handover; 56 in text chat
- [Eval set, 68 cases](../tests/eval_set.csv)

Known limits: outcome extraction is not set up, the handover has been tested on phone calls and not on a web call, and silence, noise and tool failure are not tested by voice.
