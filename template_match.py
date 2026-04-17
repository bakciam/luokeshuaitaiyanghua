import argparse
from pathlib import Path

import cv2


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Local template matching demo (legal CV practice)"
    )
    parser.add_argument("--screen", required=True, help="Path to source image")
    parser.add_argument("--template", required=True, help="Path to template image")
    parser.add_argument(
        "--threshold",
        type=float,
        default=0.85,
        help="Match score threshold (0.0-1.0), default: 0.85",
    )
    parser.add_argument(
        "--out",
        default="output/match_result.png",
        help="Output image path, default: output/match_result.png",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    screen_path = Path(args.screen)
    template_path = Path(args.template)
    out_path = Path(args.out)

    if not screen_path.exists():
        raise FileNotFoundError(f"Source image not found: {screen_path}")
    if not template_path.exists():
        raise FileNotFoundError(f"Template image not found: {template_path}")

    source = cv2.imread(str(screen_path), cv2.IMREAD_COLOR)
    template = cv2.imread(str(template_path), cv2.IMREAD_COLOR)

    if source is None:
        raise ValueError(f"Failed to read source image: {screen_path}")
    if template is None:
        raise ValueError(f"Failed to read template image: {template_path}")

    h, w = template.shape[:2]

    result = cv2.matchTemplate(source, template, cv2.TM_CCOEFF_NORMED)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

    print(f"best_score={max_val:.4f}")
    print(f"best_location=(x={max_loc[0]}, y={max_loc[1]})")

    draw = source.copy()

    if max_val >= args.threshold:
        top_left = max_loc
        bottom_right = (top_left[0] + w, top_left[1] + h)
        cv2.rectangle(draw, top_left, bottom_right, (0, 255, 0), 2)
        cv2.putText(
            draw,
            f"match {max_val:.3f}",
            (top_left[0], max(20, top_left[1] - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2,
        )
        print("status=matched")
    else:
        cv2.putText(
            draw,
            f"no match ({max_val:.3f} < {args.threshold:.3f})",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2,
        )
        print("status=no_match")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    ok = cv2.imwrite(str(out_path), draw)
    if not ok:
        raise RuntimeError(f"Failed to write output image: {out_path}")

    print(f"output={out_path.resolve()}")


if __name__ == "__main__":
    main()
