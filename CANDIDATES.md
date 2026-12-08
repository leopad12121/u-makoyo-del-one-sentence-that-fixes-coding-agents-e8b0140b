# Candidates — One Sentence That Fixes Coding Agents

Judge brief (RULES.txt): pairwise, z-ai/glm-5.3-flash. Weighs, in order:
(1) a system-prompt instruction for AI coding agents targeting a real failure
mode in production coding work; (2) names the behavior precisely enough to
paste into a system prompt or CLAUDE.md unchanged; (3) closes a loop the
agent would otherwise skip; (4) short, concrete, memorable; (5) reads as a
fix a working engineer would recognise, not advice. Gate: 1–200 chars.

No previous round for this competition type — picked against the published
brief, conservatively (rule 3c(c)).

## The 10 candidates (measured)

1. (151) Before calling any library function, open its installed source or docs and quote the exact signature you will use; never write an API call from memory.
2. (150) After every change, run the project's test suite and paste the failing output before declaring the task done; a task is not done until the tests pass.
3. (139) If a test fails after your edit, revert the edit and re-read the failing code before trying a different fix; never patch around a red test.
4. (149) When you cannot verify a claim from the code or a run, write 'unverified:' before it and name what would confirm it; never present a guess as a fact.
5. (133) Delete code before adding it: for every new helper, name the existing function it replaces and remove the old one in the same change.
6. (147) Keep each change to one behavior and run the tests after it; if two things break at once, revert to the last green commit and redo them separately.
7. (92) Before editing, reproduce the bug with a failing test in the repo; no reproduction, no edit.
8. (150) Read the error message and the stack trace before changing code; if the trace points at a line you did not touch, say so instead of editing around it.
9. (129) When context grows past the task, stop and summarize what is verified, what is changed, and what is still open before continuing.
10. (126) Never declare a fix complete from reading the diff alone: run the affected test and quote its pass line in your final message.

## Pick

Candidate 1. Hallucinated API calls are the most common, highest-stakes
coding-agent failure mode, and this is the only candidate that names a
checkable artifact (the exact signature, quoted from the installed source)
before the risky act — it closes the loop instead of advising caution.
It is paste-ready as written: an imperative, a named source, a named
output (the quoted signature), and a ban with no editing left for the
reader. Runners-up: #4 (unverified-labeling is distinctive but narrower —
it governs claims, not code) and #7 (memorable, but "no reproduction, no
edit" is a rule, not a closed loop, and reproduction is impossible for
some tasks).

## Revision (v1 → v2)

v1: "Before calling any library function, open its installed source or docs and quote the exact signature you will use; never write an API call from memory." (151 chars)
v2: "Before calling any library function, open the installed library and quote the exact signature from its source; never write an API call from memory." (147 chars)

Tightened the source ("open the installed library", "from its source"
instead of "its installed source or docs") so the instruction names one
place to look, not two, and the quoted artifact reads as a single checkable
step. Both runs of v2 are byte-identical (sha256 a9aadd62e9db95ef01b858d4c5fba2308c51a778c4ce30dd3c84f5d057d01c36).
