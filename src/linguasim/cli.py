"""The linguasim command: the similarity of two languages."""

import argparse
import sys
from pathlib import Path

from . import (
    DEFAULT_METHOD,
    METHODS,
    PhoibleError,
    WordListError,
    inventory,
    inventory_ids,
    read_word_list,
    set_similarity,
    word_list_similarity,
)

DECIMALS = 4  # digits printed after the decimal point
_EXIT_BAD_INPUT = 2  # the exit status argparse also uses for usage errors


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="linguasim", description="Print the similarity of two languages, from 0 to 1."
    )
    commands = parser.add_subparsers(dest="command", required=True)

    phonology = commands.add_parser(
        "phonology",
        help="similarity of two PHOIBLE phoneme inventories",
        epilog="example: linguasim phonology fra spa",
    )
    for name in ("a", "b"):
        phonology.add_argument(
            name,
            help="an ISO 639-3 code (its lowest PHOIBLE inventory ID is used) or an inventory ID",
        )
    phonology.add_argument(
        "-m", "--method", choices=METHODS, default=DEFAULT_METHOD, help="set similarity measure"
    )

    lexicon = commands.add_parser(
        "lexicon",
        help="similarity of two word lists by normalised edit distance",
        epilog="example: linguasim lexicon french.tsv spanish.tsv",
    )
    for name in ("a", "b"):
        lexicon.add_argument(name, type=Path, help="word list file: concept<TAB>word per line")
    return parser


def _inventory(language: str) -> frozenset[str]:
    if language.isdigit():
        return inventory(int(language))
    ids = inventory_ids(language)
    if len(ids) > 1:
        others = ", ".join(map(str, ids[1:]))
        print(f"{language}: using inventory {ids[0]} (also: {others})", file=sys.stderr)
    return inventory(ids[0])


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        if args.command == "phonology":
            score = set_similarity(_inventory(args.a), _inventory(args.b), args.method)
        else:
            score = word_list_similarity(read_word_list(args.a), read_word_list(args.b))
    except (PhoibleError, WordListError, OSError) as error:
        print(f"linguasim: {error}", file=sys.stderr)
        return _EXIT_BAD_INPUT
    print(f"{score:.{DECIMALS}f}")
    return 0
