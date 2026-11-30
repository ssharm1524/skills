# skills

The agent skills I use with Claude Code and Codex.
Each skill is a folder under `skills/` with a `SKILL.md`.

Install one with the [skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add ssharm1524/skills --skill grilling
```

## Forks of Matt Pocock's skills

These started as copies of [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see `LICENSE-mattpocock-skills`) and carry my changes.

| Skill | Change from upstream |
| --- | --- |
| `grilling` | An unanswered question takes the recommended answer. Ends by showing what the plan would produce. Loads `codebase-design`. |
| `to-spec` | Defers to a project's own `to-spec` when the repository has one. Loads `codebase-design`. |
| `to-tickets` | Defers to a project's own `to-tickets` when the repository has one. Loads `codebase-design`. The model may invoke it. |
| `to-spec-drive` | Rewritten `to-spec`: writes a dated planning snapshot to Google Drive instead of the issue tracker. |
| `to-tickets-github` | Rewritten `to-tickets`: publishes self-contained GitHub issues with native `blocked_by` edges and labels. |
| `wizard` | Adds a variant that sends deployed values to Railway variables instead of `.env` or GitHub secrets. `template.sh` is unchanged. |

Install only one of `to-spec` and `to-spec-drive`, and only one of `to-tickets` and `to-tickets-github`.

## My own skills

| Skill | What it does |
| --- | --- |
| `ask-maintainer` | Routes a non-technical teammate to the right skill, and says when the maintainer must be involved. |
| `book` | Captures reading takeaways into an Obsidian vault. Set the vault path in the skill. |
| `review-queue` | A local page for batch review of merged pull requests, highest risk first (`server.py` + `page.html`, Python standard library and `gh`). |
| `test-design` | What a test is and how to build one, on every stack. Fill in `STACKS.md` for your project. |
| `ui-session` | Changes a screen's look with a non-technical teammate watching a live preview, from request to merged pull request. |

## Also in use, not copied here

Unchanged upstream skills, installed from their sources:

- [mattpocock/skills](https://github.com/mattpocock/skills): `code-review`, `codebase-design`, `diagnosing-bugs`, `domain-modeling`, `grill-me`, `grill-with-docs`, `handoff`, `implement`, `implement-spec`, `improve-codebase-architecture`, `prototype`, `research`, `retro`, `setup-matt-pocock-skills`, `tdd`, `teach`, `triage`, `wayfinder`, `writing-for-agents`
- [vercel-labs/skills](https://github.com/vercel-labs/skills): `find-skills`
- [herdrdev/herdr](https://github.com/herdrdev/herdr): `herdr`
- [supabase/agent-skills](https://github.com/supabase/agent-skills): `supabase`, `supabase-postgres-best-practices`
- Railway: `use-railway`
- `impeccable` (frontend design)
