"""Validate the raw config and build the GameConfig used by the game."""
from dataclasses import dataclass
import logging
import pathlib
from typing import Any


logger = logging.getLogger(__name__)

# TODO: choose the final defaults and bounds, then copy them into the
# Configuration section of the README.
DEFAULT_HIGHSCORE_FILENAME = "highscores.json"

DEFAULT_LIVES = 3
MIN_LIVES, MAX_LIVES = 1, 9

DEFAULT_PACGUM = 42
MIN_PACGUM, MAX_PACGUM = 0, 10_000

DEFAULT_POINTS_PER_PACGUM = 10
DEFAULT_POINTS_PER_SUPER_PACGUM = 50
DEFAULT_POINTS_PER_GHOST = 200
MIN_POINTS, MAX_POINTS = 0, 100_000

DEFAULT_SEED = 42
MIN_SEED, MAX_SEED = 0, 2**31 - 1

DEFAULT_LEVEL_MAX_TIME = 90
MIN_LEVEL_MAX_TIME, MAX_LEVEL_MAX_TIME = 10, 600

DEFAULT_LEVEL_WIDTH, DEFAULT_LEVEL_HEIGHT = 15, 11
MIN_LEVEL_SIZE, MAX_LEVEL_SIZE = 5, 40
MIN_LVL_COUNT = 10


@dataclass(frozen=True)
class LevelConfig:
    """Size of one level, in maze cells."""

    width: int = DEFAULT_LEVEL_WIDTH
    height: int = DEFAULT_LEVEL_HEIGHT


DEFAULT_LEVELS: tuple[LevelConfig, ...] = tuple(
    LevelConfig() for _ in range(MIN_LVL_COUNT))


@dataclass(frozen=True)
class GameConfig:
    """Validated game settings: every value is safe to use."""

    highscore_filename: str = DEFAULT_HIGHSCORE_FILENAME
    levels: tuple[LevelConfig, ...] = DEFAULT_LEVELS
    lives: int = DEFAULT_LIVES
    pacgum: int = DEFAULT_PACGUM
    points_per_pacgum: int = DEFAULT_POINTS_PER_PACGUM
    points_per_super_pacgum: int = DEFAULT_POINTS_PER_SUPER_PACGUM
    points_per_ghost: int = DEFAULT_POINTS_PER_GHOST
    seed: int = DEFAULT_SEED
    level_max_time: int = DEFAULT_LEVEL_MAX_TIME

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "GameConfig":
        """Build a GameConfig from the raw config, fixing invalid values.

        Missing or invalid values are replaced by their default, values out
        of range are clamped, and unknown keys are ignored. A warning is
        logged for every value that was changed. Never raises.

        Args:
            data: the raw config, as returned by load_raw_config

        Returns:
            GameConfig: the validated config
        """
        highscore_filename = _read_file_name(
            data, "highscore_filename", DEFAULT_HIGHSCORE_FILENAME)
        levels = _read_levels(data)
        lives = _read_int(
            data, "lives", DEFAULT_LIVES, MIN_LIVES, MAX_LIVES)
        pacgum = _read_int(
            data, "pacgum", DEFAULT_PACGUM, MIN_PACGUM, MAX_PACGUM)
        points_per_pacgum = _read_int(
            data, "points_per_pacgum", DEFAULT_POINTS_PER_PACGUM,
            MIN_POINTS, MAX_POINTS)
        points_per_super_pacgum = _read_int(
            data, "points_per_super_pacgum", DEFAULT_POINTS_PER_SUPER_PACGUM,
            MIN_POINTS, MAX_POINTS)
        points_per_ghost = _read_int(
            data, "points_per_ghost", DEFAULT_POINTS_PER_GHOST,
            MIN_POINTS, MAX_POINTS)
        seed = _read_int(
            data, "seed", DEFAULT_SEED, MIN_SEED, MAX_SEED)
        level_max_time = _read_int(
            data, "level_max_time", DEFAULT_LEVEL_MAX_TIME,
            MIN_LEVEL_MAX_TIME, MAX_LEVEL_MAX_TIME)
        return cls(highscore_filename=highscore_filename,
                   levels=levels, lives=lives, pacgum=pacgum,
                   points_per_pacgum=points_per_pacgum,
                   points_per_super_pacgum=points_per_super_pacgum,
                   points_per_ghost=points_per_ghost, seed=seed,
                   level_max_time=level_max_time)


