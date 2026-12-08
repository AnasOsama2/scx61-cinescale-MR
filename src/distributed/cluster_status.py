"""Check Spark master readiness and worker registration via its JSON endpoint."""

import argparse
import json
import socket
from urllib.request import urlopen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--master", action="store_true")
    mode.add_argument("--worker", action="store_true")
    args = parser.parse_args()

    with urlopen("http://node0:8080/json/", timeout=2) as response:
        status = json.load(response)
    if status["status"] != "ALIVE":
        raise SystemExit(f"Spark master status is {status['status']}")
    active_workers = sorted(worker["host"] for worker in status["workers"] if worker["state"] == "ALIVE")
    if args.worker and socket.gethostname() not in active_workers:
        raise SystemExit("This worker has not registered with the Spark master")
    if not (args.master or args.worker):
        if not {"node1", "node2"}.issubset(active_workers):
            raise SystemExit(f"Expected node1 and node2. Registered workers: {active_workers}")
        print(f"Spark master ALIVE. Registered workers: {', '.join(active_workers)}")


if __name__ == "__main__":
    main()
