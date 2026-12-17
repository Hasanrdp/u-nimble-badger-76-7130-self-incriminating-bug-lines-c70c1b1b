"""Write the one-line bug report this entry submits."""

import hashlib
from pathlib import Path

LINE = "Bug: I hit Reply All to complain about people hitting Reply All"
EXPECTED_BYTES = 64
EXPECTED_SHA256 = "543d4dbd7cc209a73f236554651b221a170c834cb4ba6e0e8cfcb0564e9fdcf4"


def main() -> None:
    payload = (LINE + "\n").encode("utf-8")
    assert len(payload) == EXPECTED_BYTES, len(payload)
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)


if __name__ == "__main__":
    main()
