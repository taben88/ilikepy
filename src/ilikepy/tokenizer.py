from enum import StrEnum
from typing import NamedTuple

class TokenIncomplete(Exception):
    ...

class UnexpectedSymbol(Exception):
    ...

class TokenType(StrEnum):
    NOT = "NOT"
    AND = "AND"
    OR = "OR"
    OPEN = "("
    CLOSE = ")"
    LIKE = "LIKE"

SYM2TYPE: dict[str, TokenType] = {
    "!" : TokenType.NOT,
    "&" : TokenType.AND,
    "|" : TokenType.OR,
    "(" : TokenType.OPEN,
    ")" : TokenType.CLOSE,
}

DELIM: str = "/"

class Token(NamedTuple):
    type: TokenType
    content: str

def _tokenize_in(like: str, idx: int, length: int, tokens: list[Token]):
    content: str = ""
    while idx < length:
        this: str = like[idx]
        next_: str = like[idx+1] if idx+1 < length else ""
        if this == DELIM:
            token: Token = Token(TokenType.LIKE, content)
            tokens.append(token)
            idx += 1
            return idx
        elif this == "\\" and next_ == DELIM:
            content += next_
            idx += 2
        else:
            content += this
            idx += 1
    raise TokenIncomplete(content, idx)

def _handle_ws(like: str, idx: int, length: int, tokens: list[Token]) -> int:
    while idx < length and like[idx] in " \t":
        idx += 1
    return idx

def _tokenize_out(like: str, idx: int, length: int, tokens: list[Token]) -> int:
    while idx < length:
        this: str = like[idx]
        next_: str = like[idx+1] if idx+1 < length else ""
        if this in " \t":
            idx = _handle_ws(like, idx, length, tokens)
        elif this in SYM2TYPE:
            token: Token = Token(SYM2TYPE[this], this)
            tokens.append(token)
            idx += 1            
        elif this == DELIM:
            idx += 1
            break
        else:
            raise UnexpectedSymbol(this, idx)
    return idx

def tokenize(like: str) -> list[Token]:
    idx: int = 0
    length: int = len(like)
    tokens: list[Token] = []
    in_like: bool = False
    while idx < length:
        if in_like:                
            idx = _tokenize_in(like, idx, length, tokens)
        else:
            idx = _tokenize_out(like, idx, length, tokens)
        in_like = not in_like
    if in_like and like[-1] == DELIM:
        raise TokenIncomplete(DELIM)
    return tokens
