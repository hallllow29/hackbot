# 01 — Voice: write like a hunter, not like a generator

Triagers read hundreds of reports a week. Generated-sounding reports get skimmed and mistrusted; plain, specific ones get
reproduced. The hunter's own past reports (listed in the packet) are the reference — match their tone.

## How good human reports sound
- **First person, past tense for what you did, present tense for how the app behaves.**
  "I created two accounts. The endpoint returns the other account's invoice."
- **Short sentences. One idea each.** If a sentence has two "and"s, split it.
- **Specific nouns, not adjectives.** "returns B's full name, email and home address" beats "exposes sensitive PII".
- **Calm.** No "critical!!", no "severe", no "attacker can fully compromise". The facts carry the weight.
- **Say what you didn't do.** "I did not try to access real customers' orders." Triagers trust this.
- **Admit limits.** "The saleId is a UUID, so an attacker needs it from the cache leak in Part A." Honesty = credibility.
- **Address the reader as "you"** in steps: "Log in as account A. You should see …".

## Words and habits that read as machine-written (lint flags most)
- Filler openers: "It is important to note", "It's worth mentioning", "In today's landscape", "I hope this finds you well".
- Inflated vocabulary: delve, leverage, utilize, robust, comprehensive, seamless, pivotal, meticulous, underscore, plethora.
- Connective padding: Furthermore, Moreover, Additionally (at sentence start, repeatedly), In conclusion.
- Hype: "poses a significant risk", "full compromise", "devastating", "severely impacts the entire platform".
- Formatting tics: bold on every other phrase, em dashes everywhere, emoji, headings for one-line sections,
  bullet lists where a sentence works, "Overview:" labels before every paragraph.
- Symmetric triplets for rhythm ("fast, reliable, and secure"). Real writing is lopsided.
- Restating the title in the summary word for word.

## Replace with
| instead of | write |
|---|---|
| "leverage this vulnerability to" | "use this to" |
| "sensitive information" | the actual fields |
| "could potentially allow" | "allows" (if proven) / leave it out (if not) |
| "a malicious actor" | "an attacker" / "account A" |
| "It is important to note that X" | "X." |
| "This poses a significant security risk" | one sentence of concrete impact |

## Length
Summary 2–4 sentences. Whole report: as short as the bug allows. A simple IDOR fits on one screen.
A chain gets more room, but every paragraph must earn it.
