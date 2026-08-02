from typing import NamedTuple
from ilikeike.tokenizer import Token, TokenType

class UnexpectedToken(Exception):
    ...

class UnexpectedEOF(Exception):
    ...

class Term(NamedTuple):
    children: "list[Term]"
    like: str = ""

class Like(Term):
    ...

class Not(Term):
    ...
    
class Conjunct(Term):
    ...

class Disjunct(Term):
    ...

def head(tokens: list[Token]) -> Token|None:
    return tokens[0] if tokens else None

def consume(ttypes: list[TokenType], tokens: list[Token]) -> Token:
    try:
        token: Token = tokens.pop(0)
    except IndexError:
        raise UnexpectedEOF
    if token.type in ttypes:
        return token 
    raise UnexpectedToken(token)

def parse_term(tokens: list[Token]) -> Term:
    neg: bool = False
    h: Token|None
    while (h := head(tokens)) and h.type is TokenType.NOT:
        consume([TokenType.NOT], tokens)
        neg = not neg
    token: Token = consume([TokenType.OPEN, TokenType.LIKE], tokens)
    term: Term
    match (token.type):
        case TokenType.OPEN:
            term = parse(tokens)
            consume([TokenType.CLOSE], tokens)
        case TokenType.LIKE:
            term = Like(like=token.content, children=[])
    if neg:
        term = Not([term])
    return term

def parse_conj(tokens: list[Token]) -> Term:
    term: Term = parse_term(tokens)
    if (h := head(tokens)) and h.type is TokenType.AND:
        conj: Conjunct = Conjunct([term])
        while (h := head(tokens)) and h.type is TokenType.AND:
            consume([TokenType.AND], tokens)
            conj.children.append(parse_term(tokens))
        return conj
    else:
        return term

def parse_disj(tokens: list[Token]) -> Term:
    conj: Term = parse_conj(tokens)
    h: Token|None = head(tokens)
    if h and h.type is TokenType.OR:
        disj: Disjunct = Disjunct([conj])
        while (h := head(tokens)) and h.type is TokenType.OR:
            consume([TokenType.OR], tokens)
            disj.children.append(parse_conj(tokens))
        return disj
    elif h:
        raise UnexpectedToken(h)
    else:
        return conj

def parse(tokens: list[Token]):
    if tokens:
        return parse_disj(tokens)
    else:
        return None