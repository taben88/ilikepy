import pytest
from ilikeike.tokenizer import TokenType, Token
from ilikeike.parser import parse
from ilikeike.parser import UnexpectedEOF, UnexpectedToken
from ilikeike.parser import Like, Not, Group, Conjunct, Disjunct

def test_empty():
	root = parse([])
	assert root is None

def test_eof():
	with pytest.raises(UnexpectedEOF):
		parse([Token(TokenType.LIKE, "test"), Token(TokenType.OR, "|")])

def test_unexp():
	with pytest.raises(UnexpectedToken):
		parse([Token(TokenType.LIKE, "a"), Token(TokenType.LIKE, "b")])

def test_like():
	root = parse([Token(TokenType.LIKE, "test")])
	assert isinstance(root, Like) and not root.children and root.like == "test"

def test_not_like():
	root = parse([Token(TokenType.NOT, "!"), Token(TokenType.LIKE, "test")])
	assert (
		isinstance(root, Not)
		and len(root.children) == 1
		and root.like == ""
	)
	chd = root.children[0]
	assert isinstance(chd, Like) and not chd.children and chd.like == "test"

def test_negneg():
	tokens = [Token(TokenType.NOT, "!"), Token(TokenType.NOT, "!"), Token(TokenType.LIKE, "test")]
	root = parse(tokens)
	assert isinstance(root, Like) and not root.children and root.like == "test"

def test_conj():
	tokens = [
		Token(TokenType.LIKE, "a"), 
		Token(TokenType.AND, "&"), 
		Token(TokenType.LIKE, "b"), 
		Token(TokenType.AND, "&"), 
		Token(TokenType.LIKE, "c")
		]
	root = parse(tokens)
	assert isinstance(root, Conjunct) and len(root.children) == 3

def test_disj():
	tokens = [
		Token(TokenType.LIKE, "a"), 
		Token(TokenType.OR, "|"), 
		Token(TokenType.LIKE, "b"), 
		Token(TokenType.OR, "|"), 
		Token(TokenType.LIKE, "c")
		]
	root = parse(tokens)
	assert isinstance(root, Disjunct) and len(root.children) == 3

def test_complex():
	tokens = [
		Token(TokenType.LIKE, "a"), 
		Token(TokenType.OR, "|"), 
		Token(TokenType.LIKE, "b"), 
		Token(TokenType.AND, "&"), 
		Token(TokenType.LIKE, "c")
		]
	root = parse(tokens)
	assert isinstance(root, Disjunct) and len(root.children) == 2
	left = root.children[0]
	assert isinstance(left, Like)
	right = root.children[1]
	assert isinstance(right, Conjunct)

def test_grouped():
	tokens = [
		Token(TokenType.OPEN, "("),
		Token(TokenType.LIKE, "a"), 
		Token(TokenType.OR, "|"), 
		Token(TokenType.LIKE, "b"),
		Token(TokenType.CLOSE, ")"), 
		Token(TokenType.AND, "&"), 
		Token(TokenType.LIKE, "c"),
		]
	root = parse(tokens)
	assert isinstance(root, Conjunct) and len(root.children) == 2
	left = root.children[0]
	assert isinstance(left, Group)
	right = root.children[1]
	assert isinstance(right, Like)