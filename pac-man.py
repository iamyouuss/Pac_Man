import logging
import os
import sys

from pacman import load_raw_config, GameConfig
from pacman import PacmanError, ConfigError

logger = logging.getLogger(__name__)


def main() -> None:
    debug = os.environ.get("DEMO_DEBUG") == "1"
    logging.basicConfig(
        level=logging.DEBUG if debug else logging.WARNING,
        format="%(levelname)s: %(message)s")
    try:
        argc = len(sys.argv)
        if argc != 2:
            raise ConfigError(
                f"Number of arguments needed: 1\nFound: {argc - 1}\n"
                f"Usage: 'python3 pac-man.py <config.json>'")
        data = load_raw_config(sys.argv[1])
        _ = GameConfig.from_dict(data)
    except PacmanError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("Interrupted", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        logger.debug("Full traceback:", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
