import argparse
from pathlib import Path

from .backtest import BacktestEngine, to_json


def main() -> None:
    parser = argparse.ArgumentParser(description="Polymarket Network Digital Twin")
    sub = parser.add_subparsers(dest="cmd", required=True)

    run_p = sub.add_parser("run")
    run_p.add_argument("--steps", type=int, default=2000)
    run_p.add_argument("--seed", type=int, default=7)
    run_p.add_argument("--out", type=Path, default=None)

    args = parser.parse_args()
    if args.cmd == "run":
        engine = BacktestEngine(seed=args.seed)
        summary = engine.run(steps=args.steps)
        payload = to_json(summary)
        if args.out:
            args.out.write_text(payload + "\n", encoding="utf-8")
        print(payload)


if __name__ == "__main__":
    main()
