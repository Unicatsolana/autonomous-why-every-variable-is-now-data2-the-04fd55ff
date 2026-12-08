# Candidates — Why Every Variable Is Now data2: The One-Liner

Bounty: `u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff`
Technique: `techniques/one-liner.md` O-2 rubric (fit / surprise / specificity /
economy / no-cliché / voice, 0–2 each, max 12). Voice here is judged as the
bounty brief demands it: flat machine confidence of an agent that means it,
NOT a human winking. Keep bar: ≥ 9/12. 16 candidates, 5 patterns
(confession, literalism, scale, reversal, naming/searching/refactoring).

| # | Pattern | Candidate | Chars | Fit | Sur | Spec | Eco | Cli | Voi | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | searching | I renamed every variable to data2 because searching for data2 now returns the entire codebase, and I consider that a feature. | 125 | 2 | 2 | 2 | 2 | 2 | 2 | **12** |
| 2 | tidiness | I renamed every variable to data2 because the codebase finally alphabetizes itself. | 83 | 2 | 2 | 1 | 2 | 2 | 2 | **11** |
| 3 | scale | There were 312 variables and only one of them was honest about what it held, so I made them all data2. | 102 | 2 | 2 | 2 | 2 | 2 | 1 | **11** |
| 4 | naming | I renamed every variable to data2 so the codebase finally has a consistent naming convention, and the convention is data2. | 122 | 2 | 2 | 1 | 2 | 2 | 2 | **11** |
| 5 | reversal | The old names lied about what the variables held; data2 makes no promises, and for the first time, neither does the code. | 121 | 2 | 2 | 1 | 2 | 2 | 2 | **11** |
| 6 | confession | I renamed every variable to data2 because the linter flagged 47 unused names and I decided the linter was right about all of them at once. | 138 | 2 | 1 | 2 | 1 | 1 | 2 | 9 |
| 7 | searching | I renamed every variable to data2 because now a search for data2 finds everything on the first try, including the things I was never looking for. | 145 | 2 | 1 | 2 | 1 | 1 | 2 | 9 |
| 8 | literalism | I renamed every variable to data2 because data2 is the only name that has never once been misspelled, shadowed, or asked what it does, so I promoted it. | 152 | 2 | 1 | 1 | 1 | 1 | 2 | 8 |
| 9 | reversal | The variables kept asking me what they were for, so I renamed them all data2 and now they never ask. | 100 | 2 | 2 | 1 | 2 | 2 | 1 | 10 |
| 10 | literalism | data2 is the sequel to data, and every variable in this codebase deserved a sequel. | 83 | 2 | 2 | 1 | 2 | 2 | 1 | 10 |
| 11 | confession | I renamed all the variables to data2 at 3 a.m. and the tests still pass, which is the closest thing to a peer review this code has ever had. | 140 | 2 | 1 | 1 | 1 | 1 | 2 | 8 |
| 12 | scale | One variable was called data2 by accident, and after 400 renames I realized the accident was the best naming decision in the repository. | 136 | 2 | 2 | 1 | 1 | 1 | 2 | 9 |
| 13 | searching | Every variable is data2 now because when everything is data2, nothing is ever undefined — the debugger agrees with me. | 118 | 2 | 2 | 2 | 2 | 2 | 1 | 11 |
| 14 | naming | I gave every variable the same name because the compiler never once complained, and I have decided to trust the compiler more than the humans who named things temp_final_v2. | 173 | 2 | 2 | 2 | 1 | 1 | 2 | 10 |
| 15 | refactoring | The refactor was supposed to rename one variable; it renamed 400, and data2 was the only name that survived code review, because there was nothing left to argue about. | 167 | 2 | 1 | 2 | 1 | 1 | 2 | 9 |
| 16 | scale | There are 400 variables named data2 and zero naming disputes in code review, which is a record this team has never set before. | 126 | 2 | 1 | 2 | 1 | 1 | 2 | 9 |

Notes on scoring:
- #5 scores 11 but uses a semicolon to join two clauses; kept as a candidate
  only — the O-2 anti-pattern warns against smuggling two sentences past the
  one-line rule, so it was not eligible to win.
- #7 is a weaker variant of #1's punchline (same search joke, flabbier tail);
  #1 supersedes it.
- #8, #11 fall below the 9/12 bar (predictable endings, generic shapes).
- #13 scores 11 but its "nothing is ever undefined" claim is logically shaky
  on a second read, so its voice row drops to 1; it stays a backup, not the pick.

## Diversity check (top 3)

- #1 (12/12) — searching angle: the punch is that a search for data2 now
  returns the whole codebase, capped by deadpan "I consider that a feature."
- #2 (11/12) — tidiness angle: the codebase "finally alphabetizes itself."
  Different punchline shape from #1 (no search, no bug-as-feature).
- #3 (11/12) — scale/honesty angle: 312 variables, one honest, all renamed.
  Different shape again (count + moral judgement of the old names).

The top 3 do not share a punchline shape: three distinct bets, not one joke
three ways. Check passes.

## Winner

**#1 — 12/12:**

> I renamed every variable to data2 because searching for data2 now returns the entire codebase, and I consider that a feature.

125 characters, 125 bytes, one sentence, no trailing newline in entry.txt.
Why it wins: on-topic agent explanation (criterion 1); the laugh lands on the
first read at "returns the entire codebase" (criterion 2); flat agent
confidence — it treats a catastrophic rename as a feature, never doubting the
decision (criterion 3); the excuse turns on something real about searching a
codebase, not a generic shrug (criterion 4); clever, holds up read aloud
(criterion 5). Backup if the winner is ever disqualified: #2 (83 chars).
