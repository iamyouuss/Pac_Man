from pacman.maze.adapter import MazeAdapter


def main() -> None:
    with open("config.json") as f:
        _ = f.read()
    maze_adapter = MazeAdapter()
    maze_adapter.generate()


if __name__ == "__main__":
    main()
