# Awesome lists for these tools

Checked on 2026-12-09 with `gh search repos awesome odoo` and `gh pr list --state merged`.

| List | Stars | Last push | Last merged PR | Open PRs | Verdict |
|---|---|---|---|---|---|
| [nodenlabs/awesome-odoo](https://github.com/nodenlabs/awesome-odoo) | 33 | 2026-11-14 | #3, 2026-11-14 | 3 | **Chosen.** The only general Odoo list merging in 2026. |
| [desdelinux/awesome-odoo](https://github.com/desdelinux/awesome-odoo) | 437 | 2025-10-22 | #20, 2024-03-29 | 12 | Most stars, but no merge since March 2024 and 12 open PRs: a PR would likely sit. Second try only. |
| [weinni2000/awesome-odoo-mcp](https://github.com/weinni2000/awesome-odoo-mcp) | 6 | 2026-11-24 | not checked | not checked | MCP servers only: does not fit. |
| dreispt, odoo-ru, TNK-Studio lists | 119 / 7 / 4 | 2021-2024 | n/a | n/a | Abandoned. |

## Rules of the chosen list

From its `CONTRIBUTING.md`: one link per item, the link text is the project name, a clear and non-promotional description after the link on the same line and ending in punctuation, at least 3 items to open a new category. Format used in the file: `* [Name](url) - Description.`

The `Finance` category is commented out in the README and has no items, so a new one would need 3 entries. Do not open it. Both tools are command line clients that talk to Odoo from outside, which is what the existing `Developers` section holds (`Kodoo`, `go-odoo`, `Zenoo RPC`).

## Section and exact lines

Section: `### Developers` (append at the end of the list).

```markdown
* [norma43-to-odoo](https://github.com/kaiserchiese/norma43-to-odoo) - Command line tool and Python library that reads Spanish Norma 43 bank statements and creates Odoo statement lines over XML-RPC or as an importer CSV, with a dry run and duplicate detection.
* [stripe-to-odoo](https://github.com/kaiserchiese/stripe-to-odoo) - Command line tool that books Stripe invoices, payments, refunds and payouts into Odoo Community over XML-RPC, with a dry run.
```

Pull request title, in the style of the merged ones: `Add norma43-to-odoo and stripe-to-odoo to Developers`.

## Before opening the PR

- The `stripe-to-odoo` repository must exist and be public; today it is local only. Open the PR with the `norma43-to-odoo` line alone if it is not.
- Re-run `gh pr list -R nodenlabs/awesome-odoo --state merged --limit 3` first: if the last merge is older than three months, use `desdelinux/awesome-odoo` instead (section `## Tools`, same lines).
- The list asks for non-promotional text: keep the descriptions as written.