def _read_file_name(data: dict[str, Any], key: str, default: str) -> str:
    """Read the path of a JSON file and check its format, with a default.

    The path may contain directories, but must end with a 'name.json' file
    name (the case of the extension is ignored). Only the format is
    checked, not whether the file exists. A warning is logged each time
    the default is used.

    Args:
        data: the dict to read from
        key: the key to read
        default: the value used if the key is missing, or if its value is
            not a str, is blank, ends with '/' or is not a '.json' file

    Returns:
        str: the value without surrounding spaces, or the default
    """
    if key not in data:
        logger.warning(f"'{key}': missing key, "
                       f"switched to default value ({default})")
        return default
    value = data[key]
    if not isinstance(value, str):
        logger.warning(f"'{key}': {value!r} is not of type str, "
                       f"switched to default value ({default})")
        return default
    if not value.strip():
        logger.warning(f"'{key}': {value!r} is empty, "
                       f"switched to default value ({default})")
        return default
    stripped_value = value.strip()
    if stripped_value.endswith("/"):
        logger.warning(f"'{key}': {value!r} is a directory, "
                       f"switched to default value ({default})")
        return default
    file_name = pathlib.Path(stripped_value).name.lower()
    name = file_name.removesuffix(".json")
    if not file_name.endswith(".json") or not name:
        logger.warning(f"'{key}': {value!r} is not in the 'name.json' format, "
                       f"switched to default value ({default})")
        return default
    return stripped_value


def _read_int(data: dict[str, Any], key: str, default: int,
              minimum: int, maximum: int, label: str | None = None,
              warn_if_missing: bool = True) -> int:
    """Read an integer value, with a default and bounds.

    Booleans and floats are not accepted as integers.

    Args:
        data: the dict to read from
        key: the key to read
        default: the value used if the key is missing or not an int
        minimum: the smallest accepted value
        maximum: the largest accepted value
        label: the name shown in the warnings (defaults to key)
        warn_if_missing: whether a missing key logs a warning

    Returns:
        int: the value of the key, its default, or the nearest bound
    """
    name = label if label is not None else key
    if key not in data:
        if warn_if_missing:
            logger.warning(f"'{name}': missing key, "
                           f"switched to default value ({default})")
        return default
    value = data[key]
    if isinstance(value, bool) or not isinstance(value, int):
        logger.warning(f"'{name}': {value!r} is not an integer, "
                       f"switched to default value ({default})")
        return default
    if value < minimum:
        logger.warning(f"'{name}': {value} is below {minimum}, "
                       f"switched to minimum value ({minimum})")
        return minimum
    if value > maximum:
        logger.warning(f"'{name}': {value} is above {maximum}, "
                       f"switched to maximum value ({maximum})")
        return maximum
    return value


def _read_levels(data: dict[str, Any]) -> tuple[LevelConfig, ...]:
    """Read the list of levels, resolving each level's size.

    Each level takes its own width/height if valid, else
    default_width/default_height, else the built-in defaults. The list is
    completed with default levels up to MIN_LVL_COUNT.

    Args:
        data: the raw config

    Returns:
        tuple[LevelConfig, ...]: at least MIN_LVL_COUNT levels
    """
    dwidth = _read_int(data, "default_width", DEFAULT_LEVEL_WIDTH,
                       MIN_LEVEL_SIZE, MAX_LEVEL_SIZE, warn_if_missing=False)
    dheight = _read_int(data, "default_height", DEFAULT_LEVEL_HEIGHT,
                        MIN_LEVEL_SIZE, MAX_LEVEL_SIZE, warn_if_missing=False)
    key = "levels_config"
    value = data.get(key)
    if key not in data:
        logger.warning(f"'{key}': missing key")
        value = []
    elif not isinstance(value, list):
        logger.warning(f"'{key}': {value!r} is not a list of levels, "
                       "like [{\"width\": 15, \"height\": 11}]")
        value = []
    levels: list[LevelConfig] = []
    for i, level in enumerate(value, 1):
        if not isinstance(level, dict):
            logger.warning(f"'{key}[{i}]': {level!r} is not a level, "
                           "like {\"width\": 15, \"height\": 11}, "
                           f"switched to default size ({dwidth}x{dheight})")
            levels.append(LevelConfig(dwidth, dheight))
            continue
        width = _read_int(level, "width", dwidth,
                          MIN_LEVEL_SIZE, MAX_LEVEL_SIZE,
                          label=f"{key}[{i}].width",
                          warn_if_missing=False)
        height = _read_int(level, "height", dheight,
                           MIN_LEVEL_SIZE, MAX_LEVEL_SIZE,
                           label=f"{key}[{i}].height",
                           warn_if_missing=False)
        levels.append(LevelConfig(width, height))
    levels_count = len(levels)
    if levels_count < MIN_LVL_COUNT:
        missing = MIN_LVL_COUNT - levels_count
        levels.extend(LevelConfig(dwidth, dheight) for _ in range(missing))
        logger.warning(f"'{key}': {levels_count} levels out of "
                       f"{MIN_LVL_COUNT}, added {missing} levels of "
                       f"default size ({dwidth}x{dheight})")
    return tuple(levels)
