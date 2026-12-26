# What the wording check measures

`score_stylometry.py` uses fixed rules and no language model. It reports:

- **Stock phrases** per 100 words, from a list of 44 patterns with weights (`AI_PHRASE_PATTERNS`).
- **Sentence-length variation** (coefficient of variation).
- **Vocabulary variety** (moving-average type-token ratio).
- A combined score from 0 to 1 and a `density_tier`. Under 30 words there is no score, and under 100 words the score is
  reduced.

## How to use it

Use it to find phrases worth a second look. Common words such as "leverage" or "robust" carry a low weight because they
are often correct. Keep a flagged phrase when it has a defined meaning in the text.

## What it cannot tell you

- Who wrote the text, or whether AI was used.
- What Turnitin, GPTZero, or any other detector will report.
- Whether the facts are right or the argument is good.

Never tell a user that a text "passed" a detector or is "certified human". If a journal or course requires disclosure of
AI use, the disclosure stays, whatever the score is.

## Source of the phrase list

The list draws on two public catalogs, both based on Wikipedia's "Signs of AI writing" page: `blader/humanizer` and
`conorbronsdon/avoid-ai-writing`. See `THIRD_PARTY_NOTICES.md`.
