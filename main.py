# Bus excuse: a false cord-pull distracts the bus, then pride stops it reversing.
# One sentence, bus voice, specific passenger detail instead of a generic apology.
import os
sentence = "I saw you waving, honest, but the woman in the red coat pulled my cord, stood up, then sat back down to finish her crossword, and by the time I finished silently judging her, your stop was already in my mirror and reversing felt more embarrassing than abandoning you."
print(sentence)
try:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(sentence + "\n")
except OSError:
    pass
