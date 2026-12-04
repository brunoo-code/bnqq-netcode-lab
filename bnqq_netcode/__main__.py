import argparse
import json
import random
from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    ticks: int = 120
    tick_rate: int = 128
    jitter_ms: float = 2.0
    loss_percent: float = 0.0
    interpolation_ms: float = 100.0
    seed: int = 7

def simulate(config: Config) -> dict:
    rng = random.Random(config.seed)
    tick_ms = 1000.0 / config.tick_rate
    delivered = late = 0
    ages = []
    for tick in range(config.ticks):
        send_time = tick * tick_ms
        if rng.random() * 100 < config.loss_percent:
            continue
        delay = max(0.0, rng.gauss(config.jitter_ms, max(config.jitter_ms / 2, 0.1)))
        arrival = send_time + delay
        render_time = send_time + config.interpolation_ms
        delivered += 1
        late += int(arrival > render_time)
        ages.append(render_time - arrival)
    return {
        "ticks": config.ticks,
        "tick_rate": config.tick_rate,
        "delivered": delivered,
        "loss_percent": config.loss_percent,
        "late_snapshots": late,
        "average_render_age_ms": round(sum(ages) / len(ages), 3) if ages else None,
        "seed": config.seed,
    }

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ticks", type=int, default=120)
    parser.add_argument("--tick-rate", type=int, default=128)
    parser.add_argument("--jitter-ms", type=float, default=2.0)
    parser.add_argument("--loss-percent", type=float, default=0.0)
    parser.add_argument("--interpolation-ms", type=float, default=100.0)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    if args.ticks <= 0 or args.tick_rate <= 0 or args.jitter_ms < 0 or not 0 <= args.loss_percent <= 100:
        parser.error("ticks and tick-rate must be positive, jitter non-negative and loss between 0 and 100")
    print(json.dumps(simulate(Config(**vars(args))), indent=2))

if __name__ == "__main__":
    main()
