# ai-skills

Three agent skills for Claude Code and OpenCode: maximum-effort mode, a hard-max slop gate, and human-sounding prose.

## Skills

| Skill | What it does |
| --- | --- |
| `ultracode` | Runs a task at maximum effort: restates the goal, decomposes it, requires evidence for every claim, and loops until verified. Includes an effort ladder from trivial one-line edits to irreversible architecture work. |
| `nonslop` | Hard-max ban on AI slop in design, copy and code. A Python scanner (`scripts/slop_scan.py`) blocks delivery on any hit: off-grid spacing, emoji, repeated CTAs, fake badges, filler phrases, animations without reduced motion. Also states what a clean result must include: motion, minimalism, blur. |
| `humaninzer` | Removes the assistant voice from prose: uneven rhythm, concrete detail, a stated position, honest gaps. Includes Russian-specific tells and a limit on compression for docs and specs. |

## Install

Clone and copy the three folders into the skills directory:

```bash
git clone https://github.com/koniaoo-code/ai-skills.git
cp -r ai-skills/ultracode ai-skills/nonslop ai-skills/humaninzer ~/.claude/skills/
```

OpenCode also reads `~/.agents/skills/`. Copy there as well if you use both:

```bash
cp -r ai-skills/ultracode ai-skills/nonslop ai-skills/humaninzer ~/.agents/skills/
```

## Use

Call a skill by slash name or by wording its description matches:

- `/ultracode` or "работай на максимум" for maximum-effort work.
- `/nonslop` or "убери слоп" before shipping UI, docs or replies.
- `/humaninzer` or "пиши как человек" for prose that a person will read.

The scanner needs only the standard library:

```bash
python3 nonslop/scripts/slop_scan.py path/to/artifact
```

Exit code 0 means clean, 1 means blocked. Do not run it on this repository: the skill files quote banned patterns on purpose.

## Order of use

When more than one applies:

1. `unslop-ui` if installed, for detailed copy and chrome rules.
2. `nonslop`, as the final mechanical gate.
3. `humaninzer`, for prose.

## License

MIT. See [LICENSE](LICENSE).
