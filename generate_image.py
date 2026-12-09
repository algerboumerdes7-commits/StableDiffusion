import argparse
from pathlib import Path
import app

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--negative", default="")
    parser.add_argument("--steps", type=int, default=15)
    parser.add_argument("--guidance", type=float, default=7.5)
    parser.add_argument("--seed", type=int, default=-1)
    parser.add_argument("--output", default="generated.png")
    args = parser.parse_args()

    image, status = app.generate(
        args.prompt, args.negative, args.steps,
        args.guidance, args.seed
    )
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    image.save(args.output)
    print(status)
    print(f"IMAGE_PATH={args.output}")

if __name__ == "__main__":
    main()
