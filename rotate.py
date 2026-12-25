"""Install a GNOME slideshow for this checkout."""

from pathlib import Path
from subprocess import run
from xml.etree import ElementTree as xml


def main():
    folder = Path(__file__).resolve().parent / "images"
    pictures = sorted(str(path) for path in folder.iterdir()
                      if path.is_file() and path.suffix.lower() in {".png", ".jpeg", ".jpg"})
    if len(pictures) < 2:
        raise SystemExit("Add at least two images to images/ first.")

    background = xml.Element("background")
    start = xml.SubElement(background, "starttime")
    for field, value in zip(("year", "month", "day", "hour", "minute", "second"),
                            ("2009", "01", "01", "00", "00", "00")):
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
    target.parent.mkdir(parents=True, exist_ok=True)
    xml.indent(background)
    temporary = target.with_suffix(".tmp")
    xml.ElementTree(background).write(temporary, encoding="utf-8")
    temporary.replace(target)
    for key in ("picture-uri", "picture-uri-dark"):
        run(["gsettings", "set", "org.gnome.desktop.background", key, target.as_uri()], check=True)
    print(f"Installed {len(pictures)} wallpapers in {target}")


if __name__ == "__main__":
    main()
