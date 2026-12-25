#!/usr/bin/env python3
"""Run an explicit authorized check, retain log and execution metadata.

No shell, no implicit commands, no existing logfile overwrite. Exit 0 only
means the child command exited 0; assess test counts and tool evidence separately.
"""
import argparse
import json
from pathlib import Path
import platform
import subprocess
import sys
import time


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--label", required=True)
    parser.add_argument("--cwd", type=Path, required=True)
    parser.add_argument("--log", type=Path, required=True)
    parser.add_argument("--timeout", type=float, default=600)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    a = parser.parse_args(argv)
    cmd = a.command[1:] if a.command and a.command[0] == "--" else a.command
    if not cmd or a.timeout <= 0:
        parser.error("provide a command after -- and positive timeout")
    log = a.log.absolute()
    meta = log.with_name(log.name + ".json")
    start = time.monotonic()
    result = {"label": a.label, "command": cmd, "cwd": str(a.cwd.absolute()),
              "platform": platform.platform(), "timeout_seconds": a.timeout,
              "log": str(log), "exit_code": None, "status": "NOT_RUN"}
    try:
        log.parent.mkdir(parents=True, exist_ok=True)
        if meta.exists():
            raise FileExistsError(str(meta))
        with log.open("xb") as f:
            try:
                completed = subprocess.run(cmd, cwd=a.cwd, stdout=f,
                                           stderr=subprocess.STDOUT, timeout=a.timeout,
                                           shell=False, check=False)
                result["exit_code"] = completed.returncode
                result["status"] = "EXITED_OK" if completed.returncode == 0 else "EXITED_ERROR"
            except subprocess.TimeoutExpired:
                result["status"] = "TIMEOUT"
            except OSError as error:
                result["status"] = "BLOCKED"
                result["error"] = str(error)
        result["elapsed_seconds"] = round(time.monotonic() - start, 3)
        with meta.open("x", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return {"EXITED_OK": 0, "EXITED_ERROR": 1, "TIMEOUT": 2, "BLOCKED": 2}[result["status"]]
    except OSError as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
