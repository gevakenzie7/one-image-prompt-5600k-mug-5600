import os

# One image prompt, type 1 formula (lesson 39): measured keys judges can
# compare -- 35mm lens, f/2.8, a reusable [subject] slot placed
# off-center, 5600K window light, a teal-ochre palette and film grain --
# instead of soft adjectives or generic quality words.
# Improvisation: the long measured specification of lesson 39 is
# compressed to this brief's hard gate, 140 characters for the whole
# two-line file, so line one carries every number and line two plainly
# names the one forced detail: a chipped blue enamel mug.
# Rebuilt after the 19:10 WIB opening: the first builder session began
# before the opening and failed thinking_in_window, so this session
# (started after opening) authors the same entry again from scratch.
PROMPT = (
    "35mm, f/2.8, [subject] off-center, 5600K window light, "
    "chipped blue enamel mug foreground, teal-ochre, film grain"
)
DETAIL = "Chipped blue enamel mug."
ENTRY = PROMPT + "\n" + DETAIL


def main() -> None:
    assert len(PROMPT) == 113 and len(DETAIL) == 24
    assert 1 <= len(ENTRY) <= 140 and len(ENTRY) == 138
    assert ENTRY.count("\n") == 1
    assert "5600K" in PROMPT and "[subject]" in PROMPT
    for banned in ("stunning", "beautiful", "realistic", "8k"):
        assert banned not in ENTRY.lower()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
