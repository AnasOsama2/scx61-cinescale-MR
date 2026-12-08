# CineScale

CineScale measures how MovieLens ALS training time changes with data size and asks when a Spark cluster first beats Spark on one machine.

## Team

SCx61 Distributed Computing, BFCAI Benha University, Fall 2026. [Team and contributions](CONTRIBUTIONS.md)

## The problem

A recommendation service learns user preferences from sparse ratings and uses them to rank unseen movies. As ratings grow, a training job may take too long for a single machine. We will time the same Spark MLlib ALS workload on MovieLens 100K, 1M, and 10M in local and cluster modes. MovieLens 25M is a stretch run if resources allow.

## Architecture

The [Week 1 network layout](docs/checkpoint.md) uses one Docker bridge and three nodes. `node0` hosts the Spark standalone master. `node1` and `node2` each register one worker. The checkpoint also includes a separate one-process NumPy baseline that runs on `node0` or directly on the host.

ALS holds the movie factors fixed while updating the user factors, then holds the user factors fixed while updating the movie factors. All user solves within the first half-step are independent. The same is true of the movie solves within the second half-step. Spark distributes these solves in blocks. The serial program performs the solves sequentially. [Spark MLlib ALS guide](https://spark.apache.org/docs/3.5.6/ml-collaborative-filtering.html)

## Quick start

Start Docker Desktop or Docker Engine, then run these commands from the repo root. The first build downloads the pinned Spark image and Python dependencies. Subsequent runs can use the bundled sample offline.

On Bash, `bash run.sh checkpoint` starts the cluster, confirms both worker registrations, and runs the serial baseline on the bundled sample.

```text
docker compose up -d --build --wait --wait-timeout 120
docker compose ps
docker compose exec -T node0 python3 src/distributed/cluster_status.py
docker compose exec -T node0 python3 src/serial/train.py
```

Open the [Spark master UI](http://localhost:18080) to see both workers. The serial command prints fit time, held-out RMSE, scored test count, and five recommended movie IDs. Bash users can run the same steps with `bash run.sh up`, `bash run.sh status`, and `bash run.sh`. To run on MovieLens 100K, use the commands below. On Bash, `bash data/download.sh 100k` also downloads the data.

```text
python data/download.py 100k
docker compose exec -T node0 python3 src/serial/train.py --dataset 100k --ratings data/raw/100k/u.data
docker compose down
```

To run only the serial demo on the host, use Python 3.10–3.13 with `python -m pip install -r requirements.txt` and `python src/serial/train.py`.

## Checkpoint results

The baseline scored 107 held-out synthetic ratings at **1.2169 RMSE** and 19,964 held-out MovieLens 100K ratings at **0.9202 RMSE**. Both runs returned five recommendations for user 1. See [checkpoint evidence](docs/checkpoint.md) for the timings and measurement scope.

## What broke and how we fixed it

The first Compose setup sent three builds to the same image tag at once. We moved the build to `node0` and reused its image for both workers. [Failure log](docs/FAILURE_LOG.md)

## Our extension

**Cached versus uncached training input for repeated fits.** On one fixed Spark cluster, run three ALS fits on the same prepared ratings DataFrame with identical partitions, seed, and model settings. Compare `MEMORY_AND_DISK` persistence of that input against an uncached input. Record cache materialization, per-fit time, and total batch time, including the cache setup cost. Keep MLlib's internal ALS storage settings fixed in both runs. Run this experiment first at 1M, then at 10M if resources allow.

## Limitations and next steps

This Compose cluster runs on one physical host and shares its CPU, RAM, and storage. The final crossover applies to the tested setup. For the main comparison, use the same Spark MLlib ALS job in local and cluster modes. Use the NumPy run as the course baseline and correctness reference. The distributed ALS job, correctness check, and scaling benchmarks belong to the next milestones.

## Tech stack

Apache Spark and PySpark 3.5.6, Java 17, Docker Compose v2, NumPy 2.2.6, and threadpoolctl 3.6.0. See [dataset details](data/README.md) for formats and licenses.

## Acknowledgements

SCx61 course staff and the Week 1 cluster lab, BFCAI Benha University. MovieLens ratings are provided by [GroupLens Research](https://grouplens.org/datasets/movielens/).

- Zhou et al. (2008), [Large-Scale Parallel Collaborative Filtering for the Netflix Prize](https://doi.org/10.1007/978-3-540-68880-8_32).
- Harper and Konstan (2015), [The MovieLens Datasets: History and Context](https://doi.org/10.1145/2827872).
