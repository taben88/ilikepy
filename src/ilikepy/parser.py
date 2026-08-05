from typing import Any, TYPE_CHECKING
from abc import ABC, abstractmethod
from ilikepy import Token, TokenType

if TYPE_CHECKING:
    from ilikepy import Visitor


class UnexpectedToken(Exception):
    ...

class UnexpectedEOF(Exception):
    ...

class Term(ABC):
    def __init__(self, children: "list[Term]", like: str = "") -> None:
        self.children: "list[Term]" = children
        self.like: str = like

    @abstractmethod
    def visit(self, visitor: "Visitor") -> Any:
        ...

class Like(Term):
    def visit(self, visitor: "Visitor") -> Any:
        return visitor.visit_like(self)

class Not(Term):
    def visit(self, visitor: "Visitor") -> Any:
        return visitor.visit_not(self)

class Group(Term):
    def visit(self, visitor: "Visitor") -> Any:
        return visitor.visit_group(self)

class Conjunct(Term):
    def visit(self, visitor: "Visitor") -> Any:
        return visitor.visit_conjunct(self)

class Disjunct(Term):
    def visit(self, visitor: "Visitor") -> Any:
        return visitor.visit_disjunct(self)

def _head(tokens: list[Token]) -> Token|None:
    return tokens[0] if tokens else None

def _consume(ttypes: list[TokenType], tokens: list[Token]) -> Token:
    try:
        token: Token = tokens.pop(0)
    except IndexError:
        raise UnexpectedEOF(ttypes)
    if token.type in ttypes:
        return token 
    raise UnexpectedToken(token)

def _parse_term(tokens: list[Token]) -> Term:
    neg: bool = False
    h: Token|None
    while (h := _head(tokens)) and h.type is TokenType.NOT:
        _consume([TokenType.NOT], tokens)
        neg = not neg
    token: Token = _consume([TokenType.OPEN, TokenType.LIKE], tokens)
    term: Term
    match (token.type):
        case TokenType.OPEN:
            term = Group([parse(tokens)], "")
            _consume([TokenType.CLOSE], tokens)
        case TokenType.LIKE:
            term = Like(like=token.content, children=[])
    if neg:
        term = Not([term])
    return term

def _parse_conj(tokens: list[Token]) -> Term:
    term: Term = _parse_term(tokens)
    if (h := _head(tokens)) and h.type is TokenType.AND:
        conj: Conjunct = Conjunct([term])
        while (h := _head(tokens)) and h.type is TokenType.AND:
            _consume([TokenType.AND], tokens)
            conj.children.append(_parse_term(tokens))
        return conj
    else:
        return term

def _parse_disj(tokens: list[Token]) -> Term:
    conj: Term = _parse_conj(tokens)
    h: Token|None = _head(tokens)
    if h and h.type is TokenType.OR:
        disj: Disjunct = Disjunct([conj])
        while (h := _head(tokens)) and h.type is TokenType.OR:
            _consume([TokenType.OR], tokens)
            disj.children.append(_parse_conj(tokens))
        return disj
    elif h and h.type is not TokenType.CLOSE:
        raise UnexpectedToken(h)
    else:
        return conj

def parse(tokens: list[Token]):
    if tokens:
        return _parse_disj(tokens)
    else:
        return None