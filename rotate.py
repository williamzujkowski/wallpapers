"""Install a GNOME slideshow for this checkout."""

from argparse import ArgumentParser
from pathlib import Path
from subprocess import run
from tempfile import NamedTemporaryFile
from xml.etree import ElementTree as xml


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Report pending changes only"
    )
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent / "images"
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
        strict=False,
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

    target = Path.home() / ".local/share/backgrounds/william-wallpapers.xml"
    xml.indent(background)
    content = xml.tostring(background, encoding="utf-8")
    needs_write = not target.exists() or target.read_bytes() != content
    schema = "org.gnome.desktop.background"
    pending = []
    for key in ("picture-uri", "picture-uri-dark"):
        current = run(
            ["gsettings", "get", schema, key],
            check=True,
            capture_output=True,
            text=True,
        )
        if current.stdout.strip() != repr(target.as_uri()):
            pending.append(key)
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
    for key in pending:
        run(
            ["gsettings", "set", schema, key, target.as_uri()],
            check=True,
        )
    print("changed")


if __name__ == "__main__":
    main()
