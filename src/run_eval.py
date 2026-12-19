"""Entry point for the CortexBench evaluation harness."""

import argparse


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/base.yaml")
    return parser.parse_args()


def main():
    args = parse_args()
    print(f"Running CortexBench evaluation with {args.config}")


if __name__ == "__main__":
    main()
