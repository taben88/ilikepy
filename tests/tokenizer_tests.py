import pytest
from ilikeike.tokenizer import tokenize, TokenIncomplete, UnexpectedSymbol, TokenType, Token

def test_empty():
	tokens = tokenize("")
	assert not tokens

def test_ws():
	tokens = tokenize(" \t")
	assert not tokens

class TestIncomplete:
	def test_single_quote(self):
		with pytest.raises(TokenIncomplete):
			tokenize('/')

	def test_incomp_text(self):
		with pytest.raises(TokenIncomplete):
			tokenize('/test')

def test_unexpected():
	with pytest.raises(UnexpectedSymbol):
		tokenize("test")

def test_symbols():
	tokens = tokenize("!&|()")
	expected = [
		Token(TokenType.NOT, "!"),
		Token(TokenType.AND, "&"),
		Token(TokenType.OR, "|"),
		Token(TokenType.OPEN, "("),
		Token(TokenType.CLOSE, ")"),
	]
	assert tokens == expected

def test_text():
	tokens = tokenize('/!&|()abc / ')
	expected = [Token(TokenType.LIKE, '!&|()abc ')]
	assert tokens == expected

def test_escaped():
	tokens = tokenize('/\\\\//')
	expected = [Token(TokenType.LIKE, '\\/')]
	assert tokens == expected

