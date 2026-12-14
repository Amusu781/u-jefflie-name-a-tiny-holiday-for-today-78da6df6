import os
import shutil

ENTRY = (
    "Three-Tap Mug Day: Tap your mug thrice for someone who quietly "
    "helped you, then text them one detail you never forgot—the mug insists."
)


def main():
    out = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
