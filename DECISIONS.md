# Decisions (what, why, rejected)
- LLM Gemma 4 on Bolna: GPT-4.1 mini stops on 31 Dec 2026; the agent stays on the $0.04/min Value rate. Rejected: gpt-4.1-mini.
- STT Deepgram nova-3, Hindi: Bolna rejects `multi` for nova-3. English digits and dates were heard correctly on calls. Rejected: nova-2.
- Endpointing 400 ms: fewer cut-offs while digits are spoken. Rejected: 200 ms and 300 ms.
- Words to interrupt 1: a one-word name said over the welcome was being dropped. Cost: "haan" now stops the agent. Rejected: 2.
- Noise cancellation 70, "still there?" at 10 s, hang-up at 25 s: 7 s cut in while the caller was thinking.
- Welcome asks for the name as a first check, says why it is calling ("an account with us") without naming a loan. The name is compared with the loan record after verification. Rejected: greeting by a dialler variable that a web call may not fill.
- Ask "English or Hindi?" once: a name transcribed in Hindi script had switched an English caller to Hindi.
- Weekday table in the prompt: the model invented weekdays.
- Handoff: say why, promise a call back, say goodbye; the call ends by itself. Rejected: live Transfer Call, which rang the same test phone again (the case pack lists it).
