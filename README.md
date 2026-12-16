<p align="center">
  <img src="docs/images/icon.png" width="96" alt="Rat-Attack icon">
</p>

<h1 align="center">Rat-Attack</h1>

<p align="center">
  <b>Robots vs rats.</b> A top-down twin-stick roguelite.<br>
  <a href="https://aidan-apl.github.io/rat-attack/">Website</a> ·
  <a href="https://aidan-apl.github.io/rat-attack/play/">Play in your browser</a> ·
  <a href="https://github.com/Aidan-APL/rat-attack/releases/latest/download/RatAttack.apk">Download for Android (RatAttack.apk)</a> ·
  <a href="https://github.com/Aidan-APL/rat-attack/releases/latest/download/RatAttack.ipa">Download for iPhone (RatAttack.ipa)</a>
</p>

<p align="center">
  <img src="docs/images/screen-play.jpg" width="720" alt="Gameplay in the Toy Room">
</p>

## What's in the game

- 16 rooms (each with its own twist), 16 rat types, 7 bosses that get enraged at half health
- 10 weapons with upgrades, skill trees, upgrade combos and random events
- 16 robots, 21 pets, and 124 cosmetics (paints, hats, sprays, trails, weapon skins)
- 6 kinds of case with Common → Mythical rarities, shiny robots and case keys
- Normal, Hard and Nightmare difficulty, plus a daily challenge

## How the repo is laid out

The whole game is one web page. Each platform wraps the same page.

| Folder | What it is |
|---|---|
| `web/rat-attack.html` | **The game.** Edit this file. |
| `tools/build.py` | Copies the game into each app below, with the fonts embedded. Run it after editing the game. |
| `app/` | Android app (Kotlin WebView, landscape, vibration) |
| `ios/` | iPhone app (SwiftUI WebView, landscape, haptics) |
| `docs/` | The website (GitHub Pages), including `docs/play/` to play in a browser |

```sh
python3 tools/build.py
```

## Builds

- **Android:** every push to `main` builds `RatAttack.apk` and publishes it as a new [release](https://github.com/Aidan-APL/rat-attack/releases).
- **iPhone:** changes in `ios/` build an unsigned `RatAttack.ipa` on a GitHub Mac and add it to the newest release. Sideloadly or AltStore signs it with your own Apple ID when you install it.

### Android signing (so updates install over each other)

Without signing secrets, each build uses a temporary debug key, and Android won't install an update over a version signed with a different key. To fix that, add these repository secrets (**Settings › Secrets and variables › Actions**):

| Secret | Value |
|---|---|
| `KEYSTORE_BASE64` | Your keystore file, base64-encoded (`base64 -i release.jks`) |
| `KEYSTORE_PASSWORD` | The keystore password |
| `KEY_ALIAS` | The key alias |
| `KEY_PASSWORD` | The key password |

The secrets are set up: every build since 1.0.3 is signed with the Rat-Attack release key, so updates install over the previous version.
