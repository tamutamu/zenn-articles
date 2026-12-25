# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

Zenn article drafts managed with [Zenn CLI](https://zenn.dev/zenn/articles/zenn-cli-guide). The content is Japanese prose, not an application. Each article has up to four parts that share one slug:

| Part | Path |
| --- | --- |
| Article | `articles/<slug>.md` |
| Images | `images/<slug>/*.png` |
| Runnable sample code quoted in the article | `examples/<slug>/` |
| Figure generator | `scripts/*.py` (file names do not follow the slug) |

Articles reference images by absolute path, `/images/<slug>/<file>.png`. `books/` is empty.

All articles are currently `published: false`. Pushing to the Zenn-connected GitHub repository deploys, so changing `published` to `true` publishes the article.

## Commands

```sh
npx zenn preview              # preview at http://localhost:8000
npx zenn new:article --slug <slug>
```

Sample-code tests (Node 22; the tests import a `.ts` file, so they fail without the flag):

```sh
cd examples/ai-era-e2e-module-test-design
node --experimental-strip-types --test                              # all
node --experimental-strip-types --test permission-policy.test.mjs   # one file
```

Figures are drawn with Pillow. Run the scripts from the repository root, because the output paths are relative:

```sh
python scripts/render_teams_ai_figs.py                  # all fig-*.png for the Teams article
python scripts/render_teams_ai_figs.py fig-arch.png     # only the named files
python scripts/build-ai-era-test-diagrams.py            # hero.png, workflow.png, case-matrix.png
python scripts/render_article_diagrams.py               # concept.png, architecture.png
python scripts/render_test_pyramid_figs.py              # all figures for ai-era-test-pyramid
```

The scripts hard-code Windows font paths (`C:/Windows/Fonts/NotoSansJP-VF.ttf`, `meiryo.ttc`, `CascadiaCode.ttf`).

## Figures

- `fig-*.png` files are generated. Change the script and re-render; do not edit the PNG.
- `shot-*.png` and the other images in `images/teams-ai-task-manager-sakura/` are real screenshots and have no generator.
- The two scripts for `ai-era-e2e-module-test-design` write to the same directory with different fonts and palettes. `render_article_diagrams.py` and `render_teams_ai_figs.py` share the newer style (Noto Sans JP, 2x supersampling, teal on a pale background).
- When figure text changes, update the image's alt text in the article too. The alt text restates what the figure shows.

## Writing

- Articles are written in Japanese. Commit messages are in English, prefixed with `docs:` or a short article name such as `teams-ai:`.
- The `yomiyasu` skill revises Japanese prose, and the history shows articles being passed through it. It runs only when the user names it. Its run records go to `.yomiyasu/`.
- The `hallmark` skill is for web page design and does not apply to articles.

## Vendored skills

`.claude/skills/` and `.agents/skills/` hold identical copies of `hallmark` and `yomiyasu`, installed from GitHub and pinned by hash in `skills-lock.json`. Do not edit them by hand. The `.mjs` test files under these directories belong to the skills, not to this repository.

`_plainwise_eval_tmp/` is an untracked scratch copy of the Plainwise skill evaluation used for `articles/plainwise-skill.md`.
