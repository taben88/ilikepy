from enum import StrEnum
from typing import NamedTuple, Sequence
from ilikeike.tokenizer import Token, TokenType

class UnexpectedToken(Exception):
    ...

class Node(NamedTuple):
    children: "Sequence[Node]"
    like: str = ""    

class Like(Node):
    ...

class Term(Node):
    ...

class Not(Node):
    ...
    
class Conjunct(Node):
    ...

class Disjunct(Node):
    ...

def head(tokens: list[Token]) -> Token|None:
    return tokens[0] if tokens else None

def consume(ttypes: list[TokenType], tokens: list[Token]) -> Token:
    token = tokens.pop(0)
    if token.type in ttypes:
        return token 
    raise UnexpectedToken

def term(tokens: list[Token]) -> Term:
    neg = False
    while (h := head(tokens)) and h.type is TokenType.NOT:
        consume([TokenType.NOT], tokens)
        neg = not neg
    token = consume([TokenType.OPEN, TokenType.LIKE], tokens)
    child_node: Node
    match (token.type):
        case TokenType.OPEN:
            child_node = disj(tokens)
            consume([TokenType.CLOSE], tokens)
        case TokenType.LIKE:
            child_node = Like(like=token.content, children=[])
    if neg:
        child_node = Not([child_node])
    return Term([child_node])

def conj(tokens: list[Token]):
    children = []
    children.append(term(tokens))
    while (h := head(tokens)) and h.type is TokenType.AND:
        consume([TokenType.AND], tokens)
        right = term(tokens)
        children.append(right)
    return Conjunct(children)

def disj(tokens: list[Token]):
    children = []
    children.append(conj(tokens))
    while (h := head(tokens)) and h.type is TokenType.OR:
        consume([TokenType.OR], tokens)
        right = conj(tokens)
        children.append(right)
    return Disjunct(children)

def parse(tokens: list[Token]):
    root = disj(tokens)
    return root
