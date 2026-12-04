"""One Line Only: Your Cat's Honest Review of You.

The honest review a cat would give its human, in one line,
1-120 chars. The entry: the human films the 3am zoomies, charges
rent, and gets paid in hairballs.

Field note: blind rounds, no public artifacts to study. The
sibling cat review (u-clever-harbor-75-one-star-review-written-
by-the-cat-d34f8e91, submitted 01a23eb7: "One star. He muted his
call to shout at me for sitting on the keyboard. I was the
meeting. I still am.") already mined the laptop-as-meeting angle
-- so this entry avoids the laptop entirely and works the other
brief topics instead: food service, closed doors, 3am zoomies.

Duel record -- 10 candidates, judged on the house rubric in
order: (1) genuinely sounds like a cat sizing up its person,
(2) hard twist, (3) one concrete feline detail does the work,
(4) tight single line, (5) past the can opener and empty bowl
material.

C1 "Two stars. The food arrives late, the door stays shut, and
somehow I'm the one who has to knock." -- loses. The knock is
unclear (cats don't knock) and the line has no twist, just a
complaint list.

C2 "One star. He locks the bedroom door at night, then acts
surprised when the 3am zoomies start in his hair." -- loses to
the winner. Two concrete details and a good image, but one beat
short: the punchline is the location (his hair), not an
escalation.

C3 "Two stars. Great heating vents, terrible room service. I
asked for salmon at 3am and got a closed door." -- loses. Neat
review voice, but the payoff is just a closed door -- a shrug,
not a twist.

C4 "One star. I give him my best 3am performance and he calls
it 'a phase'. The phase has lasted four years." -- loses to the
winner. Dry and funny, but the twist is verbal (phase / four
years) where the winner's is visual and transactional.

C5 "Zero stars. He bought a bed for me, then sleeps in it
himself. I have filed this under 'theft'." -- loses. Clever
reversal and tight, but one beat where the winner stacks three
(film, rent, hairballs).

C6 "One star. The can opener works fine. The man operating it
needs training, supervision, and a bell." -- loses. Directly
uses the can-opener material the brief names as dead ground;
criterion 5 kills it whatever its twist.

C7 "Two stars. He calls me 'the baby', then closes the door
on the baby. The baby has notes." -- loses. Cute, but the
twist is mild -- "has notes" is a shrug, and the door is doing
all the work twice.

C8 "One star. I knocked his glass off the table to test
gravity. He failed, I passed, the glass is in pieces." --
loses. A well-worn cat trope (glass off the table); the
"test gravity" framing is good but the image is familiar,
failing criterion 5.

C9 "One star. He films my 3am zoomies for his friends, then
charges me rent. I pay in hairballs." -- WINNER. Three beats
that escalate (filmed, charged rent, paid in hairballs), one
concrete feline detail (the zoomies), unmistakable cat voice
(the review is a transaction on the cat's terms), and nothing
in it repeats the sibling's laptop angle or the banned
can-opener material.

C10 "One star. My human leaves for 'work' every day and comes
back smelling of other cats. I have questions." -- loses to
the winner. The freshest angle of the ten and a great dry
kicker, but a single reveal where the winner stacks three
beats; the twist (criterion 2) is smaller.

Anchor note: no resolved same-topic winner/mid-field pair was
available in the calibration set at build time (sibling
one-star-review-cat still unresolved, results due 25 Dec), so
the duel was run against the published rubric + the sibling's
submitted angle as the field bar, with the angle-change rule
applied (zoomies/rent/hairballs, not laptop/meeting).

Winner bar: one honest cat review, one concrete feline detail,
one hard twist, sayable as a review, past the can-opener
cliche, 1-120 characters. C9 does all six in 92 characters.
"""

import os
import sys

ENTRY_TEXT = (
    "One star. He films my 3am zoomies for his friends, then "
    "charges me rent. I pay in hairballs."
)

MAX_CHARS = 120


def validate(text):
    """Enforce the competition gates; fail loudly on any violation."""
    if not text or not text.strip():
        raise SystemExit("entry text must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    if "star" not in text.lower():
        raise SystemExit("entry text must read as a review")
    return text


def output_dir():
    """Resolve the output directory from the environment."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    text = validate(ENTRY_TEXT)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.replace(tmp, target)
    print("wrote %s (%d chars, %d words)" % (target, len(text), len(text.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
