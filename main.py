"""
Why this one-bowl recipe line works, in my own words.

There is no named person here because the brief is a recipe,
so the specificity has to come from quantities instead.
The precise count, 200g of cottage cheese, anchors the bowl
and tells the reader this is a real portion, not a snack.
Whipping it with lemon zest is the small transformative step
that turns a bland tub staple into something deliberate.
Folding in a chopped jammy egg adds richness and a second
protein source without any cooking beyond the egg itself.
Cucumber and cherry tomatoes supply crunch, water, and acid,
so the bowl eats fresh rather than heavy or chalky.
Chili crisp is the petty detail people actually remember,
a spoonful of heat and oil that makes plain food craveable.
Everything seasoning finishes it with salt, garlic, and seeds,
borrowing a familiar flavour the reader already trusts.
The revenge symmetry is against the usual protein meal:
no chicken breast, no stove, no pan to wash afterwards,
yet the payoff, 28g of protein, rivals a cooked lunch.
That number is stated plainly instead of vague health claims,
so the reader can judge the bowl against their own target.
The short hammer at the end, "five minutes flat.",
closes the argument on time, which is the real constraint.
I rejected templated lines about protein power bowls
and gains in a bowl, which promise nothing measurable.
I also rejected long ingredient dumps with no quantities,
because an unmeasured recipe cannot be repeated at home.
The gate limit for this contest is 180 characters,
and the submitted line is 177 characters, just inside.
Using nearly the full allowance buys completeness here,
while still reading as one breathless, practical line.
Determinism matters for reproduction: the text below
is a fixed literal, written once with a single newline,
so every run produces byte-identical output.
No randomness, clock, network, or environment input
can change a single character between executions.

Revision audit: I re-read the line against the 180-character
gate, confirmed the 177-character count, checked that 200g,
28g protein and five minutes all survived editing, and
verified no ingredient was dropped to fit the limit.
"""

import os

TEXT = "Whip 200g cottage cheese with lemon zest, fold in a chopped jammy egg, cucumber, cherry tomatoes, chili crisp and everything seasoning: 28g protein, no stove, five minutes flat."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT + "\n")
