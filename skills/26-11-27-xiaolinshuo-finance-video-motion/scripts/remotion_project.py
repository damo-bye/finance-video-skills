"""Prepare and render a local project with the pinned upstream Remotion engine."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.request import urlretrieve
from zipfile import ZipFile

SKILL = Path(__file__).resolve().parents[1]
COMMIT = "36b89c3cc4cfa3cabc96be4ec30685f731d2dc74"
VERSION = "4.0.242"
UPSTREAM_NAME = "xiaolin-explainer-packaging"
ARCHIVE = f"https://codeload.github.com/howoneai/{UPSTREAM_NAME}/zip/{COMMIT}"


def prepare_pinned(project, work):
    archive = work / "upstream.zip"
    folder = f"{UPSTREAM_NAME}-{COMMIT}"
    print("Downloading pinned upstream source:", COMMIT, flush=True)
    urlretrieve(ARCHIVE, archive)
    with ZipFile(archive) as upstream:
        for entry in upstream.infolist():
            parts = entry.filename.split("/")
            if parts[0] != folder or ".." in parts or ":" in entry.filename or "\\" in entry.filename:
                raise SystemExit("Unexpected path in the upstream archive.")
        upstream.extractall(work)
    prepare(work / folder, project)


def prepare(upstream, project):
    source = upstream / UPSTREAM_NAME
    engine = source / "templates" / "engine"
    if not (engine / "src" / "index.ts").is_file():
        raise SystemExit("Point --upstream to the extracted upstream repository root.")
    revision = upstream.name.endswith("-" + COMMIT)
    if (upstream / ".git").exists():
        result = subprocess.check_output(["git", "-C", str(upstream), "rev-parse", "HEAD"], text=True)
        revision = result.strip() == COMMIT
    if not revision:
        raise SystemExit("Use the pinned archive or a git checkout at " + COMMIT)
    if project.exists():
        raise SystemExit("Project must be a new directory: " + str(project))
    shutil.copytree(engine, project, ignore=shutil.ignore_patterns("node_modules", "package-lock.json"))
    shutil.copy2(upstream / "LICENSE", project / "UPSTREAM-LICENSE")
    shutil.copytree(source / "references", project / "upstream-references")
    shutil.copytree(source / "templates", project / "upstream-examples", ignore=shutil.ignore_patterns("engine"))
    for file in (SKILL / "templates").iterdir():
        shutil.copy2(file, project / file.name)
    shutil.copy2(SKILL / "scripts" / "render-remotion.mjs", project)
    package_path = project / "package.json"
    package = json.loads(package_path.read_text(encoding="utf8"))
    for name in ("@remotion/bundler", "@remotion/renderer"):
        package["dependencies"][name] = VERSION
    package_path.write_text(json.dumps(package, indent=2) + "\n", encoding="utf8")
    print("Prepared:", project)


def render(project, output, browser):
    if not (project / "node_modules" / "remotion" / "package.json").is_file():
        raise SystemExit("Run npm install in the prepared project first.")
    output = output.resolve()
    if output.suffix.lower() != ".mp4" or output.exists() or not output.parent.is_dir():
        raise SystemExit("Choose a new .mp4 output in an existing directory.")
    temporary = output.with_suffix(".partial.mp4")
    if temporary.exists():
        raise SystemExit("A partial render already exists: " + str(temporary))
    def run(command):
        subprocess.run(command, cwd=project, check=True)

    run([sys.executable, "-X", "utf8", "story_core.py", "timeline.json", "scenes.py"])
    command = ["node", "render-remotion.mjs", str(temporary)]
    if browser:
        command.append(str(browser.resolve()))
    try:
        run(command)
        temporary.replace(output)
    finally:
        temporary.unlink(missing_ok=True)
    print("Rendered:", output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    init = sub.add_parser("prepare")
    init.add_argument("--upstream", type=Path, help="Existing checkout or extracted pinned archive")
    init.add_argument("--project", type=Path, required=True)
    clip = sub.add_parser("render")
    clip.add_argument("--project", type=Path, required=True)
    clip.add_argument("--output", type=Path, required=True)
    clip.add_argument("--browser", type=Path)
    args = parser.parse_args()
    if args.command == "prepare":
        project = args.project.resolve()
        if project.exists() or not project.parent.is_dir():
            raise SystemExit("Choose a new project directory inside an existing parent.")
        if args.upstream:
            prepare(args.upstream.resolve(), project)
        else:
            with TemporaryDirectory(prefix="remotion-upstream-", dir=project.parent) as work:
                prepare_pinned(project, Path(work))
    else:
        render(args.project.resolve(), args.output, args.browser)
