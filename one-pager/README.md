# One pager: Bajaj Finance EMI reminder voice agent

Outbound Bolna agent. It asks the caller's name, verifies loan ID and date of birth, says what is due, then records a payment date after a clear yes or creates a payment link. Family members get no loan detail. Job loss, disputes and requests for a person get the reason, a promised call back and a goodbye.

- [Prompt](prompt.md)
- [Tool JSON](tools/) (class key replaced by a placeholder)
- [Test log](test_log.md): 9 cases passed by phone, 56 in text chat
- [Eval set, 68 cases](../tests/eval_set.csv)

Known limits: outcome extraction is not set up, the live transfer was switched off after testing, and a callback list is not built yet, and silence, noise and tool failure are not tested by voice.
