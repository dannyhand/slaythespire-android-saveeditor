<p align="center">
  <img src="icons/icon-512.png" width="128" height="128" alt="Slay the Spire Android Save Editor App Icon">
</p>

<h1 align="center">Slay the Spire Android Save Editor</h1>

Reads and edits the progress files of Slay the Spire for Android, right in your browser. Nothing is uploaded. It works with the Steam version's files too.

Try it out at [dannyhand.us/sts](https://dannyhand.us/sts/)

<p align="center">
  <img src="screenshots/characters.png" width="30%" alt="Characters tab with unlock switches and ascension sliders">
  <img src="screenshots/unlocks.png" width="30%" alt="Unlocks tab with cards listed by character">
  <img src="screenshots/save-and-install.png" width="30%" alt="Save and install tab with a command to copy and a zip to download">
</p>

## What you can edit

- **Characters:** unlocks, Ascension level, stats, and the Beat the Game and Neow Bonus flags
- **Unlocks:** cards, relics and bosses
- **Compendium:** which cards, relics and bosses you've seen
- **Anything else:** every file can be edited as JSON

You can also start from a fully unlocked or completely empty save. Runs in progress can't be edited.

## Using it on Android

You need root, or [Shizuku](https://shizuku.rikka.app/) and a terminal app like aShell.

1. Get your save ready for editing with the [Android unlock guide](https://dannyhand.us/sts/sts-android-unlocks.html). You only do this once. Without root, your current progress doesn't carry over.
2. Copy your files out with the command on the editor's first page, and load them.
3. Make your changes, then open **Save & install**. Copy the command it makes into aShell, or download your save as a zip.

Keep a copy of your original files before installing edited ones.

## Running it yourself

It's plain HTML, CSS and JavaScript, with no build step. Open `index.html`, or copy the files to any web server. [TOOLS.md](TOOLS.md) explains the scripts that make the icons and screenshots.

## Support

The editor is free, with no ads. If you enjoy it, you can donate with [PayPal](https://paypal.me/dannyhand), [Cash App](https://cash.app/$dannyhandjr), [Ko-fi](https://ko-fi.com/dannyhand) or [GitHub Sponsors](https://github.com/sponsors/dannyhand).

## License

The code is under the [MIT License](LICENSE). This is an unofficial fan project, not affiliated with Mega Crit or Humble Games.
