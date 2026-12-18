"""Give a winning move from a heap under either allowed-removal rule."""
import argparse

from check import winning

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("heap", type=int)
    parser.add_argument("label", choices=["lower", "complement"])
    args = parser.parse_args()
    if args.heap < 0:
        parser.error("heap must be nonnegative")
    move = winning(args.heap, int(args.label == "complement"))
    if move is None:
        print("Losing position for the player to move.")
    else:
        n, side = move
        print("Remove", args.heap - n, "and leave", n, "with",
              "complement" if side else "lower", "as the next rule.")
