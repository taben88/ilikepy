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
    #STARTS = ">"
    #ENDS = "<"

SYM2TYPE: dict[str, TokenType] = {
    "!" : TokenType.NOT,
    "&" : TokenType.AND,
    "|" : TokenType.OR,
    "(" : TokenType.OPEN,
    ")" : TokenType.CLOSE,
    #">" : TokenType.STARTS,
    #"<" : TokenType.ENDS
}

class Token(NamedTuple):
    type: TokenType
    content: str

def tokenize_in(like: str, idx: int, length: int, tokens: list[Token]):
    content: str = ""
    while idx < length:
        this: str = like[idx]
        next_: str = like[idx+1] if idx+1 < length else ""
        if this == '"':
            token: Token = Token(TokenType.LIKE, content)
            tokens.append(token)
            idx += 1
            return idx
        elif this == "\\" and next_ in '*_"\\':
            content += next_
            idx += 2
        else:
            if this in "%_":
                content += "\\"
            content += this
            idx += 1
    raise TokenIncomplete(content)

def handle_ws(like: str, idx: int, length: int, tokens: list[Token]) -> int:
    while idx < length and like[idx] in " \t":
        idx += 1
    return idx

def tokenize_out(like: str, idx: int, length: int, tokens: list[Token]) -> int:
    while idx < length:
        this: str = like[idx]
        next_: str = like[idx+1] if idx+1 < length else ""
        if this in " \t":
            idx = handle_ws(like, idx, length, tokens)
        elif this in SYM2TYPE:
            token: Token = Token(SYM2TYPE[this], this)
            tokens.append(token)
            idx += 1            
        elif this == '"':
            idx += 1
            break
        else:
            raise UnexpectedSymbol(this)
    return idx

def tokenize(like: str) -> list[Token]:
    idx: int = 0
    length: int = len(like)
    tokens: list[Token] = []
    in_like: bool = False
    while idx < length:
        if in_like:                
            idx = tokenize_in(like, idx, length, tokens)
        else:
            idx = tokenize_out(like, idx, length, tokens)
        in_like = not in_like
    return tokens
