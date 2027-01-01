# Parsing test configs

Broken on purpose, to test `pacman/config/parser.py` (`load_raw_config`).
These files only test the **file and JSON syntax**. Bad values (wrong types,
negative numbers, missing keys...) belong to the `settings.py` tests.

Run one with: `python3 pac-man.py configs/parsing/<file>`

## Must fail with a `ConfigError` (clear message, no traceback)

| File | What is wrong |
|---|---|
| `empty.json` | the file is empty |
| `whitespace_only.json` | only spaces, tabs and empty lines |
| `comments_only.json` | only comment lines, no JSON left |
| `trailing_comma.json` | comma after the last key |
| `missing_closing_brace.json` | the final `}` is missing |
| `missing_comma.json` | no comma between two keys |
| `single_quotes.json` | keys between `'` instead of `"` |
| `unquoted_key.json` | key without quotes |
| `two_objects.json` | two JSON objects one after the other |
| `root_is_list.json` | valid JSON, but the root is a list |
| `root_is_string.json` | valid JSON, but the root is a string |
| `root_is_number.json` | valid JSON, but the root is a number |
| `root_is_null.json` | valid JSON, but the root is `null` |
| `not_utf8.json` | contains a byte that is not valid UTF-8 (Latin-1 `é`) |
| `inline_comment.json` | `#` comment at the end of a line (not supported) |
| `c_style_comment.json` | `//` comment (not supported) |

## Must load

| File | What it checks |
|---|---|
| `comments_everywhere.json` | comments before, inside (indented with spaces or a tab) and after the object |
| `hash_in_string.json` | a `#` inside a string value is kept |
| `escaped_quote_with_hash.json` | a `#` inside a string that also contains escaped quotes |
| `empty_object.json` | `{}` is valid for the parser (the defaults are applied later by `settings.py`) |

## Depends on your choices

| File | Result |
|---|---|
| `utf8_bom.json` | UTF-8 file starting with a BOM: fails with `encoding="utf-8"`, loads with `encoding="utf-8-sig"` |

If you add support for end-of-line or `//` comments, move `inline_comment.json`
and `c_style_comment.json` to the "must load" table.

## Not files: test these by hand

- a path that does not exist: `python3 pac-man.py configs/parsing/nope.json`
- a directory: `python3 pac-man.py configs/parsing`
- a file without read permission: copy any file, then `chmod 000` it
- no argument, or two arguments
