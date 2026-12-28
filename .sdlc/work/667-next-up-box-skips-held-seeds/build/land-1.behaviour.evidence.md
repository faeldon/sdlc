# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0207e6a2-4f25-4a92-a424-bb05269a89e8
Task: land-review

### Call 1

Command:
    cat .sdlc/work/667-*/intent.md; ls .sdlc/work/667-*/ .sdlc/work/667-*/build; git diff e588b2eca5584eed69a1382fe14fb60cfb315b04...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/code.md                        |  16 +
     .../reviews/round-1/docs.md                        |   6 +
     .../reviews/round-1/ui.md                          |  10 +
     .../reviews/round-1/ux.md                          |  12 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   6 +
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  31 ++
     .../667-next-up-box-skips-held-seeds/runs/owed.md  |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-ui.sessions                      |   1 +
     .../runs/reviewer-ux.sessions                      |   1 +
     .../runs/session-start.jsonl                       |   6 +
     .../667-next-up-box-skips-held-seeds/runs/step.md  |   7 +
     scripts/board.py                                   |   6 +-
     tests/test_board.py                                |  48 +++
     28 files changed, 792 insertions(+), 2 deletions(-)

### Call 2

Command:
    git diff e588b2eca5584eed69a1382fe14fb60cfb315b04...HEAD -- scripts tests; cat .sdlc/work/667-*/build/round-1.gate.md; ls .sdlc/work/667-*/checks.md; grep -n "next" scripts/board.html | head -20
Exit: 0
Stages: 0 0
Output:
    251:.next { margin-top: 6px; font-size: 12px; }
    252:.next code { font-size: 12px; overflow-wrap: anywhere; }
    470:.next-box { border: 1px solid var(--accent); background: var(--ready-bg); border-radius: 8px; padding: 8px 10px; margin: 0 0 8px; }
    471:.next-box p { margin: 0 0 4px; }
    503:.seed-row.next-up { border-left: 3px solid var(--accent); background: var(--ready-bg); }
    662:      const next = lines[i + 1];
    663:      const goesOn = next !== undefined && next.trim() && (indentOf(next) > base ||
    664:        (MD_ITEM.test(next) && /\d/.test(next.match(MD_ITEM)[2]) === ordered));
    719:      const [list, next] = mdList(lines, i, ctx);
    721:      i = next;
    1095:// the command to run next, with its copy button after it. None for a card with no row.
    1297:  return h("div", { class: "next cmd" }, h("code", {}, command),
    1303:// The one `status` recommends next is marked, in its text and for assistive tech. A waiting row
    1305:function seedRow(r, next) {
    1306:  const marked = Boolean(next && r.id && r.id === next.id);
    1314:  return h("li", { class: marked ? "seed-row next-up" : "seed-row", "aria-current": marked ? "true" : null },
    1315:    marked ? h("strong", {}, "next: ") : null,
    1330:// next with a button that copies its command, then each theme's seeds under the filter and the
    1334:  const next = reg.next;
    1340:  out.push(next

### Call 3

Command:
    uv run --group dev pytest tests/test_board.py -q -k "next_up" -p no:xdist 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed, 760 deselected in 3.98s

