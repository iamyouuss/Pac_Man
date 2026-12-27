from mazegenerator import MazeGenerator


def main() -> None:
    mazegen = MazeGenerator(seed=42)
    print(mazegen.maze)


if __name__ == "__main__":
    main()
