"""Monday Ate My Alarm: one funny excuse line (<=160 chars).

Judge brief (RULES.txt), most important first:
  1. A funny one-line excuse for a Monday morning disaster.
  2. Laugh on first read via a surprise turn, not a strained pun.
  3. Specific and lived-in, not a generic late-for-work line.
  4. Whole joke in one breath, no warm-up.
  5. Natural said aloud / texted. Best lines make a small disaster
     feel enormous and entirely the alarm clock's fault.

Brainstorm (>=10; first three cliches discarded per L-015/F-013):
  1. "Sorry, I hit snooze three times and Monday won." -- DISCARDED:
     generic snooze + "Monday hates me" family, duplicate risk.
  2. "Sorry I'm late, I spilled coffee on my shirt." -- DISCARDED:
     generic coffee-spill, no alarm fault, no surprise turn.
  3. "Monday hates me, that's the whole excuse." -- DISCARDED:
     abstract complaint, no concrete scene (L-024 failure mode).
  4. "My alarm rang inside my dream, so I commuted, worked, and
     woke up exhausted at 9:04." -- dream-commute is a known beat;
     alarm is not really at fault.
  5. "My phone updated overnight and moved my 7 a.m. alarm to
     'sometime this week.'" -- decent, but phone-update jokes are
     a saturated family and the turn is mild.
  6. "I set three alarms; the first woke my dog, who celebrated by
     sleeping on my shoes until 8:40." -- cute scene, but the dog
     steals blame from the alarm clock (brief wants alarm's fault).
  7. "Sorry I'm late--my 6:30 alarm entered witness protection and
     left a sticky note saying 'You're on your own, champ.'" --
     strong image, runner-up; slightly longer setup before payoff.
  8. "My 6:42 alarm accepted my sleepy 'five more minutes' as a
     legally binding 95-minute Monday contract." -- specific math,
     but "legally binding contract" is a familiar joke frame.
  9. "I woke at 8:12 to my alarm politely displaying 6:30, like it
     had only been thinking about helping." -- gentle/cute rather
     than a laugh-first turn (the Fridge-v1 failure mode, L-024).
 10. "My alarm played ocean sounds so well I woke up hugging a
     pillow like a life raft at 8:51." -- vivid, but the disaster
     is the sleeper's, not the alarm's betrayal.
 11. "Sorry I'm late--my alarm clock quit Monday at 6:42 with no
     notice, and my bed immediately hired me for a double shift."
     -- CHOSEN. See gates below.
 12. "My blanket negotiated a hostage release that didn't end
     until 8:37." -- funny, but blanket/hostage is a common frame
     and Monday/alarm are missing (criterion #1 literal, G1).

Gates G1-G6 for the chosen line:
  G1 Judge #1 literal: it IS a texted excuse ("Sorry I'm late")
     for a Monday morning disaster, alarm clock entirely at fault.
  G2 Instant punch + specific twist: alarm "quit with no notice"
     sets up a workplace frame; "my bed immediately hired me for
     a double shift" reverses who employs whom -- surprise turn,
     no pun. Small disaster (oversleeping) feels enormous (a
     staffing crisis), exactly the brief's closing note.
  G3 Concrete detail: "Monday at 6:42", "no notice", "double
     shift" -- specific, lived-in, each detail does work.
  G4 One logic layer: a single employment metaphor (quit / notice
     / hired / shift) understood in under two seconds, one breath.
  G5 Originality: not snooze/coffee/"Monday hates me"; the bed-as-
     employer hiring the sleeper is not the first association.
     Blind benchmark: against our proven Overslept line (611489)
     this has the same concrete-time excuse spine plus a sharper
     status-reversal twist, so it clears that bar on structure.
  G6 Arena: $2 over 10 places, free entry -- small but 10 paid
     places; line passes G1-G5 clearly, so it is worth entering
     without model consultation (small-prize rule).
Lessons applied: L-024 (criterion #1 first), L-015 (no cliche /
duplicate risk), L-044, L-001, F-013, F-018, F-020, F-022/L-030
(one punchline, concrete scene, no stacked twists).
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late\u2014my alarm clock quit Monday at 6:42 with no "
    "notice, and my bed immediately hired me for a double shift."
)


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        directory = Path(env_dir)
        directory.mkdir(parents=True, exist_ok=True)
        return directory / "entry.txt"
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output/entry.txt")
    # Local fallback (e.g. running outside the grader sandbox).
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-empty line"
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
