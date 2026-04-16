from typing import List
import argparse
import sys
import pefile

def main(argv: List[str]) -> None:
    parser = argparse.ArgumentParser(
        description="A CLI utility to parse PE file."
    )
    parser.add_argument(
        "-f",
        "--file",
        type=str,
        help="Path to PE file."
    )

    args = parser.parse_args(argv[1:])
    if args.file:
        pe = pefile.PE(args.file)
        print (pe)

if __name__ == "__main__":
    main(sys.argv)