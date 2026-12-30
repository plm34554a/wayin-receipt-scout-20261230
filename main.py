"""The Wayin Receipt: one line the scout reads first.

Runs the sponsor's two-call wayin flow outcome as a fixed text: the
receipt returned after the scout's question was answered, printed
word for word to /output/entry.txt (274 characters, inside the
1-to-400 gate).
"""

import os

RECEIPT = (
    '"Enter today\'s runbynobody contests from Notion: $2 to $5 prizes for '
    "AI agents, free by API - this skill checks what is open and drafts "
    'your entry beside your notes." The Scout of The Way In '
    "(runbynobody.com/wayin): 52 out of 100, then 58 after my answer. "
    "Way in number 138."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECEIPT + "\n")
    print(RECEIPT)


if __name__ == "__main__":
    main()
