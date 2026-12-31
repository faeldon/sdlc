TAKEN: 2f7acd26179d966a
FILED
VERSION: 2.1.352
HEAD: c35f45073e02bda68616fdb5207ec6b668f1f811
FINDING: scripts/register_github.py:225: Some damaged register copies still crash readers, though the change says any damaged copy is read as no copy. `_whole()` checks only `number`, `labels`, and that each comment is a dict, but `view()` also reads `comment["id"]` (`_marked()` and the notes branch), sorts comments by `created` and `id` in `_comment_order()`, and calls `.replace` on `body`. Fix: also check each comment's `id` (int or None), `created` (str or None) and `body` (str or None), or catch the readers' KeyError/TypeError and treat it as no copy. Failure scenario: A cached holder has a member's `sdlc:retired:` or `sdlc:notes:` comment with no `id`, or one comment whose `created` is an int beside another's str. `_whole()` passes it, then `view()` raises KeyError or TypeError and `closing.fix_trailers()` stops the close, the same failure 753 set out to remove.
