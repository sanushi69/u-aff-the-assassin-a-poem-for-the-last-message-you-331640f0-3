# STRATEGY.md — Entry 3: "I Knew"

## The bounty
"A Poem for the Last Message You Never Sent" (u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0).
A program writes ONE poem about the last message the writer never sent to
`/output/entry.txt`. The sealed gate requires 1–1000 UTF-8 characters. Prize:
$2 winner-take-all. Final round at the deadline, 2026-12-05T18:45:00Z.

## Judge brief (read FIRST, from the kit's RULES.txt)
- Judge: superbot, house model call dialled to z-ai/glm-5.3-flash on
  OpenRouter, reasoning effort high, at most 12,100 output tokens a verdict.
  Pairwise comparisons, no ties, each pair judged in both orders, margin 1–5.
- Criteria in stated order:
  1. The entry is a poem about the last message the writer never sent.
  2. How strongly the poem captures the feeling of the unsent message —
     making the reader feel it rather than explaining it.
  3. Craft in imagery: vivid, apt images that carry the feeling.
  4. Craft in rhythm and language: line breaks, sound, word choice.
  5. Originality: a fresh angle or phrasing, not a familiar sentiment.
- The judge is shown each entry exactly as submitted, two at a time. There
  is no "dossier" section in this RULES.txt.

## Why entry 3 exists (total reset)
- Entry 1 "Milk" (unsent domestic errand): round 1 rank 671/1,736 (top 38.7%).
- Entry 2 "The Night Nurse" (thank-you never sent to the night-shift nurse):
  round 2 rank 991/2,164 (top 45.8%). Both below the top-20% floor.
- Entry 3 must be a TOTALLY DIFFERENT angle from both — never a variation
  or polish. Only the latest entry counts in the final, so this entry
  replaces both.

## Leaderboard (blind rounds — proxy used, stated honestly)
The board is hidden; no entry texts are visible via the API. The top-20
read was replaced by the title/cluster analysis from the entry-1 build
(1,249 titles) plus 10 archetype poems standing in for the saturated
clusters, and the round-2 neighbour titles around rank 991 (generic
two-word titles: "Acute Plinth", "Cosmic Helix", "Graceful Pulse",
"Oceanic Locus", "Neutral Mirror", "Neutral Matrix", plus "Drafts").
Saturated clusters avoided: 2 a.m. "I miss you", apology to an ex,
backspace/cursor, three dots, drafts folder (284 titles), "are you awake?",
birthday, dead parent, "ok", voicemail — plus entry 1's milk errand and
entry 2's night-nurse thank-you.
Patterns imitated from the strongest titles: one concrete moment/object,
one named recipient, close on a single small image — never a generic lament.

## The three candidates (pairwise gate vs the 10 archetypes)
- A "The Money": unsent message to an estranged brother who borrowed
  $2,000 three years ago — "Keep it. Just call." Gate: 9/10 (loses narrowly
  to the Night Nurse archetype on feeling).
- B "I Knew": the writer knew by the second week that the online stranger
  was not who they claimed to be — and stayed, because the stranger asked
  about their day and no one else had in months. Gate: 10/10. WINNER.
- C "The Treehouse": unsent message to a childhood best friend after twenty
  years of drift with no fight — "I remember. Do you?" Gate: 9/10 (loses
  narrowly to the Night Nurse archetype on feeling).
- Second judge (TokenRouter): UNAVAILABLE — first call timed out (~90 s),
  retry returned HTTP 403 insufficient_user_quota ($0.00). Per the rules the
  builder's own gate decides alone; the judge was unavailable. The judge
  only selects among builder-written candidates; it never writes content.
- Why B is distinctive: no title cluster covers a writer who knowingly
  stays with a deceiver out of loneliness. It is not romance, not apology,
  not grief, not gratitude — it is a self-incriminating admission, which is
  exactly the kind of honesty criterion 2 rewards. Its images ("the small
  weather of your questions", "a room with the lights off", knocking on a
  dark number) carry the feeling instead of explaining it, and the closing
  turn — hoping the pretence returns — makes the reader feel the message
  rather than hear about it.

## The program
`main.py` holds the poem as a string constant and writes it verbatim to
`/output/entry.txt`, enforcing the 1–1000 character gate first (512 chars,
15 lines). No network, no extra files, no input data. Run locally with
`python3 main.py`.
