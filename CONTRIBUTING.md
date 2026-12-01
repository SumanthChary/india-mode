# Contributing to india-mode

India is too big for one person to get right. Contributions from every state, language and industry are welcome.

## Most wanted

- **Regional packs** — Telugu, Tamil, Kannada, Malayalam, Bengali, Marathi, Gujarati, Punjabi, Odia: copy patterns, festivals, trust signals, common mistakes. Add them as `skills/india-mode/references/regional/<language>.md`.
- **Industry packs** — healthcare, ed-tech, D2C, fintech, real estate, SaaS B2B, restaurants: what changes for India.
- **Before/after examples** for `examples/before-after.md` — the more striking, the better.
- **Corrections** — tax rates, rules and limits change. If something is outdated, open a PR with a link to the official source (PIB, CBIC, RBI, NPCI, ASCI, MeitY, CCPA).
- **Script features** for `scripts/inr.py` (with tests in `tests/`).

## Rules

1. Cite an official or reputable source for any legal, tax or regulatory claim.
2. No stereotypes. Describe behaviour and context, not "what Indians are like".
3. Keep `SKILL.md` short — detail goes in `references/`.
4. Run the tests: `python3 -m unittest discover -s tests`.
5. Plain English; assume the reader may be using English as a second language.

## Dev setup

```bash
git clone https://github.com/SumanthChary/india-mode
cd india-mode
python3 -m unittest discover -s tests
ln -s "$PWD/skills/india-mode" ~/.claude/skills/india-mode   # try it live in Claude Code
```
