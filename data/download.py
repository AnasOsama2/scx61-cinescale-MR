"""Download MovieLens ratings from GroupLens without adding them to Git."""

import argparse
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from zipfile import ZipFile


DATASETS = {
    "100k": ("ml-100k", "ml-100k/u.data"),
    "1m": ("ml-1m", "ml-1m/ratings.dat"),
    "10m": ("ml-10m", "ml-10M100K/ratings.dat"),
    "25m": ("ml-25m", "ml-25m/ratings.csv"),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", choices=DATASETS, nargs="?", default="100k")
    args = parser.parse_args()
    archive_name, ratings_member = DATASETS[args.dataset]
    root = Path(__file__).resolve().parent.parent
    dest = root / "data" / "raw" / args.dataset / Path(ratings_member).name
    if not dest.is_file():
        dest.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=dest.parent) as scratch:
            archive = Path(scratch) / "download.zip"
            ratings = Path(scratch) / dest.name
            url = f"https://files.grouplens.org/datasets/movielens/{archive_name}.zip"
            with urlopen(url, timeout=60) as source, archive.open("wb") as target:
                shutil.copyfileobj(source, target)
            with ZipFile(archive) as data, data.open(ratings_member) as source, ratings.open("wb") as target:
                shutil.copyfileobj(source, target)
            ratings.replace(dest)
    print(dest.relative_to(root).as_posix())


if __name__ == "__main__":
    main()
