---
name: clean-user-facing-text
description: Final hygiene pass on finished, authorized text for readers. Audits and removes suspicious invisible Unicode, and tidies formulaic wording only where a bundled check flags it, while preserving facts, meaning, and the writer's voice. Use when the user asks to find or strip hidden, invisible, or zero-width characters, or to clean or finalize text whose wording is settled (articles, manuscripts, reports, documentation, emails, UI text, Markdown, or HTML prose), or when a project rule or instruction file explicitly requires this workflow. Not for drafting, revising, humanizing, or critiquing prose (text-humanizer), code-only tasks, or undisclosed authorship evasion; leave code, commands, identifiers, paths, APIs, formulas, citations, required disclosures, and verbatim quotations unchanged.
compatibility: "Needs Python."
---

# Clean user-facing text

> **Paths.** `${CLAUDE_SKILL_DIR}` is the folder that holds this SKILL.md. Claude Code fills it in. In other agents, replace it with that folder's path.

Apply a final text-hygiene pass to prose the user owns or is authorized to process. The goal is text that copies, searches, and reads well. It is not to hide AI assistance: decline that part of a request, and never claim that a pass proves who wrote a text or changes what an AI detector reports. Preserve required academic, legal, platform, and regulatory disclosures.

## Workflow

1. Identify the prose that readers will see.
2. Protect non-prose spans:
   - fenced and inline code
   - commands, paths, URLs, identifiers, API names, and exact values
   - formulas, citations, and text the user asks to quote verbatim
3. Preserve every claim, fact, number, name, citation, and requirement. Never invent a detail, name, number, quote, or source to make the prose easier to write or more varied: if a fact is missing, flag the gap rather than fill it. The rewrite may sharpen, compress, or reorder, but it may not add or remove claims.
4. **Measure before.** Inspect the input and run the wording check (see Wording check). Read the report's `density_tier`: rewrite only when it is `high`; for `low` or `medium`, verify the text and otherwise leave the text unchanged. For a flag-only audit that never rewrites, use `--audit`:

   ```bash
   python "${CLAUDE_SKILL_DIR}/scripts/inspect_text.py" --stylometry --json INPUT
   python "${CLAUDE_SKILL_DIR}/scripts/inspect_text.py" --audit INPUT  # detect-only: lists flagged spans, no rewrite
   ```

5. Establish the writing brief before changing prose:
   - use a voice sample only when the user owns it or is authorised to use it; don't imitate another named person
   - when there is no sample, make the prose clear and natural without pretending to imitate a particular person
   - never inject a voice the source lacks: no fake first person ("I've seen this"), invented specifics, forced contrarianism, performed candor, or added stance and personality. Preserve the writer's deliberate rough edges and domain terms rather than scrubbing them
   - keep required disclosures, uncertainty, and the writer's actual point of view
   - pick the voice and domain preset the text fits (see Voice and domain presets); the default is general prose
6. **Clean the characters first.** For text files, run the deterministic Unicode pass before rewriting:

   ```bash
   python "${CLAUDE_SKILL_DIR}/scripts/clean_text.py" INPUT -o OUTPUT --stats --no-normalize-spaces
   ```

7. **Rewrite once.** Edit the flagged prose once, using the wording guidance below:
   - replace formulaic transitions and filler with direct, natural wording
   - keep the concrete details and judgement that make the text recognisable as the writer's
   - treat unusual grammar, repetition, directness, and phrasing as possible voice or accessibility choices; change them only when the user asks or when they create a clear reading problem
   - preserve the requested language, tone, structure, and formatting; never translate unless asked
   - for non-English text, use fluent constructions native to that language rather than English sentence patterns
   - do not add or remove claims merely to increase variation
8. **Clean the characters again,** because an edit can introduce new ones:

   ```bash
   python "${CLAUDE_SKILL_DIR}/scripts/clean_text.py" OUTPUT -o FINAL --stats --no-normalize-spaces
   ```

9. **Compare with the original.** Confirm that every fact, number, name, citation, disclosure, and qualification survived.
10. Return only the polished result unless the user asks for an audit or explanation.

For practical guidance on preserving a writer's voice and removing formulaic prose,
read `references/writing-in-your-voice.md` whenever the user asks to retain or adjust voice.
For what the wording check measures, read `references/wording-check.md`.

## Wording check

`python "${CLAUDE_SKILL_DIR}/scripts/inspect_text.py" --stylometry INPUT` counts stock phrases, measures how even the sentence lengths are, and
combines them into a score from 0 to 1. The report's `density_tier` (`low`, `medium`, `high`, or `uncalibrated` under 30
words) only decides whether the wording needs a pass. `--audit` lists the flagged spans and changes nothing.

It is a list of phrases to look at, not a judgment about the author. It is not an AI detector and does not predict one.
Do not chase a lower score: change a phrase when it is vague or empty, and keep it when it carries meaning.

