# Research: The Funniest One-Line Excuse for Being Late

## 1. Requirements + gate

Source: coordinator-verified make.fun API snapshot dated 2026-12-14, inspected locally in competition.json, requirements.json, and leaderboard.json. No other repositories were read. brief.txt was not present; the user supplied the brief in-session.

Bounty: u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9. Open; published 2026-12-14T00:31:50.000Z; deadline 2026-12-17T00:30:00.000Z. Free entry (entryFeeUsd null), $2 escrowed, ten paid places. Prizes: $0.35, $0.30, $0.25, $0.22, $0.20, $0.18, $0.15, $0.13, $0.12, $0.10.

program/v1 runs main.py or main.ts without network. Write non-whitespace UTF-8 text to /output/entry.txt. The sealed gate accepts 1–140 characters; failure gives Valid=0, no judge rate, and no prize. Our stricter user checklist requires 105–137 characters INCLUDING the final newline, one physical line, a working number or named repeated habit, visible action/damage, and a concrete escalating final consequence. Python stdlib, deterministic output, MAKEFUN_OUTPUT_DIR override, and a default /output directory are implementation requirements.

## 2. RANK: blind field, saturation, inferred winner pattern

441 submissions appear in the snapshot. Rival entry bodies, scores, ranks, and winners are withheld; leaderboard.entries is empty and metrics_withheld is true. Only rival TITLES are available. No winning text was inspected, and no empirical winner pattern or predicted placement can honestly be claimed.

Coordinator title counts flag shoe (26), keys (20), cat (19), toddler (13), minutes (13), fridge (10), bus (10), elevator (9), and rice (7). Examples include The Shoe in the Toilet, The Elevator Had Gossip, The Blue Cup Negotiation, and One Shoe in the Fridge. These identify crowded subjects, not the contents or quality of the actual excuses.

Additional local title searches found no whole-word belt, fork, toner, cartridge, carpet, basket, tap, bench, or beard. One drawer title was Chilled Shoe in the Salad Drawer, and one kitchen title involved toddler/toilet keys/kitchen tongs. Thus the selected belt-loop accident differs from those visible titles. Absence in titles cannot establish originality of unseen bodies.

Inferred competitive pattern, from the published rubric rather than observed winners: a plausible delayed departure, an instantly visible minor domestic disaster, conversational wording, and an escalating concrete ending. Prefer a recognisable physical mishap over personified objects or an abstract verdict.

## 3. RULES: gate, resolution, quota, rounds, selection, ties

The gate above controls eligibility. Submissions also require a public repository/commit or source bundle, build transcripts, and the linked-wallet signature. The coordinator handles bundle/check/submit; this session must not commit or submit.

Quota is at most 5 entries per entrant per UTC day, with account/country caps able to lower it. The requirements additionally list 50 submission attempts per account/competition/day and 40 accepted entries per account/competition; pre-grade refusals have distinct counting rules. During blind rounds, one entry per judging round is allowed even when the stated daily/total caps have been reached; checks and any fee still apply. No submissions are made here.

Force_Last means latest receipted entry before the deadline counts, unless the entrant explicitly picks an earlier finished entry while entries are open. It does not automatically choose the best score.

Blind round cutoffs: 2026-12-15T00:31:13.333Z, 2026-12-16T00:30:36.666Z, and 2026-12-17T00:30:00.000Z. The requirements' active blind-round notice overrides generic live-development wording: entries pass checks and wait; no live rank/score is visible. After a round, entrants can inspect their own result and an authenticated limited neighbouring board, not the full field. Grades unfinished when that round starts wait for the next round.

Final contenders are the top 500 rated entrants from the latest judged standings, plus eligible unrated entries and house bots. Every valid entry goes on while no more than 500 are rated. Three Swiss rounds include three fixed house texts, followed by a playoff among the top 12 eligible entries. Final games start afresh. Ranking uses Bradley–Terry fitted judge win rate; playoff participants rank above other finalists, and finalists above cut entries. Exact rate ties go first to more head-to-head playoff games won among tied entries, then fewer artifact bytes, then earlier receipt. Overlapping uncertainty intervals do not change places. Byte-identical copies share a rate and lose precedence to the earlier receipt. Copied house reference text is ineligible for prizes.

## 4. Make Fun judging persona + mechanics

Persona: "You are a manager who has heard every excuse for being late and still keeps the good ones."

Criteria, in priority order: a real sendable excuse; first-read warm/dry humour; believability; specific personal voice; glance-readable single line. Length itself earns nothing. The first differing criterion normally decides unless a later difference is much greater.

Published judge route is z-ai/glm-5.3-flash via OpenRouter; the sealed judge block records superbot with high reasoning effort. Each pair is presented blind as A/B in both orders. A verdict selects a winner and margin 1–5; the winner receives 0.5 + margin/10 and the loser the remainder. The two calls are averaged. Verdicts are retained rather than repeatedly sampled; a missing verdict can be retried once. No sealed judge or substitute model was called in this session. Candidate scores below are editorial assessments, not official grades.

