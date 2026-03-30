import argparse
import shutil
from pathlib import Path


def copy_files(source: Path, destination: Path):
    try:
        for item in source.iterdir():
            if item.is_dir():
                copy_files(item, destination)
            elif item.is_file():
                ext = item.suffix[1:] if item.suffix else "no_extension"
                target_dir = destination / ext
                target_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, target_dir / item.name)
    except Exception as e:
        print(f"Помилка при обробці {source}: {e}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source")
    parser.add_argument("destination", nargs="?", default="dist")
    args = parser.parse_args()

    source = Path(args.source)
    destination = Path(args.destination)

    if not source.exists() or not source.is_dir():
        print("Вихідна директорія не існує або це не папка")
        return

    destination.mkdir(parents=True, exist_ok=True)
    copy_files(source, destination)
    print("Готово")


if __name__ == "__main__":
    main()