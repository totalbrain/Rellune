"""PyInstaller entry point for the Rellune command-line application."""

from rellune_importer.cli import main


if __name__ == "__main__":
    raise SystemExit(main())