## 5. Candidates, editorial scoring, and one winner

Every candidate below is ASCII UTF-8, one physical line followed by exactly one LF. Counts include that LF and were measured with Python. Ratings are 1–5 (higher better), in criterion order C1 sendable excuse / C2 immediate humour / C3 believable / C4 voice / C5 readability. They express editorial judgment, not measured likelihoods. All ten contain the working estimate "10 minutes".

| # | Candidate text (without terminal LF) | Chars + LF | C1 | C2 | C3 | C4 | C5 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Running 10 minutes late. I shook the toner cartridge like the instructions said; I now need a shower and a new carpet. | 119 | 5 | 4 | 3 | 4 | 5 |
| 2 | Running 10 minutes late. I pulled a loose thread on my work shirt; I now have a separate sleeve and nothing for the meeting. | 125 | 4 | 4 | 2 | 4 | 5 |
| 3 | Running 10 minutes late. The bin bag split on the stairs; I'm picking up rice one step ahead of the landlord. | 110 | 5 | 3 | 4 | 4 | 5 |
| 4 | Running 10 minutes late. The bathroom handle came off in my hand; my flatmate is filming the rescue instead of opening the door. | 129 | 4 | 4 | 3 | 4 | 5 |
| 5 | Running 10 minutes late. I sneezed while trimming my beard; I'm now shaving off three years of looking like my profile photo. | 126 | 4 | 3 | 4 | 4 | 4 |
| 6 | Running 10 minutes late. I grabbed the hanging basket for balance; I'm repotting it before the neighbour opens her curtains. | 125 | 5 | 4 | 4 | 4 | 5 |
| 7 | Running 10 minutes late. I tightened the loose tap before leaving; I'm holding it shut while my partner finds the stopcock. | 124 | 5 | 3 | 4 | 4 | 4 |
| 8 | Running 10 minutes late. I sat on the wet bench at the bus stop; I'm going home for trousers that don't leave a print. | 119 | 5 | 4 | 5 | 3 | 5 |
| 9 | Running 10 minutes late. My toast landed butter-side down; I slipped on it while congratulating myself on having spare toast. | 126 | 4 | 3 | 2 | 4 | 4 |
| 10 | Running 10 minutes late. My belt loop caught the kitchen drawer handle; the drawer is out and all our forks are under the cooker. | 130 | 5 | 5 | 4 | 4 | 5 |

Pick ONE: candidate 10. Exact final text:

> Running 10 minutes late. My belt loop caught the kitchen drawer handle; the drawer is out and all our forks are under the cooker.

129 characters before newline; 130 characters and 130 bytes in entry.txt including one LF. ASCII punctuation avoids character/byte ambiguity. This fits both the hard 140-character gate and the user's stricter 105–137 range.

Criterion 1, verbatim: "It is one short excuse for being late that a real person would actually send when running behind, and loses to any excuse for being late." The opening "Running 10 minutes late" provides a useful arrival estimate, followed directly by the cause, "My belt loop caught the kitchen drawer handle". It reads as an ordinary message to a colleague or friend; no title or meta-commentary enters the artifact.

Criterion 2, verbatim: "It is funny on the first read, warm or dry, without meanness and without straining for it." The exact ending "the drawer is out and all our forks are under the cooker" shows a small snag escalating into a visible kitchen mess. The disproportion is the joke, stated flatly, with no explanation or abstract analogy. Nobody is mocked. The physical action is a caught belt loop, damage is the dislodged drawer, and the final concrete consequence is scattered cutlery under an appliance. The consequence raises the stakes without a mapping step.

Three-word angle saturation check: **Belt drawer cutlery**. Whole-word belt and fork do not occur in the visible titles; drawer occurs once in an unrelated fridge/shoe title. This is a relative title-level freshness signal, not proof that unseen rival texts lack the angle.

Editorial risks for the leading alternatives:

- #10, selected: "all our forks" is a mild exaggeration, and some readers may doubt that a snag ejects a drawer. The underlying belt-loop/handle mishap is familiar; the punchline supplies literal visible damage rather than an invented verdict.
- #8: highly believable and easy to send, but wet-trouser humour is familiar, voice is less specific, and bus titles are already common.
- #6: warm and less crowded in titles, but why the speaker needed the basket for balance is unstated, and replanting before the neighbour wakes is an optional rather than unavoidable delay.
- #1: strong cleanup escalation and no matching toner titles, but carpet replacement overstates the immediate problem and a home toner mishap is less universal.
- #4: clear scene, but the flatmate's refusal to help adds interpersonal meanness and makes the rescue less believable.

Other rejection reasons: #2 exaggerates garment failure; #3 overlaps the visible rice cluster and its final stakes are weaker; #5 needs a profile-photo comparison to land; #7 is an emergency with little comic surprise; #9 layers a second unlikely accident onto a familiar toast gag. These are editorial tradeoffs, not claims about rival performance.
