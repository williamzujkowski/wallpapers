"""Install a GNOME slideshow for this checkout."""

from argparse import ArgumentParser
from pathlib import Path
from subprocess import CalledProcessError, run
from tempfile import NamedTemporaryFile
from xml.etree import ElementTree as xml


def setting(action: str, key: str, *values: str) -> str:
    result = run(
        ["gsettings", action, "org.gnome.desktop.background", key, *values],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def apply_settings(pending: dict[str, str], uri: str) -> None:
    attempted = []
    try:
        for key in pending:
            attempted.append(key)
            setting("set", key, uri)
            if setting("get", key) != uri:
                raise RuntimeError(f"GNOME did not save {key}")
    except (CalledProcessError, OSError, RuntimeError):
        for key in reversed(attempted):
            try:
                if setting("get", key) != pending[key]:
                    setting("set", key, pending[key])
                if setting("get", key) != pending[key]:
                    raise RuntimeError(f"GNOME did not restore {key}")
            except (CalledProcessError, OSError, RuntimeError) as failure:
                print(f"Rollback failed for {key}: {failure}")
        raise


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Report pending changes only"
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path.home() / ".local/share/backgrounds/william-wallpapers.xml",
    )
    args = parser.parse_args()
    script = Path(__file__).absolute()
    folder = script.parent / "images"
    if script.is_symlink() or folder.is_symlink():
        raise SystemExit("Use a regular script and images directory.")
    for path in folder.iterdir():
        if path.is_symlink():
            raise SystemExit(f"Remove the symlink from images: {path}")
    pictures = sorted(
        str(path)
        for path in folder.iterdir()
        if path.is_file() and path.suffix.lower() in {".png", ".jpeg", ".jpg"}
    )
    if len(pictures) < 2:
        raise SystemExit("Add at least two images to images/ first.")

    background = xml.Element("background")
    start = xml.SubElement(background, "starttime")
    for field, value in zip(
        ("year", "month", "day", "hour", "minute", "second"),
        ("2009", "01", "01", "00", "00", "00"),
        strict=True,
    ):
        xml.SubElement(start, field).text = value

    for index, picture in enumerate(pictures):
        still = xml.SubElement(background, "static")
        xml.SubElement(still, "duration").text = "1795.0"
        xml.SubElement(still, "file").text = picture
        fade = xml.SubElement(background, "transition")
        xml.SubElement(fade, "duration").text = "5.0"
        xml.SubElement(fade, "from").text = picture
        xml.SubElement(fade, "to").text = pictures[(index + 1) % len(pictures)]

    target = args.output.absolute()
    xml.indent(background)
    content = xml.tostring(background, encoding="utf-8")
    xml.fromstring(content)
    if target.is_symlink():
        raise SystemExit(f"Refusing a symlinked slideshow: {target}")
    needs_write = not target.exists() or target.read_bytes() != content
    uri = f"'{target.as_uri()}'"
    pending = {}
    for key in ("picture-uri", "picture-uri-dark"):
        current = setting("get", key)
        if current != uri:
            if setting("writable", key) != "true":
                raise SystemExit(f"GNOME setting is locked: {key}")
            pending[key] = current
    if not needs_write and not pending:
        print("unchanged")
        return
    if args.check:
        print("would change")
        return
    if needs_write:
        target.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(dir=target.parent, delete=False) as output:
            temporary = Path(output.name)
            try:
                output.write(content)
                output.close()
                temporary.replace(target)
            finally:
                temporary.unlink(missing_ok=True)
    apply_settings(pending, uri)
    print("changed")


if __name__ == "__main__":
    main()
