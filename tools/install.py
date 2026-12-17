"""Install a fresh copy of the skill or create its standalone ZIP. Uses only Python."""

import argparse
import os
import shutil
import zipfile
from pathlib import Path

NAME = "scientific-figure-studio"
SOURCE = Path(__file__).resolve().parents[1] / "skills" / NAME


def files():
    for item in sorted(SOURCE.rglob("*")):
        if item.is_symlink():
            raise ValueError(f"Unexpected link in the skill directory: {item.name}")
        if item.is_file() and (
            item.name in {"requirements.txt", "openai.yaml"}
            or item.suffix in {".md", ".svg", ".py", ".ps1"}
        ):
            yield item, item.relative_to(SOURCE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    dest = parser.add_mutually_exclusive_group()
    dest.add_argument("--dest", type=Path, help="Parent directory of installed skills")
    dest.add_argument("--zip", type=Path, help="Write an archive instead of installing")
    args = parser.parse_args()
    contents = list(files())
    if not (SOURCE / "SKILL.md").is_file():
        parser.error("Run the installer from a complete checkout.")
    if args.zip:
        target = args.zip.expanduser()
        target.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(target, "x", compression=zipfile.ZIP_DEFLATED) as bundle:
            for item, relative in contents:
                entry = zipfile.ZipInfo(
                    (Path(NAME) / relative).as_posix(), date_time=(2020, 1, 1, 0, 0, 0)
                )
                entry.compress_type = zipfile.ZIP_DEFLATED
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                bundle.writestr(entry, item.read_bytes())
    else:
        home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
        target = (args.dest or home / "skills").expanduser() / NAME
        if target.resolve().is_relative_to(SOURCE.resolve()):
            parser.error("Choose a destination outside the source skill directory.")
        target.mkdir(parents=True, exist_ok=False)
        for item, relative in contents:
            (target / relative).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(item, target / relative)
    print(f"{len(contents)} files in {target}")


if __name__ == "__main__":
    try:
        main()
    except FileExistsError as exc:
        raise SystemExit(
            f"Destination already exists. Use a fresh path. {exc.filename}"
        )
