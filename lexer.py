import re
from dataclasses import dataclass

@dataclass
class Token:
    kind: str
    value: str
    line: int

TOKEN_RE = re.compile(r"""
    (?P<SPACE>[ \t\r]+)
  | (?P<NEWLINE>\n)
  | (?P<COMMENT>//[^\n]*|/\*[\s\S]*?\*/)
  | (?P<NUMBER>\d+)
  | (?P<ID>[A-Za-z_][A-Za-z0-9_]*)
  | (?P<OP>==|!=|<=|>=|&&|\|\||[+\-*=/<>!?:;,()[\]{}])
  | (?P<BAD>.)
""", re.VERBOSE)

KEYWORDS = {"int", "if", "else", "while", "for", "return", "print"}

def tokenize(source):
    tokens = []
    line = 1
    for match in TOKEN_RE.finditer(source):
        kind, value = match.lastgroup, match.group()
        if kind == "NEWLINE":
            line += 1
        elif kind in ("SPACE", "COMMENT"):
            line += value.count("\n")
        elif kind == "BAD":
            raise SyntaxError(f"Line {line}: unexpected character {value!r}")
        else:
            if kind == "ID" and value in KEYWORDS:
                kind = value.upper()
            tokens.append(Token(kind, value, line))
            line += value.count("\n")
    tokens.append(Token("EOF", "", line))
    return tokens
