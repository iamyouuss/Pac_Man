import json
from typing import Any

from ..errors import ConfigError


def _parse_json(text: str) -> dict[str, Any]:
    """Parse a JSON text whose root must be an object.

    Args:
        text: the JSON text, without comments

    Returns:
        dict[str, Any]: the parsed JSON object

    Raises:
        ConfigError: if the JSON is invalid or its root is not an object
    """
    try:
        loaded_json = json.loads(text)
    except json.JSONDecodeError as e:
        raise ConfigError(f"Invalid JSON at line {e.lineno}: {e.msg}") from e
    if not isinstance(loaded_json, dict):
        raise ConfigError("config must be a JSON object ({...})\n"
                          f"Found {type(loaded_json).__name__}")
    return loaded_json


def _strip_comments(text: str) -> str:
    """Blank out the comment lines, i.e. those whose first character is '#'.

    Leading spaces are ignored. Comments are replaced by empty lines rather
    than removed, so the line numbers in JSON errors still match the file.
    A '#' placed after some JSON on the same line is not a comment.

    Args:
        text: the raw content of the config file

    Returns:
        str: the text with its comment lines emptied
    """
    result = []
    for line in text.splitlines():
        if line.strip().startswith("#"):
            result.append("")
        else:
            result.append(line)
    return "\n".join(result)


def _read_file(path: str) -> str:
    """Read a whole UTF-8 text file.

    Args:
        path: path to the file

    Returns:
        str: the content of the file

    Raises:
        ConfigError: if the file cannot be read or is not valid UTF-8
    """
    try:
        with open(path, encoding="utf-8") as f:
            file_content = f.read()
    except OSError as e:
        msg = e.strerror if e.strerror is not None else ""
        raise ConfigError(f"Cannot read '{path}': {msg}"
                          ) from e
    except UnicodeDecodeError as e:
        raise ConfigError(f"Cannot read '{path}': file is not valid UTF-8"
                          ) from e
    return file_content


def load_raw_config(path: str) -> dict[str, Any]:
    """Load a JSON config file that may contain '#' comment lines.

    Only the JSON syntax is checked: the keys and values are returned as
    found in the file, without validation or default values.

    Args:
        path: path to the config file

    Returns:
        dict[str, Any]: the raw config

    Raises:
        ConfigError: if the file cannot be read or is not a valid JSON object
    """
    config = _read_file(path)
    stripped_config = _strip_comments(config)
    parsed_config = _parse_json(stripped_config)

    return parsed_config
