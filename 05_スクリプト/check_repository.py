"""Check template structure and quality contract. Python >= 3.10; no dependencies."""
import json
import os
import stat
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_CHECKS = ("setup", "build", "lint", "typecheck", "sast",
                   "secret_scan", "dependency_scan", "test", "coverage")
ALLOW_NA = {"setup", "build", "typecheck"}
APP_DIRS = ("06_ソースコード", "07_テストコード")
REQUIRED_PATHS = (
    "README.md", "AGENTS.md", "CLAUDE.md",
    "01_ドキュメント/00_開発標準・管理ルール/development-standard.md",
    "01_ドキュメント/00_開発標準・管理ルール/security-and-ai-use.md",
    "01_ドキュメント/00_開発標準・管理ルール/quality-policy.md",
    "01_ドキュメント/00_開発標準・管理ルール/agent-roles.md", "01_ドキュメント/00_開発標準・管理ルール/source-map.md",
    "01_ドキュメント/00_開発標準・管理ルール/github-setup.md", "01_ドキュメント/09_プロジェクト管理/gates.md",
    "01_ドキュメント/09_プロジェクト管理/traceability.csv", "01_ドキュメント/09_プロジェクト管理/ai-use-log.csv",
    "01_ドキュメント/01_企画/project-plan.md", "01_ドキュメント/01_企画/ai-use-plan.md",
    "01_ドキュメント/02_要件定義/requirements.md", "01_ドキュメント/03_設計/architecture.md",
    "01_ドキュメント/03_設計/detail-design.md", "01_ドキュメント/03_設計/threat-model.md",
    "01_ドキュメント/03_設計/test-plan.md", "01_ドキュメント/04_実装/task-plan-template.md",
    "01_ドキュメント/05_テスト/test-cases.md", "01_ドキュメント/05_テスト/test-results.md",
    "01_ドキュメント/06_品質確認/review-report.md", "01_ドキュメント/06_品質確認/quality-report.md",
    "01_ドキュメント/07_リリース/release-plan.md", "01_ドキュメント/07_リリース/release-record.md",
    "01_ドキュメント/08_運用・保守/runbook.md", "01_ドキュメント/08_運用・保守/incident-template.md",
    "02_AI指示プロンプト/README.md", "02_AI指示プロンプト/05-tdd.md", "02_AI指示プロンプト/07-independent-review.md",
    "03_チェックリスト/01-start.md", "03_チェックリスト/02-quality.md", "03_チェックリスト/03-release.md",
    "03_チェックリスト/04-incident.md", "03_チェックリスト/05-ai-ready.md", "03_チェックリスト/06-tool-approval.md",
    ".github/workflows/quality.yml", ".github/pull_request_template.md",
    ".agents/skills/ds930-development/SKILL.md", ".claude/skills/ds930-development/SKILL.md",
    "04_設定/quality.json", "05_スクリプト/run_quality.py",
)

def load_config(root):
    return json.loads((root / "04_設定/quality.json").read_text(encoding="utf-8"))

def nonempty_string(value):
    return isinstance(value, str) and bool(value.strip())

