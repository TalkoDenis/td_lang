import unittest
from td.tokens import TokenType, Token

from td.lexer import Lexer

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
        
    def test_next_token_basic_operators(self):
        source_code = "<- + - * / == != > < ; : , . ( ) { } [ ]"
        
        expected_tokens = [
            Token(TokenType.ASSIGN, "<-", None, 1),
            Token(TokenType.PLUS, "+", None, 1),
            Token(TokenType.MINUS, "-", None, 1),
            Token(TokenType.MUL, "*", None, 1),
            Token(TokenType.DIV, "/", None, 1),
            Token(TokenType.EQ, "==", None, 1),
            Token(TokenType.NOT_EQ, "!=", None, 1),
            Token(TokenType.GREATER, ">", None, 1),
            Token(TokenType.LESS, "<", None, 1),
            Token(TokenType.SEMICOLON, ";", None, 1),
            Token(TokenType.COLON, ":", None, 1),
            Token(TokenType.COMMA, ",", None, 1),
            Token(TokenType.DOT, ".", None, 1),
            Token(TokenType.LPAREN, "(", None, 1),
            Token(TokenType.RPAREN, ")", None, 1),
            Token(TokenType.LBRACE, "{", None, 1),
            Token(TokenType.RBRACE, "}", None, 1),
            Token(TokenType.LBRACKET, "[", None, 1),
            Token(TokenType.RBRACKET, "]", None, 1),
            Token(TokenType.EOF, "", None, 1)
        ]
        
        lexer = Lexer(source_code)
        
        for expected in expected_tokens:
            token = lexer.next_token()
            self.assertEqual(token.type, expected.type, f"Ожидался тип {expected.type}, получен {token.type}")
            self.assertEqual(token.lexeme, expected.lexeme, f"Ожидалась лексема '{expected.lexeme}', получена '{token.lexeme}'")

if __name__ == '__main__':
    unittest.main()
