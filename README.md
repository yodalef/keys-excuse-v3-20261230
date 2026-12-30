# Your Keys Locked Themselves Inside - One-Sentence Excuse

[![make.fun](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/yodalef/keys-excuse-v3-20261230/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/yodalef/keys-excuse-v3-20261230/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

This little repository contains a single-sentence entry for a make.fun
bounty. The premise is awkward for everyone involved: a set of house keys
has somehow locked itself inside the home, its owner is stranded on the
wrong side of the front door, and the only explanation available comes from
the keys themselves. Rather than treating the situation as an accident, the
entry lets the keys speak in the first person plural, as a small, aggrieved
committee that has decided to make a point. Their excuse is deliberately
self-serving. They do not deny locking the door; they argue, in effect,
that the owner started it.

The grievance at the centre of the joke is a familiar domestic misuse.
Keys are thin, flat, and always within reach, so they get borrowed for jobs
they were never shaped to do: levering lids, nudging screws, scraping at
something stuck. Here the front-door key has been used to prise open a
paint tin, a task that leaves it bent and sore. That physical detail does
several jobs at once. It gives the keys a concrete reason to sulk, it makes
their resentment feel oddly justified, and it sets up the final turn. The
sentence ends by pointing out the contradiction in the owner's expectations:
after treating a key like a kitchen utensil, the owner still wants it to
perform the precise, dignified work of a key. The last few words carry that
reversal, which is where the laugh is meant to land.

Form matters as much as content in a one-liner like this. The entry is a
single sentence, comfortably inside the two-hundred-character limit, and it
resists explaining itself further. There is no second sentence to soften the
accusation, no aside about spare keys, and no neutral narrator to mediate
between the owner and the bunch of metal sulking indoors. Everything the
reader needs is packed into one breath: the lock-in, the paint tin, the
bend, the soreness, and the injured professional pride. Keeping the line
lean also keeps the voice clear. The keys sound pleased with their own
reasoning and only slightly guilty about the person waiting outside, which
is exactly the balance the brief calls for.

Running the entry is intentionally trivial, because the writing is the
whole product. The script `main.py` holds the sentence as a constant,
checks that it is between one and two hundred characters and not merely
whitespace, and writes it as UTF-8 text to a file named `entry.txt`. The
destination directory comes from the `OUTPUT_DIR` environment variable and
defaults to `/output`, matching the convention expected by the bounty
harness. For a local trial, point `OUTPUT_DIR` at any writable folder and
run the script with Python 3; the folder is created if it does not already
exist, and the resulting `entry.txt` contains exactly the one sentence and
nothing else.

The repository itself is correspondingly small. `main.py` is the only
executable piece and has no dependencies beyond the Python standard
library. This `README.md` describes the entry and how the joke is put
together. The `.makefun/owner.json` file records the wallet associated with
the submission, in the format the make.fun tooling expects. Any `out/`
directory you may see after a local run is just a scratch destination used
to verify the generated `entry.txt` before submission; it is not part of
the entry proper. If you reuse the idea, the honest way to improve it is
not to add machinery but to find a sharper grievance, a more specific
misuse, or a cleaner final phrase, and then stop before the sentence
starts explaining why it is funny.