def validate_config(cfg):
    errors = []
    if not isinstance(cfg, dict):
        return ["quality config must be an object"]
    mode = cfg.get("mode")
    if mode not in ("template", "active"):
        errors.append("mode must be template or active")
    timeout = cfg.get("timeout_seconds")
    if type(timeout) is not int or not 1 <= timeout <= 1800:
        errors.append("timeout_seconds must be an integer 1..1800")
    checks = cfg.get("checks")
    extras = cfg.get("additional_checks")
    if not isinstance(checks, dict) or set(checks) != set(REQUIRED_CHECKS):
        return errors + ["checks must contain exactly the required check names"]
    if not isinstance(extras, dict) or set(extras) & set(REQUIRED_CHECKS):
        return errors + ["additional_checks must be a separate object"]
    if mode == "active" and not nonempty_string(cfg.get("approval_reference")):
        errors.append("active mode requires a human approval reference")
    for name, item in {**checks, **extras}.items():
        if not isinstance(item, dict):
            errors.append(f"{name}: invalid check")
            continue
        commands = item.get("commands")
        na = item.get("not_applicable")
        valid = isinstance(commands, list) and all(
            isinstance(cmd, list) and cmd and all(isinstance(x, str) and x.strip() and "\x00" not in x for x in cmd)
            for cmd in commands
        )
        if not valid or type(na) is not bool:
            errors.append(f"{name}: invalid commands or not_applicable")
            continue
        if na:
            if name in REQUIRED_CHECKS and name not in ALLOW_NA:
                errors.append(f"{name}: cannot be waived by initial contract")
            if commands or not nonempty_string(item.get("reason")) or not nonempty_string(item.get("approval_reference")):
                errors.append(f"{name}: NA requires no commands, reason and approval reference")
        elif mode == "active" and not commands:
            errors.append(f"{name}: no actual command configured")
    return errors

# Only documentation and the shipped infrastructure may precede application checks.
TEMPLATE_FILES = {
    ".gitattributes", ".gitignore", "VERSION", ".githooks/pre-push",
    ".github/CODEOWNERS", ".github/CODEOWNERS.example", ".github/workflows/quality.yml",
    "04_設定/quality.json",
    "05_スクリプト/check_repository.py", "05_スクリプト/run_quality.py",
    "05_スクリプト/test_quality_harness.py",
}
DOCUMENT_TYPES = {".md", ".rst", ".adoc", ".csv", ".pdf", ".png", ".jpg", ".jpeg"}


def fail_walk(error):
    raise error


def is_link(path):
    info = path.lstat()
    # Windows junctions are reparse points even on Python versions without is_junction().
    return stat.S_ISLNK(info.st_mode) or bool(
        os.name == "nt" and info.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def check_template_files(root):
    errors = []
    for folder, dirs, files in os.walk(root, onerror=fail_walk):
        relative = Path(folder).relative_to(root)
        if not relative.parts:
            dirs[:] = [name for name in dirs if name != ".git"]
            files = [name for name in files if name != ".git"]  # linked worktree
        for name in list(dirs):
            if is_link(Path(folder) / name):
                errors.append(f"linked directory in template mode: {relative / name}")
                dirs.remove(name)
        for name in files:
            path = relative / name
            if is_link(root / path):
                errors.append(f"linked file in template mode: {path}")
                continue
            if path.parts[0] in APP_DIRS:
                if path.parts[1:] == ("README.md",):
                    continue
            elif path.as_posix() in TEMPLATE_FILES or path.suffix.lower() in DOCUMENT_TYPES:
                continue
            elif relative.name == "__pycache__" and path.suffix == ".pyc":
                continue
            errors.append(f"unexpected file in template mode: {path} (configure active checks first)")
    return errors


def inspect_repository(root):
    """Return the checked configuration together with any structural or policy errors."""
    cfg = None
    errors = []
    for relative in REQUIRED_PATHS:
        path = root / relative
        if not path.is_file() or not path.stat().st_size:
            errors.append(f"missing or empty: {relative}")
    try:
        cfg = load_config(root)
        errors.extend(validate_config(cfg))
        if isinstance(cfg, dict) and cfg.get("mode") == "template":
            errors.extend(check_template_files(root))
        agents = root / "AGENTS.md"
        if agents.is_file() and len(agents.read_text(encoding="utf-8").splitlines()) >= 200:
            errors.append("AGENTS.md reached 200 lines; move detailed instructions out")
    except (OSError, ValueError) as exc:
        errors.append(f"config or guide read error: {exc}")
    return cfg, errors


def check_structure(root):
    return inspect_repository(root)[1]


if __name__ == "__main__":
    errors = check_structure(ROOT)
    for error in errors:
        print("ERROR:", error)
    if errors:
        sys.exit(1)
    print("Repository structure / quality contract OK (not an application quality verdict)")
