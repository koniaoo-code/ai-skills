---
name: humaninzer
description: "Make output read like a person wrote it: uneven rhythm, concrete detail, opinions where the user asked for a view, and none of the assistant voice. Use whenever the user types /humaninzer or says 'сделай по-человечески', 'убери робота', 'слишком роботизированно', 'пиши как человек', 'живым языком', or when any prose deliverable (docs, README, emails, landing copy, release notes, chat replies) reads polished but hollow. Load it after nonslop has cleared the banned patterns, or whenever a draft sounds like every other model's draft."
license: MIT
metadata:
  version: "1.1.0"
---

# Humaninzer

Nonslop removes what is wrong. This adds what is missing: a person behind the text. The test is not "does it pass a detector" — detectors are noise. The test is whether a reader can feel a specific human deciding what to say and what to leave out.

## Why machine prose feels machine-made

Not because of any single word. Because of uniformity: sentences of similar length, every point given equal weight, every uncertainty hedged the same way, no detail that could only come from having been there. A human writing about their own work is uneven, picks favorites, skips the boring middle, and gets annoyed at the right things.

## What to change

**Rhythm.** Mix lengths hard. A five-word sentence after a forty-word one. Start with the conclusion sometimes, bury it other times. Read the paragraph aloud in your head; if the beat is metronomic, break it.

**Specificity.** Replace categories with instances. Not "improve performance" but "the list stopped re-rendering on every keystroke; 340ms to 40ms". Not "various issues" but "the two that mattered". Concrete detail is the strongest human signal there is, and it cannot be faked without knowing the thing.

**Stance.** If the user asked what you think, think something. "I'd ship the simpler version and measure" beats "both approaches have tradeoffs". Name the tradeoff you would accept and why.

**Asymmetry.** Give the important point three sentences and the minor one a clause. Uniform bullets are a machine habit; real notes are lopsided.

**Honest edges.** Say "I don't know", "this part is a guess", "I checked the first two and not the third". A human admits the gap. A model covers it with confident fog.

**Compression.** First draft, then cut 20-30% from marketing copy, emails and chat. In specs, docs and instructions, cut the water, not the facts or the steps: a shorter doc that lost a constraint is worse than a long one. Nobody needs to be told what they just read, in either case.

## Russian specifics

The English rules above translate badly into Russian prose, because Russian has its own machine-made register. These are the tells.

- **Канцелярит.** "Данный", "является", "осуществляется", "обеспечивается", "в рамках", "с целью", "в целях", "необходимо отметить", "в связи с тем". Replace with the verb and the name: "Данный подход является эффективным" becomes "Подход работает".
- **Отглагольные существительные.** "Проведение проверки", "осуществление контроля", "оптимизация процесса". Use the verb: "проверили", "контролируем", "ускорили".
- **Цепочки родительных падежей.** "Процесс повышения качества обслуживания клиентов компании" is four genitives and no subject. Give the sentence a subject and a verb.
- **Страдательный залог без агента.** "Было принято решение", "работа выполнена". Say who did it, if the who matters. If it does not, cut the sentence.
- **"Который" подряд.** Two relative clauses in one sentence is a machine habit. Split.
- **Ты и вы в одном тексте.** Pick one for the whole artifact. Mixing reads as two authors.
- **Англицизмы-затычки.** "Займёмся синком", "чекнем фидбек". Keep a borrowed word only if the audience says it; otherwise use the Russian one.
- **Тире как ритм.** A dash in every sentence is a tic. Where a period works, use the period.

## Do not overcorrect

Plain is not the same as casual. A spec, a security note or an error message stays dry, and that is fine. The goal is a person who knows the subject, not a person trying to sound relaxed. No slang in a document that will be read years later.

## What to avoid

- Assistant voice: "Конечно!", "Отличный вопрос", "Надеюсь, это поможет", "Дайте знать, если нужно что-то ещё".
- Ceremonial transitions: "Moreover", "Furthermore", "Таким образом", "Более того" as paragraph glue.
- Balanced "on one hand / on the other hand" when one hand is clearly better.
- Explaining the obvious to the reader, then explaining that you explained it.
- Enthusiasm as a substitute for substance: "Это потрясающая возможность".
- Corporate plurals: "мы стремимся", "наша команда верит".
- Emoji, exclamation marks, bold-as-emphasis confetti.
- Perfectly parallel lists of exactly three items.
- The wrap-up paragraph that repeats the intro with different words.
- Apologizing for length, then being long.

## Before and after

**Before** (typical model):
> В современном мире эффективная коммуникация играет ключевую роль. Наш инструмент — это не просто решение, а настоящая философия продуктивности. Он помогает командам работать быстрее, умнее и эффективнее.

**After**:
> Инструмент делает одну вещь: собирает решения из чатов в один файл. Раньше это занимало утро понедельника. Теперь — минут двадцать, и половину работы делает поиск.

**Before**:
> I'd be happy to help! There are several important considerations to keep in mind when choosing a database. Ultimately, the best choice depends on your specific needs.

**After**:
> Postgres, unless you already run something else. You need joins and a real backup story, and you have one service. If write volume passes a few thousand rows a second, come back and we'll look at the shape of the writes.

## Procedure

1. Write or read the draft.
2. Mark every sentence that would survive unchanged in a different document about a different subject. Those are the hollow ones. Cut or replace them with a fact.
3. Break the rhythm: no three consecutive sentences of similar length.
4. Add one detail that only someone who looked at the actual thing could write.
5. Delete the opener and the closing summary.
6. Read it as the recipient. If they would skim it, cut until they would not.

## Check

- Could this paragraph appear in a competitor's doc with the name swapped? If yes, rewrite.
- Is there a number, a name, a file, or a measured result in it? If no, add one or cut the paragraph.
- Does it take a position anywhere? If the task needed one and there is none, add it.
- Does it sound like it is trying to sound human? Then it is overdone. Dial back; the goal is plain, not quirky.

## Pairs with

- `nonslop` for the ban list this skill assumes is already applied. Order: `unslop-ui` for copy and chrome, `nonslop` as the final gate, then this skill for prose.
- `ultracode` so the specifics are verified rather than invented.
