# The extension file

An extension is one file called `extension.json`. This is a small one:

```json
{
  "format": 1,
  "id": "round-things",
  "name": "Round things",
  "version": "1.0",
  "author": "Your name or nickname",
  "contact": "https://example.org/you",
  "license": "CC0-1.0",
  "icon": "shapes",
  "description": "Circles and spheres.",
  "functions": [
    { "name": "circle", "parameters": ["r"], "expression": "pi*r^2", "description": "Area of a circle" }
  ],
  "tools": [
    {
      "id": "pizza",
      "name": "Pizza",
      "description": "Which size is the better deal?",
      "fields": [
        { "name": "diameter", "label": "Diameter", "default": "30", "unit": "cm" },
        { "name": "price", "label": "Price", "default": "11.50" }
      ],
      "results": [
        { "label": "Area", "expression": "circle(diameter/2)", "decimals": 0, "unit": "cm²", "name": "area" },
        { "label": "Price for 100 cm²", "expression": "price/area*100", "decimals": 2 }
      ]
    }
  ]
}
```

`format`, `id`, `name` and at least one of the lists below are needed. To share an extension here, `author`, `license`, `version` and `description` are needed as well.

## Formulas

Formulas are written like in the calculator: `+ - * / ^`, brackets and all functions of the app, like `sqrt(x)`, `sin(x)`, `round(x,2)`, `floor(x)`, `min(a,b)` or
`if(condition, then, otherwise)` with conditions like `x>3` or `x=0`. `pmt(rate, count, amount)` is the payment for a loan. HELP.md of the app and its function keys show more.

- Names have a letter first, then letters, digits or `_`, and 20 characters at most. Names that the app already has are refused, also single letters like `e`.
- Everything can only use what comes before it: settings, then constants, then functions, then the rest. A function cannot call itself.
- In tools, angles are degrees. In the calculator, functions use what the user chose there.

## The lists

| List | Entries |
| --- | --- |
| `settings` | Fields like those of tools. The user changes them in Settings > Extensions, and all formulas can use their names |
| `constants` | `name`, `value` (a number or formula), `description` |
| `functions` | `name`, `parameters` (one to eight different small letters, except e and i), `expression`, `description` |
| `keys` | `title`, `name` (up to 5 characters, shown when the list is closed), `keys` (exactly nine). A key has a `label` and what it types as `input`. Without `input`, it types the label, with `(` for functions |
| `tools` | `id`, `name`, `description`, `icon`, `fields`, `results`, see below |
| `modes` | `id`, `name`, `icon`, `tools` (ids of tools in this file). Each one appears in the list of modes |
| `graphs` | `name`, `lines`. A line has the `text` that you would type in the graphing mode, and a `color` from 0 to 7 |
| `units` | `group`, `name`, `size` in the unit of the group. For temperatures also `offset` |

Groups of units and what `size` is measured in: `length` (metres), `area` (square metres), `volume` (cubic metres), `weight` (kilograms), `temperature` (kelvin),
`speed` (metres per second), `power` (watts), `energy` (joules), `pressure` (pascals), `time` (seconds), `angle` (degrees), `data` (bits).

### Fields

| Entry | Meaning |
| --- | --- |
| `name` | The name in formulas |
| `label` | What the user sees |
| `default` | The number at the start |
| `unit` | Optional: shown behind the number |
| `type` | Optional: `number`, `choice` or `switch`. A switch is 0 or 1 |
| `options` | For `choice`: a list of objects with `label` and `value` |

### Results

| Entry | Meaning |
| --- | --- |
| `label` | What the user sees |
| `expression` | The formula. It can use the names of the fields |
| `decimals` | Optional: how many digits after the point, 0 to 10 |
| `unit` | Optional: shown behind the number |
| `name` | Optional: later results can use this one by this name |

## Icons

`icon` is optional and one of the names below. The app has all of these icons and draws them in the colors of the theme, so pictures cannot be added.
The icon of the extension is also used for its tools, modes and graphs. Tools and modes can have their own `icon`.

| Topic | Names |
| --- | --- |
| Numbers | `calculator`, `percent`, `money`, `graph`, `chart`, `table`, `shapes`, `dice` |
| Measuring | `ruler`, `weight`, `temperature`, `pressure`, `speed`, `energy`, `electricity`, `time`, `date`, `history` |
| Science | `science`, `atom`, `electronics`, `code`, `book` |
| Everyday life | `home`, `food`, `drink`, `car`, `fitness`, `heart`, `plant`, `music`, `star` |

Without an icon, or with one that an older version of the app does not know, a puzzle piece is shown. Something missing? Open an issue.

## Limits

One file has 200 kB at most, 200 functions, 200 constants, 100 units, 50 tools, 30 settings, 30 graphs, 10 sets of keys and 5 modes. A tool has up to 20 fields and 20 results.

When the app refuses a file, it says which part has the mistake.
