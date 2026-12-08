# Ratings data

The offline run uses the synthetic [sample](sample/README.md). For real ratings, download the GroupLens release from the project root using `bash data/download.sh 100k` (or `python data/download.py 100k` in PowerShell). Use the dataset key and ratings path below with `src/serial/train.py`.

| Key | Official release | Ratings | Archive size | Ratings path |
| --- | --- | ---: | ---: | --- |
| `100k` | [MovieLens 100K](https://grouplens.org/datasets/movielens/100k/) | 100,000 | 5 MB | `data/raw/100k/u.data` |
| `1m` | [MovieLens 1M](https://grouplens.org/datasets/movielens/1m/) | 1,000,209 | 6 MB | `data/raw/1m/ratings.dat` |
| `10m` | [MovieLens 10M](https://grouplens.org/datasets/movielens/10m/) | 10,000,054 | 63 MB | `data/raw/10m/ratings.dat` |
| `25m` | [MovieLens 25M](https://grouplens.org/datasets/movielens/25m/) | 25,000,095 | 250 MB | `data/raw/25m/ratings.csv` |

See each release README for its usage license. Keep downloaded files under the ignored `data/raw/` directory. The 100K, 1M, and 10M research licenses require attribution, restrict redistribution, and require permission for commercial use. Cite [Harper and Konstan (2015)](https://doi.org/10.1145/2827872) when reporting results.