## Deterministic Unicode pass

If `python` is not found, use `python3` (macOS, Linux) or `py` (Windows).

The scripts use only the Python standard library and never use the network.

Inspect first when editing an existing file:

```bash
python "${CLAUDE_SKILL_DIR}/scripts/inspect_text.py" --stylometry --json INPUT
python "${CLAUDE_SKILL_DIR}/scripts/clean_text.py" INPUT -o OUTPUT --stats --no-normalize-spaces
python "${CLAUDE_SKILL_DIR}/scripts/inspect_text.py" --stylometry --json OUTPUT
```

Use `-` for stdin. Prefer a new `*.cleaned.*` output unless the user explicitly requests in-place editing.

Use `--no-normalize-spaces` by default so NBSP, narrow no-break spaces, figure spaces, and CJK ideographic spaces retain their layout semantics. Normalize spaces only when the user requests it.

Do not use `--aggressive-homoglyphs`, `--nfkc`, or `--strip-emoji-glue` unless the user requests aggressive normalization and accepts possible changes to multilingual text, emoji, directionality, or typography.

The scripts support plain text, source text, Markdown, and HTML source as text. For mixed Markdown or HTML, inspect hit positions first. If a hit falls inside protected code, attributes, or another non-prose span, do not run whole-file cleanup; clean only the prose segments or leave that hit unchanged. Do not pass binary containers such as PDF, DOCX, images, or archives.

For a chat-only response that is not written to a file, perform the rewrite workflow directly. Do not claim that the chat response received a deterministic post-send Unicode filter.

## Wording guidance

1. **Replace stock phrases with specific ones.** "Plays a crucial role in", "a testament to", "in today's fast-paced
   world", and "it is important to note" usually hide the actual point. State it.
2. **Cut empty structure.** Remove "despite X, the future looks bright" closers, forced groups of three, and headings
   or sentences that only announce the next point.
3. **Let sentence length follow the content.** Split a sentence that carries two ideas, and join fragments of one.
4. **Keep the writer's voice and specifics.** Prefer detail already in the source over general wording. Never invent a
   fact (see `references/writing-in-your-voice.md`).
5. **Remove leftover chat text** such as "I hope this helps" or "as an AI". Required disclosures of AI use stay.

## Voice and domain presets

Presets tune how much to change and how much personality to allow. They never
override the fact rules (fiction excepted, see step 3 above).

| Preset | Personality | Rhythm and phrasing | What to eliminate |
| --- | --- | --- | --- |
| General prose (default) | Author's voice first, no injected stance | Mild variation, natural connectors | Stock AI vocabulary, uniform cadence |
| Essay / blog | Stance, asides, mixed feelings welcome | Strong length variation, uneven rhythm | Significance hype, aphorism formulas, rule of three |
| Technical / documentation | Neutral, precise | Moderate variation, short declaratives | Promo language, em dashes, bolded mini-headers; keep code and identifiers intact |
| Academic / professional | Formal, evidence-first | Restrained variation, controlled hedging | Over-claiming verbs, novelty padding, citation dumps; keep required discipline |
| Business / product copy | Plain claims, concrete value | Direct sentences | "Seamless", "empower", vague benefits, rule of three, required disclaimers kept |
| Fiction | Invented detail allowed | Variation to fit the narrator | Uniform cadence, editorial clichés; preserve dialect and quirks |

### Plain-language sub-mode

For procedures, runbooks, errors, and other engineer-facing text, the user may
request a plain-language sub-mode: short common words, one instruction per
sentence, imperative verbs for steps, one meaning per term, and no marketing
adjectives or unbounded hedging. It strips voice deliberately and keeps every claim and requirement. Use the voice-preserving presets above for
essays, posts, and personal prose instead.

## Code boundary

When prose and code are mixed, rewrite prose only. Never rename variables, alter string literals, reformat code, or change executable output as part of this skill. If a Markdown or HTML file contains executable snippets, preserve those spans byte-for-byte whenever practical.

## Reporting

When the user asks for an audit, distinguish:

- **Verifiable:** Unicode characters removed or replaced, with script counts, and the phrases the wording check flagged.
- **Judgment:** the wording that was changed, and why.
- **Not established:** who wrote the text, or what any AI detector would report.

For the characters the script handles, read `references/hidden-characters.md`. For misuse or disclosure questions, read `references/responsible-use.md`.

## Related skills


Run order and the full map: `research-workflow-map`. Invoke these with the Skill tool. If one is not installed, say so and continue with this skill's own steps.

- **Paper cycle:** step 12 of 14, the final pass after `text-humanizer`.
- **Needs first:** text from `text-humanizer`, or any reader-facing text.
- **Uses during the run:** `text-humanizer` for deeper prose revision.
- **Hands on to:** `reference-verify` (step 13). Outside the cycle: final delivery.

Adapted from MIT-licensed projects. Keep [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) with every copy of this skill.
