# SPDX-License-Identifier: MIT
import os
from pathlib import Path

# Drafts considered:
# - It was a weekend shim until billing, auth, and the dashboard quietly
#   built on its bug; pull it and production files a missing-person report.
# - I left a TODO to remove it, and production promoted it: three services
#   now depend on the exact wrong answer it gives.
# - Sorry, the shim is load-bearing: downstream systems treat its malformed
#   output as spec, and fixing it would break them correctly.
# The winner below keeps the concrete dependency, the reason removal hurts,
# and the cleanup-versus-outage turn in one tight admission.
LINE = (
    "I added it as a temporary shim for one deploy, but billing, auth, and "
    "two dashboards now parse its typo as spec; removing it isn't cleanup, "
    "it's an outage."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
