"""Run the test suite with a terminal on stdin and stdout, as in CI."""

import os
import pty
import sys

if __name__ == "__main__":
    os.environ["TERM"] = "xterm-256color"
    os.environ["NO_COLOR"] = ""
    command = [
        sys.executable,
        "-m",
        "pytest",
        "-s",
        "--doctest-modules",
        "./curtsies",
        "./tests",
        *sys.argv[1:],
    ]
    sys.exit(os.waitstatus_to_exitcode(pty.spawn(command)))
