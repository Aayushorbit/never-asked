<p><a href="README.md">← Never Asked</a></p>

# Contributing

You do not need to write code. The skill is plain text, and the best help is telling us where it was wrong.

## Report

1. **It raised something that is not a problem.** Open a [false alarm](https://github.com/Aayushorbit/never-asked/issues/new?template=1-false-alarm.yml).

2. **It missed something.** Open a [missed question](https://github.com/Aayushorbit/never-asked/issues/new?template=2-missed.yml).

Leave out secrets, private code and any hole that is still open.

## Change

Only the owner can merge, so nothing changes without a review.

1. Fork the repository and edit your copy.

2. Run the skill on a real project with your change.

3. Run `python3 scripts/check.py`.

4. Open a pull request that says what went wrong before.

## Where things live

| File | What belongs there |
|---|---|
| `skills/never-asked/SKILL.md` | The steps. Keep it short. |
| `references/what-to-check.md` | Problems in code that exists |
| `references/missing-pieces.md` | Things people forget to build |
| `references/thinking-questions.md` | Choices nobody made |
| `references/project-kinds.md` | What changes for each kind of project |
| `references/good-questions.md` | How a question should read |
| `references/files.md` | The layout of the report and the other files |

## What makes a good check

1. **It hurts someone.** Name who, and when.

2. **It can be confirmed** from the code, or by one question to the owner.

3. **It says when it is not a problem.** That line is what stops false alarms.

4. **It is not about taste.** Style, naming and favourite libraries stay out.
