# Effort ladder

Effort should scale with blast radius: what breaks if you are wrong, and who notices. Prompt length is a weak signal; a three-word request to change auth is bigger than a page of copy edits.

## Levels

**Level 0 — trivial.** One line, reversible, no shared surface. Read the target, change it, run the nearest check if one exists. Do not plan on paper.

**Level 1 — contained.** A single file or component, clear acceptance criteria. Read the whole file before editing, make the minimal diff, run lint/typecheck, re-read the diff. One adversarial case.

**Level 2 — multi-file or shared behavior.** Plan first: list touched files, data flow, and the failure modes. Check existing patterns before inventing new ones. Run the project's full check suite. Two or three adversarial cases, including one that crosses a boundary you did not touch (persisted state, a second caller, mobile layout).

**Level 3 — architectural or hard to reverse.** Schema changes, auth, payments, public API, deployment, data migration. Everything in level 2 plus: write down the rollback path, verify against a second environment or a copy of real data, and get the risky assumption reviewed by a subagent or the user before committing. Assume the first design has one flaw you have not seen.

**Level 4 — research or unknown territory.** The answer is not in the repo. Read primary sources, not summaries. Keep a short log of what you ruled out and why. Distinguish measured facts from inference in every sentence. Stop when new sources stop changing the conclusion, not when you get bored.

## What each level buys

| Level | Typical time | Cheap to be wrong? | Required proof |
| --- | --- | --- | --- |
| 0 | seconds | yes | none beyond reading |
| 1 | minutes | yes | lint/typecheck, diff re-read |
| 2 | tens of minutes | mostly | full checks, 2-3 edge cases |
| 3 | hours | no | rollback plan, second review, real data |
| 4 | hours to days | depends | sources, ruled-out list, confidence |

## Signals you are at the wrong level

- Level 0 behavior on a level 3 task: editing a schema without reading its callers.
- Level 4 behavior on a level 1 task: three research passes to rename a variable.
- Escalating silently: the task turned out bigger, and nobody was told. Say it, then choose.
- Effort concentrated at the start: the last verification step is where level matters most.

## Budget rule

When unsure, pick the higher level for anything the user called important, irreversible, or security-relevant, and the lower level for anything they called a quick look. State which level you chose when the choice is not obvious, so the user can correct it in one word.
