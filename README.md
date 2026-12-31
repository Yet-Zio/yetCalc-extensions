# yetCalc extensions

Extensions for [yetCalc](https://github.com/Yet-Zio/yetCalc), a free and open source calculator for Android. In the app, open
Settings > Extensions > Browse extensions to install them with one tap.

An extension can add:

- functions and constants for the calculator and the graphing mode
- sets of function keys
- tools: small calculations with fields and results
- new modes in the list of modes, made of tools
- examples for the graphing mode
- units for the converter
- settings of its own, which its formulas can use

## Are extensions safe?

An extension is one JSON file with names, texts, numbers and formulas. The calculation engine of the app calculates the formulas. There is no
program code in an extension, so it cannot read files, use the internet, start anything or see what you calculate. It cannot replace functions of the
app either: the app refuses files that try.

What an extension can still do is calculate something wrong. The formulas are in this repository for everyone to check, and the app lists
everything that an extension adds.

## Make your own

[FORMAT.md](FORMAT.md) explains the file, and the folder `extensions/` is full of examples. Add your file to the app with Settings > Extensions > Add from a
file. To share it with others, see [CONTRIBUTING.md](CONTRIBUTING.md).

## What is in this repository

| Path | Contents |
| --- | --- |
| `extensions/<id>/extension.json` | One extension |
| `index.json` | The list that the app loads. A workflow writes it, please do not edit it by hand |
| `stats.json` | How often each extension was downloaded. Also written by the workflow |
| `scripts/` | The check for pull requests, and the scripts behind the two files above |

## How popular extensions are counted

The app does not report what you install. It loads the files from the [release](https://github.com/Yet-Zio/yetCalc-extensions/releases) of this repository, and
GitHub counts the downloads of release files. Once a day, a workflow copies these numbers to `index.json`. The numbers only say how often a file
was downloaded, not by whom.

## License

Every extension has the license that is named in its file. Everything else in this repository is under [CC0 1.0](LICENSE).
