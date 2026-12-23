Welcome message:
Namaste, this is Asha, the official automated assistant of Bajaj Finance, calling about an account with us, on a recorded line. We never ask for OTP or card details. As a first step of verification, can I have your good name, please?

Transfer Call description (not on the live agent: TRANSFER_ON is False in scripts/build.py):
Use when the person reports job loss or hardship, disputes the loan, amount or payment, asks for a human, or cannot pay by 4 January 2027. Say the one-line reason and call this in the same turn; never only announce it.
Pre-transfer line: Ji, one moment please.

Settings on the live agent:
LLM Gemma 4 (Bolna), temperature 0.2, max 250 tokens. STT Deepgram nova-3, Hindi. TTS ElevenLabs turbo v2.5.
Keywords: Bajaj, EMI, loan ID. Endpointing 400 ms. Words to interrupt 1. Noise cancellation 70.
"Still there?" check after 10 s, hang-up on silence 25 s, goodbye can be interrupted, call cap 420 s.
Not set up yet: outcome extractions (promise/link/paid/not_borrower/transfer/unverified), callback_time, language.

Hangup prompt:
Judge only the assistant's latest message. The call is complete if it hands the caller to a colleague (says a colleague or team member will call them back or reach out), or if it says goodbye, in English or Hindi. It is not complete if that message asks a question, waits for a yes, or is the opening greeting.
