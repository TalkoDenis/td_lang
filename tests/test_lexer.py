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


    def test_identifiers_and_keywords(self):
        source_code = """
        age: Int <- 25;
        price: Float <- 10.5;
        function is_valid() {
            return true;
        }
        null_val: Float <- null;
        if (age > 18) {
            # Этот комментарий должен быть проигнорирован лексером
            my_var <- false;
        }
        """
        
        expected_tokens = [
            Token(TokenType.IDENTIFIER, "age", None, 2),
            Token(TokenType.COLON, ":", None, 2),
            Token(TokenType.TYPE_INT, "Int", None, 2),
            Token(TokenType.ASSIGN, "<-", None, 2),
            Token(TokenType.INTEGER, "25", 25, 2),
            Token(TokenType.SEMICOLON, ";", None, 2),
            
            Token(TokenType.IDENTIFIER, "price", None, 3),
            Token(TokenType.COLON, ":", None, 3),
            Token(TokenType.TYPE_FLOAT, "Float", None, 3),
            Token(TokenType.ASSIGN, "<-", None, 3),
            Token(TokenType.FLOAT, "10.5", 10.5, 3),
            Token(TokenType.SEMICOLON, ";", None, 3),
            
            Token(TokenType.FUNCTION, "function", None, 4),
            Token(TokenType.IDENTIFIER, "is_valid", None, 4),
            Token(TokenType.LPAREN, "(", None, 4),
            Token(TokenType.RPAREN, ")", None, 4),
            Token(TokenType.LBRACE, "{", None, 4),
            
            Token(TokenType.RETURN, "return", None, 5), 
            Token(TokenType.TRUE, "true", True, 5),
            Token(TokenType.SEMICOLON, ";", None, 5),
            Token(TokenType.RBRACE, "}", None, 6),
            
            Token(TokenType.IDENTIFIER, "null_val", None, 7),
            Token(TokenType.COLON, ":", None, 7),
            Token(TokenType.TYPE_FLOAT, "Float", None, 7),
            Token(TokenType.ASSIGN, "<-", None, 7),
            Token(TokenType.NULL, "null", None, 7),
            Token(TokenType.SEMICOLON, ";", None, 7),
            
            Token(TokenType.IF, "if", None, 8),
            Token(TokenType.LPAREN, "(", None, 8),
            Token(TokenType.IDENTIFIER, "age", None, 8),
            Token(TokenType.GREATER, ">", None, 8),
            Token(TokenType.INTEGER, "18", 18, 8),
            Token(TokenType.RPAREN, ")", None, 8),
            Token(TokenType.LBRACE, "{", None, 8),
            
            Token(TokenType.IDENTIFIER, "my_var", None, 10),
            Token(TokenType.ASSIGN, "<-", None, 10),
            Token(TokenType.FALSE, "false", False, 10),
            Token(TokenType.SEMICOLON, ";", None, 10),
            Token(TokenType.RBRACE, "}", None, 11),
            
            Token(TokenType.EOF, "", None, 12)
        ]
        
        lexer = Lexer(source_code)
        
        for expected in expected_tokens:
            token = lexer.next_token()
            self.assertEqual(token.type, expected.type, f"Ожидался тип {expected.type}, получен {token.type} для лексемы '{expected.lexeme}'")
            self.assertEqual(token.lexeme, expected.lexeme, f"Ожидалась лексема '{expected.lexeme}', получена '{token.lexeme}'")
            self.assertEqual(token.literal, expected.literal, f"Ожидалось значение {expected.literal}, получено {token.literal}")

if __name__ == '__main__':
    unittest.main()
