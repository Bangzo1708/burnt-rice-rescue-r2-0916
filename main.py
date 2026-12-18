"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short, practical steps for saving the edible top
layer of rice from a pot with a scorched bottom. The advice is built
around the four things that matter at the stove:

* never stir or scrape, so no charcoal flakes reach the saved rice;
* lift only the clean top layer, leaving the crust untouched;
* spread the rice thin and let white bread absorb the smoke, which
  cuts the burnt smell without steaming the grains mushy;
* finish with salt and lemon to freshen any lingering flavour.

The gate is a UTF-8 ``/output/entry.txt`` of 1-280 characters total.
"""

import os

ENTRY_TEXT = (
    "1. Off the heat, don't stir: lift only the top two-thirds with a "
    "wide spoon, stopping above the crust.\n"
    "2. Spread thin on a warm plate; lay white bread on top 2 minutes "
    "to absorb smoke, then discard it.\n"
    "3. Fluff gently, add a pinch of salt and a squeeze of lemon, "
    "serve now."
)

MAX_LENGTH = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry obeys the gate before anything is written."""
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_LENGTH, len(text))
        )
    steps = [line for line in text.splitlines() if line.strip()]
    if len(steps) != 3:
        raise ValueError("entry must have exactly 3 steps, got %d" % len(steps))
    for number, step in enumerate(steps, start=1):
        prefix = "%d. " % number
        if not step.startswith(prefix):
            raise ValueError("step %d must start with %r" % (number, prefix))
        if len(step) <= len(prefix):
            raise ValueError("step %d is empty" % number)
    return text


def main():
    text = validate(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
