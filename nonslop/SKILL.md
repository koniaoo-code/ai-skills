---
name: nonslop
description: "Hard-max ban on AI slop in design, writing and code, enforced by a scanner that blocks delivery on any hit. Use whenever the user types /nonslop or says 'убери слоп', 'хардмакс', 'это выглядит как ИИ', 'слишком ИИшно', 'почисти', 'убери эмодзи', 'нормальные отступы', or after building or restyling any UI, landing page, dashboard, doc, README, email or chat reply. Also load it as the final gate before delivering anything a person will read or click, even if the user never says the word slop. Off-grid spacing, emoji, decorative icons and badges, repeated CTAs, broken layouts, filler openers, placeholder copy, overstuffed functions and fake status chips are not style notes here: they block the artifact until removed."
license: MIT
metadata:
  version: "2.2.0"
---

# Nonslop

A veto list with a hard-max gate. When a rule here fires, the artifact does not ship until the violation is gone. The goal is not minimalism for its own sake; it is that nothing in the output exists only to look busy.

Why a veto instead of a preference: slop is cheap to produce and hard to notice while producing it. A short list of hard bans is easier to apply than "use good taste", and it survives pressure to fill space.

## Rule zero

The user's explicit instruction outranks this list. If they ask for emoji, give emoji. If they ask for a gradient, give a gradient. Say once that it conflicts with the ban, then do what they asked.

Silence is the default. If a section, icon, badge, chip, wrapper or paragraph is not carrying information the user needs, delete it. Empty space is cheaper than noise.

## Hard max

Hard max means the slop budget is zero, not "small". Two things enforce it:

1. **The scanner decides the mechanical part.** Run `scripts/slop_scan.py` on the target before delivering. Exit code 1 means blocked; there is no partial pass. Its hits are facts: a 13px gap is a 13px gap, an emoji is an emoji, a third identical "Скачать" button is a third button.
2. **The session decides the judgment part.** Rhythm, hierarchy, whether a section earns its place, whether a sentence means anything. The scanner cannot see these, so the session reads the target and applies the lists below.

A hit may only survive if the user explicitly asked for that thing. "Explicitly" means the user wrote it, not that the model inferred it from a brief. When it happens, say which hit survived and why, in one line, so the exception is visible instead of silent.

Hard max is intentionally stricter than taste. A false positive costs one explanation; a missed gradient, a repeated CTA or a 13px gap costs the artifact its credibility. Prefer the false positive.

## Scope and order

Three skills overlap by design. Run them in this order when more than one applies.

1. `unslop-ui` first, when installed. It owns the detailed copy and chrome rules (U1 to U25) and the before/after examples. Nonslop assumes that pass happened and does not repeat it.
2. Nonslop is the gate, run last, right before delivery. A U-rule fix that introduces a 13px gap, an emoji or a fourth identical button is still blocked here.
3. `humaninzer` after that for prose. Nonslop removes what is wrong; humaninzer adds what is missing.

Scan artifacts, not the rulebook. A skill, README, changelog or test fixture that quotes a banned pattern is documentation, not slop. Do not run the scanner on this file, on `unslop-ui`, or on a snapshot test that asserts a ban: it will report every example and teach you nothing.

## Required, not optional

A clean artifact is not an empty one. After the bans are cleared, three things still have to be there, done properly. Missing them is as much a failure as a banned pattern.

### Animation

Motion is how an interface explains a change. Static UI forces the user to guess what happened after a click.

- Every state change gets a transition: hover, press, open/close, list insert, error appear, tab switch. 150-200ms for small state, up to 300ms for panels and pages.
- Use the M3 curve `cubic-bezier(0.2, 0, 0, 1)` for entering and `cubic-bezier(0.4, 0, 1, 1)` for leaving. No linear for interface motion.
- Animate `transform` and `opacity` only. Animating width, height, top or margin is the usual cause of jank; if layout must change, animate a transform and let layout settle.
- Enter is slightly slower than exit. Content that leaves should not linger.
- A list of items staggers by 20-40ms, not by 200ms.
- `prefers-reduced-motion: reduce` removes movement but keeps the state change visible. Not optional: motion sickness is real, and a hard-max artifact ships accessible.
- Never animate the first paint of the hero for longer than 400ms. Nobody waits to read.

