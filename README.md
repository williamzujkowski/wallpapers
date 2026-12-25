# Wallpapers

Six scenes of imagined worlds, from a server hall lit in amber to a city built around a circular fortress. I created these images with OpenAI and Google Gemini on December 25, 2026.

Click a preview to open the full-resolution file.

| | |
| --- | --- |
| [![Amber Signal in the Server Hall](previews/amber-signal-in-the-server-hall.jpg)](images/amber-signal-in-the-server-hall.png)<br>**Amber Signal in the Server Hall** · 1672 × 941 | [![Canyon of Books in Blue Light](previews/canyon-of-books-in-blue-light.jpg)](images/canyon-of-books-in-blue-light.png)<br>**Canyon of Books in Blue Light** · 1672 × 941 |
| [![Crystalline Web of Emergent Intelligence](previews/crystalline-web-of-emergent-intelligence.jpg)](images/crystalline-web-of-emergent-intelligence.png)<br>**Crystalline Web of Emergent Intelligence** · 1672 × 941 | [![Citadel at Dusk](previews/citadel-at-dusk.jpg)](images/citadel-at-dusk.jpeg)<br>**Citadel at Dusk** · 2688 × 1512 |
| [![Suspended Worlds of the Sandbox](previews/suspended-worlds-of-the-sandbox.jpg)](images/suspended-worlds-of-the-sandbox.png)<br>**Suspended Worlds of the Sandbox** · 1672 × 941 | [![The Luminous Machine Council](previews/the-luminous-machine-council.jpg)](images/the-luminous-machine-council.png)<br>**The Luminous Machine Council** · 1672 × 941 |

## Get the collection

Clone the public repository over HTTPS.

```sh
git clone https://github.com/williamzujkowski/wallpapers.git
cd wallpapers
```

Choose a file from `images/` in your desktop settings. Run `git pull --ff-only` from this folder to get updates.

## Rotate on GNOME

The slideshow targets Ubuntu Desktop 22.04, 24.04 and 26.04 with GNOME. It was tested on Ubuntu 26.04.1. Run this from the checkout as your signed-in desktop user with Python 3.10 or later and `gsettings` installed. On other desktop environments, select the `images/` folder in your wallpaper settings if folder rotation is available.

```sh
/usr/bin/python3 rotate.py
```

The slideshow cycles through the images alphabetically every 30 minutes with a five-second fade. It uses the same collection in light and dark mode. Run the command again after moving the checkout or adding images. Use `/usr/bin/python3 rotate.py --check` to preview changes without writing settings. To stop rotation, choose another background in **Settings → Appearance**.
