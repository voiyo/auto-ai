"""auto-ai CLI entry point.

Usage:
    python main.py summarize "some long text"
    python main.py classify "some text"
"""
import sys

from auto_ai import Pipeline


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    command, text = sys.argv[1], " ".join(sys.argv[2:])
    pipe = Pipeline()
    pipe.add_step(command)
    print(pipe.run(text))


if __name__ == "__main__":
    main()
