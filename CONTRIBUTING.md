# Adding an extension

1. Write the file. [FORMAT.md](FORMAT.md) explains it, and the folders in `extensions/` are examples to start from.
2. Add it to the app with Settings > Extensions > Add from a file, and try everything. The app checks all formulas and says where a mistake is.
3. Put it in a folder that is called like its id: `extensions/<id>/extension.json`, and open a pull request. You can do this in the browser.

If you have Python, `python scripts/catalog.py check` finds formal mistakes. Otherwise the check runs in your pull request.

Only add files in the folder of your extension. `index.json` and `stats.json` are updated after your pull request is merged, and the extension appears in the
app shortly after that.

## What is accepted

- It is useful for others and does what its description says.
- The results are right. Please write in the pull request where uncommon formulas come from, and give an example with its result.
- It has one of these licenses: `CC0-1.0`, `CC-BY-4.0`, `CC-BY-SA-4.0`, `MIT`, `Apache-2.0`, `GPL-3.0-only`, `GPL-3.0-or-later`, `Unlicense`. Only add what you wrote yourself or
  may share under this license.
- Names and texts are your own, without brands, advertising or offensive content. Links belong in `contact` only.
- Tools about health or money say that they are estimates.

`contact` is optional: a web address that starts with `https://`, or an email address. Everyone can see it.

## Changing or removing an extension

Open a pull request that changes the file and raises its `version`, so that the app offers the update. Or one that deletes the folder. Extensions of other people
are only changed with their consent.
