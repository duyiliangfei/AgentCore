"""把源目录（A）下的所有文件和文件夹复制到目标目录（B）。"""

import argparse
import shutil
from pathlib import Path


def copy_directory(source: Path, destination: Path) -> None:
    if not source.is_dir():
        raise ValueError(f"源目录不存在或不是文件夹: {source}")

    destination.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, destination, dirs_exist_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="复制 A 目录内容到 B 目录")
    parser.add_argument("source", nargs="?", default="A", help="源目录，默认 A")
    parser.add_argument("destination", nargs="?", default="B", help="目标目录，默认 B")
    args = parser.parse_args()

    copy_directory(Path(args.source), Path(args.destination))
    print(f"复制完成: {args.source} -> {args.destination}")


if __name__ == "__main__":
    main()
