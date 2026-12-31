class PacmanError(Exception):
    "Base class for all errors of the pacman game"


class ConfigError(PacmanError):
    "Raised when a wrong config is found"


class MazeGenerationError(PacmanError):
    "Raised when the maze generation fails"
