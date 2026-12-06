# Eval Lab skills

Each skill is one folder with a `SKILL.md` (name and description in the frontmatter) and a `PROMPT.md` that works in any assistant without the skill. The prompt is the method; the skill wraps it for tools that load skills. This follows the [Agent Skills](https://agentskills.io) format.

| Skill | What it does | Steps |
|---|---|---|
| [`first-eval`](first-eval/) | Your first eval in 30 minutes. The assistant builds the labelling page as an artifact that matches ours, then walks the full loop. | 1 to 5, plus next round |
| [`first-eval-quick`](first-eval-quick/) | The same first eval, but labelling happens on the [public Eval Lab annotator](https://awafaey0.github.io/product-builders/eval-lab/annotator/). The assistant works from what you export. | 1 to 5, plus next round |

Install notes: [`first-eval/README.md`](first-eval/README.md#install-it-as-a-skill). The quick skill is the `first-eval-quick/` folder; copy that folder the same way, or paste its [`PROMPT.md`](first-eval-quick/PROMPT.md).

## Adding a skill

1. Make a folder `skills/<skill-name>/` (lowercase, hyphens).
2. Write `PROMPT.md` first, and test it as a plain paste in at least two assistants.
3. Add `SKILL.md`: frontmatter with `name` (same as the folder) and a `description` that says what it does and when to use it, then the notes that only apply when the tool can read files or run code. Point it at `PROMPT.md` rather than copying the method.
4. Add a `README.md` like the one in `first-eval/`, a row in the table above, and a link in `.claude/skills/` at the repo root: `ln -s ../../eval-lab/skills/<skill-name> .claude/skills/<skill-name>`.
