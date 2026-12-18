"""Run approved local checks; does not deploy or certify quality."""
import argparse
import subprocess
import sys
from check_repository import ROOT, REQUIRED_CHECKS, check_structure, load_config

def execute(root=ROOT, ci=False):
    errors = check_structure(root)
    if errors:
        for error in errors:
            print("ERROR:", error)
        return 1
    cfg = load_config(root)
    if cfg["mode"] == "template":
        print("TEMPLATE ONLY: no application checks executed. Release not approved.")
        return 0 if ci else 2
    checks = cfg["checks"]
    failed = []
    order = list(REQUIRED_CHECKS) + list(cfg["additional_checks"])
    for name in order:
        item = checks.get(name, cfg["additional_checks"].get(name))
        if item["not_applicable"]:
            print(f"NA {name}: {item['reason']} ({item['approval_reference']})")
            continue
        # No shell interpolation: arguments are passed as a vector.
        # The commands themselves must be reviewed, approved and sandboxed.
        for i, command in enumerate(item["commands"], 1):
            print(f"RUN {name} [{i}]: {command[0]} (arguments omitted; check config)", flush=True)
            try:
                result = subprocess.run(command, cwd=root, timeout=cfg["timeout_seconds"], check=False)
                if result.returncode:
                    print(f"FAIL {name} [{i}] exit={result.returncode}")
                    failed.append(name)
                    break
                print(f"PASS {name} [{i}] exit=0")
            except (OSError, subprocess.TimeoutExpired) as exc:
                print(f"FAIL {name} [{i}]: {type(exc).__name__}")
                failed.append(name)
                break
        if name == "setup" and failed:
            print("BLOCKED remaining checks: setup failed")
            return 1
    if failed:
        print("FAILED:", ", ".join(failed))
        return 1
    print("Configured command checks succeeded; independent and human approval remain required.")
    return 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ci", action="store_true", help="allow structure-only template initialization")
    sys.exit(execute(ci=parser.parse_args().ci))
