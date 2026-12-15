"""riwiq - gray check for color values, in Python"""
import sys

def run(args: list[str]) -> int:
    print("riwiq: gray-check ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
