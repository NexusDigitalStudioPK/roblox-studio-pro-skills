from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(command: list[str], **kwargs) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=ROOT, capture_output=True, text=True, **kwargs)


def checks() -> dict[str, object]:
    results: dict[str, object] = {}

    validator = run([sys.executable, str(ROOT / "scripts" / "validate_skill_pack.py")])
    results["skill_pack_validator"] = {"ok": validator.returncode == 0, "output": validator.stdout.strip()}

    unittest = run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"])
    results["python_tests"] = {"ok": unittest.returncode == 0, "output": (unittest.stdout + unittest.stderr).strip()}

    compileall = run([sys.executable, "-m", "compileall", "-q", "scripts", "tests", "roblox-blender-creature/scripts", "roblox-detailed-modeling/assets", "roblox-growth-intelligence-agent/tools"])
    results["python_compile"] = {"ok": compileall.returncode == 0, "output": (compileall.stdout + compileall.stderr).strip()}

    stylua = shutil.which("stylua")
    if stylua:
        luau_files = [str(p) for p in ROOT.rglob("*.luau") if ".uv-cache" not in p.parts and ".git" not in p.parts]
        fmt = run([stylua, "--check", *luau_files])
        results["luau_format"] = {"ok": fmt.returncode == 0, "output": (fmt.stdout + fmt.stderr).strip()}
    else:
        results["luau_format"] = {"ok": None, "output": "Stylua not installed locally; CI performs this check."}

    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    skill_count = len(manifest.get("skills", []))
    results["manifest"] = {"ok": skill_count == len(list(ROOT.glob("roblox-*/SKILL.md"))), "skill_count": skill_count}

    bash = shutil.which("bash")
    if os.name == "nt":
        results["install_sh_syntax"] = {"ok": None, "output": "Bash syntax check is provided by Linux CI; unavailable under native Windows."}
    elif bash:
        shell_check = run([bash, "-n", str(ROOT / "install.sh")])
        unavailable = "Windows Subsystem for Linux has no installed distributions" in (shell_check.stdout + shell_check.stderr)
        if shell_check.returncode == 0:
            results["install_sh_syntax"] = {"ok": True, "output": "bash -n passed"}
        elif unavailable:
            results["install_sh_syntax"] = {"ok": None, "output": "Real Bash unavailable locally; CI performs this check."}
        else:
            results["install_sh_syntax"] = {"ok": False, "output": (shell_check.stdout + shell_check.stderr).strip()}

    ok_values = [item["ok"] for item in results.values() if isinstance(item, dict) and item["ok"] is not None]
    return {"ok": all(ok_values), "checks": results}


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the complete local release check")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    report = checks()
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for name, result in report["checks"].items():
            status = "PASS" if result["ok"] is True else "SKIP" if result["ok"] is None else "FAIL"
            print(f"{status:4} {name}")
        if report["ok"]:
            print("Release check passed.")
        else:
            print("Release check failed.")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