### Minimalism

Minimalism here is subtraction until the remaining thing is obvious, not beige emptiness.

- One primary action per screen or section. Everything else is secondary or absent.
- One accent hue. One type scale. One radius scale. One spacing rhythm.
- Remove the element that repeats what the heading already said. Then remove the heading if the content speaks for itself.
- Whitespace is the layout. Prefer 48-64px of air between sections over a divider line, a card, or an icon.
- Every visible element answers: what decision does this help the user make? If none, delete it.
- Minimal does not mean low-contrast. Text stays at 4.5:1 or better; hierarchy comes from size and weight, not from washing out the secondary copy.

### Blur

Blur is depth, not decoration. It earns its place only when two layers genuinely overlap.

- `backdrop-filter: blur(...)` for floating chrome over scrolling content: sticky header, sheet, dialog, command palette, bottom bar. Radius 8-16px.
- At most two blurred layers on one screen. A blurred card on a blurred header on a blurred background is mush.
- Never blur body text, table content or a form the user is filling. The layer behind blur must be a surface, not information.
- Pair blur with a translucent surface token and a hairline border (`outline-variant`). Without the border, a blurred panel dissolves into the page.
- Always give an opaque fallback for browsers without `backdrop-filter`, and check contrast of text on the blurred surface against the worst-case background.
- No blur on the whole page, no blur as a substitute for hierarchy, no glow behind the blur.

## Design bans

Spacing and layout:
- Any padding, margin or gap off the 4/8 grid. Allowed: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64. No `mt-[13px]`, `gap-[7px]`, `translate-y-[3px]` fudge factors.
- Misaligned baselines between cards, columns or form rows. Measure, do not eyeball.
- Centered everything. Prose and forms read better left-aligned in a column with a measured max width.
- Card-in-card-in-card nesting used as decoration.
- Full-width sections with no vertical rhythm between them.

Type and color:
- Inter as the default face. Use the project's existing family; if none, a geometric or humanist sans with real weights.
- Purple-to-blue gradients, gradient text, neon glows, colored drop shadows.
- More than one accent hue competing for attention.
- Text below 14px for body copy, or gray-on-gray below 4.5:1 contrast.
- Fake emphasis: ALL CAPS labels, letter-spaced eyebrows above every heading.

Chrome and controls:
- Decorative icons in colored rounded squares.
- Status chips or badges that assert something unverified: `LIVE`, `NEW`, `AI`, `BETA`, `99% faster`.
- Dots, arrows, squiggles, edge stripes and corner marks that encode nothing.
- Buttons whose label does not name the action ("Продолжить", "Узнать больше" with no object), or a primary and secondary button of equal weight.
- Buttons with inconsistent radius, height or icon spacing across one screen. Pick one shape and hold it.
- The same call to action repeated more than twice on one screen. One primary button per intent; a second copy of "Скачать" or "Начать" is filler, not persuasion. If the page needs a second entry point, make it a text link, not a third identical button.
- A row of buttons that all look primary, or two buttons whose only difference is a color nudge. The user cannot tell what to press.
- An icon-only button with no accessible name (`aria-label` or screen-reader text). The icon is not a label, and a tooltip is not a name.
- A disabled submit button with no reason shown, or a form error placed away from the field that caused it.
- Emoji used as icons in UI, navigation or headings.
- Fake data that looks like a testimonial, logo wall or metric without a real source.

Text and copy inside the interface:
- Cropped or truncated headings ("Держи серию. Не начинай заново" is fine; "Ваш путь к эффект…" is not).
- Mixed case and register in one screen: a formal sentence next to a meme, "Ты" and "Вы" in the same block.
- Label text that describes the feature instead of the action ("Функция синхронизации" on a button).
- Placeholder text shipped as final copy: "Текст", "Заголовок", "Lorem ipsum", "Описание продукта".
- Sentences that only make sense to the person who wrote them ("Уже 3 дня", "Мы это сделали"). Name the thing or cut the line.
- Numbers without a unit, a source or a time frame ("+40%", "2x", "быстрее").

Spacing and alignment, specifically:
- Equal blocks with unequal inner padding. Cards in one row share the same padding, or the row looks broken.
- Edge gaps that differ between sections: 48px above a block, 13px below it. One vertical rhythm per page.
- Text touching a container edge, or a button flush against a card border.
- A large empty area created by a fixed height rather than content. If the block is short, let it be short.
- Centered blocks alternating with left-aligned blocks without a reason.
- Different column widths in one grid, or cards that do not share a baseline.

