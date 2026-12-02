# placard-3026: emit the single museum-label sentence to /output/entry.txt
import os

ENTRY = "Toaster (2026): a device that browned bread on one side only and, when startled, ejected it onto the floor; its dial, numbered one to six, corresponded to no known scale of brownness."

def emit() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

emit()
