from pathlib import Path
from src.lexer.lexer import Lexer


ROOT = Path(__file__).resolve().parents[0]
Char = str # type alias to explicitly imply a one character string

def char_stream(path: Path):
    """
    Generator to read the input stream of characters for a singular HTML file
    :param path:
    :return:
    """
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            for ch in line:
                yield ch

def main():
    fp: Path = ROOT / "data" / "index.html"

    ch_list: list[Char] = []
    for ch in char_stream(fp):
        ch_list.append(ch)

    lex: Lexer = Lexer(ch_list)
    lex.process()


if __name__ == "__main__":
    main()