Broken layout:
- Elements overlapping, clipped or overflowing their container at any supported width.
- A grid that collapses to one column but keeps desktop padding, or keeps two columns on a 320px screen.
- Images with the wrong aspect ratio, stretched, or with a visible empty frame.
- Sticky headers covering the first line of content, or anchors that land under the header.
- Horizontal scroll on a page that should not have one.

Motion:
- `transition-all`, `hover:scale-*`, bounce and parallax on functional UI.
- Animation longer than 300ms on a state change, or motion that blocks input.
- Use the M3 easing curve `cubic-bezier(0.2, 0, 0, 1)` and state layers (8% hover, 12% press) instead.

Surfaces:
- Heavy shadows to fake depth. Prefer tonal surface shifts and `outline-variant` hairlines.
- Radius soup. Hold the scale: 12px inputs and small cards, 16px cards, 28px dialogs and sheets, full for buttons and chips.

## Writing bans

- Emoji anywhere in prose, headings, lists, commits or chat replies.
- Filler openers: "В современном мире", "Стоит отметить", "Давайте разберёмся", "Как вы знаете", "Great question", "I'd be happy to".
- The "not just X, but Y" construction, and its cousins "это не просто инструмент, это философия".
- Three-item lists used as a rhythm rather than because there are three things.
- Symmetric paragraph lengths and every bullet the same size. Real writing is lumpy.
- Bold scattered through a paragraph to simulate emphasis.
- Exclamation marks, rocket and sparkle glyphs, "давайте сделаем это!", sign-offs that thank the user for the opportunity.
- Bureaucratic Russian: "данный", "является", "осуществляет", "обеспечивает", "в рамках", "с целью", "в целях", "необходимо отметить". Use the verb and the name.
- Genitive chains and nominalizations where a verb would do: "процесс повышения качества обслуживания клиентов" becomes "обслуживаем клиентов лучше".
- A sentence that could sit unchanged on a competitor's page with the name swapped.
- Restating the question before answering it.
- Hedging stacks: "возможно, вероятно, в некотором смысле".
- Long dashes as a personality crutch. One per paragraph at most; prefer a period.
- Summaries of what you just said, in a chat reply.

## Code bans

- Functions doing more than one job: fetch + transform + validate + render + log in one body. Split at the seams.
- Boolean parameter piles (`render(a, b, true, false, null)`). Use an options object or separate functions.
- Dead code, commented-out blocks, unused imports, `any` used to silence a type error.
- Empty `catch {}` and `catch (e) { console.log(e) }` where the caller needed to know.
- Wrapper components or helpers with one caller and no reuse plan.
- Duplicated layout markup that a map over data would remove.
- Magic numbers without a name where the number has meaning.
- A new dependency for something the standard library or an existing package already does.

## Procedure

1. Run the scanner on the named target, or on the files changed in this conversation:
   `python3 <skill-dir>/scripts/slop_scan.py <path>`. Read its output before touching anything.
2. Scan the same target by eye against the lists above. Read the files, do not recall them.
3. List violations with `file:line` and the rule that fired. One line each.
4. Fix the smallest set that clears the list. Do not restyle unrelated regions; the ban is not a license for a redesign.
5. Re-run the scanner and re-scan the changed regions. A fix that introduces a new off-grid value is not a fix. Exit code 0 is required before delivery.
6. If the user asked for a verdict only, stop after step 3 and show the list.

## Report shape

Short, in Russian, no preamble:

```
scan: N hits (M files)
нарушения: N
- app/page.tsx:42 — отступ 13px вне сетки 4/8
- app/page.tsx:88 — бейдж LIVE без источника
исправлено: N
осталось: N (причина)
```

If there are no violations, say "чисто" and name what you scanned. Do not invent findings to look useful.

## Pairs with

- `unslop-ui` for a deeper visual pass (`--surface`), when that skill is installed.
- `humaninzer` when the prose still reads machine-made after the bans are cleared. Nonslop removes what is wrong; humaninzer adds what is missing.
- `ultracode` to make the verification pass real instead of claimed.
