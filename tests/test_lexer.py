import unittest
from td.tokens import TokenType, Token

class TestTokens(unittest.TestCase):
    def test_token_creation(self):        
        tok_int = Token(TokenType.INTEGER, "42", 42, 1)
        self.assertEqual(tok_int.type, TokenType.INTEGER)
        self.assertEqual(tok_int.lexeme, "42")
        self.assertEqual(tok_int.literal, 42)
        self.assertEqual(tok_int.line, 1)

    def test_token_repr(self):
        tok_assign = Token(TokenType.ASSIGN, "<-", None, 5)
        self.assertEqual(repr(tok_assign), "Token(ASSIGN, '<-', None)")

if __name__ == '__main__':
    unittest.main()
