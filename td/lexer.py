from td.tokens import Token, TokenType

class Lexer:
    def __init__(self, source: str):
        self.source = source
        self.position = 0    
        self.read_position = 0
        self.current_char = ''
        self.line = 1
  
        self._read_char()       

    def _read_char(self):
        """Сдвигает указатели вперед на один символ."""
        if self.read_position >= len(self.source):
            self.current_char = '\0' 
        else:
            self.current_char = self.source[self.read_position]
        
        self.position = self.read_position
        self.read_position += 1

    def _peek_char(self) -> str:
        """Возвращает следующий символ без сдвига указателей (подглядывание)."""
        if self.read_position >= len(self.source):
            return '\0'
        return self.source[self.read_position]

    def _skip_whitespace(self):
        """Пропускает пробелы, табы и переносы строк, обновляя счетчик строк."""
        while self.current_char in (' ', '\t', '\n', '\r'):
            if self.current_char == '\n':
                self.line += 1
            self._read_char()

    def next_token(self) -> Token:
        self._skip_whitespace()

        token: Token
        
        if self.current_char == '+':
            token = Token(TokenType.PLUS, self.current_char, None, self.line)
        elif self.current_char == '-':
            token = Token(TokenType.MINUS, self.current_char, None, self.line)
        elif self.current_char == '*':
            token = Token(TokenType.MUL, self.current_char, None, self.line)
        elif self.current_char == '/':
            token = Token(TokenType.DIV, self.current_char, None, self.line)
        elif self.current_char == ';':
            token = Token(TokenType.SEMICOLON, self.current_char, None, self.line)
        elif self.current_char == ':':
            token = Token(TokenType.COLON, self.current_char, None, self.line)
        elif self.current_char == ',':
            token = Token(TokenType.COMMA, self.current_char, None, self.line)
        elif self.current_char == '.':
            token = Token(TokenType.DOT, self.current_char, None, self.line)
        elif self.current_char == '(':
            token = Token(TokenType.LPAREN, self.current_char, None, self.line)
        elif self.current_char == ')':
            token = Token(TokenType.RPAREN, self.current_char, None, self.line)
        elif self.current_char == '{':
            token = Token(TokenType.LBRACE, self.current_char, None, self.line)
        elif self.current_char == '}':
            token = Token(TokenType.RBRACE, self.current_char, None, self.line)
        elif self.current_char == '[':
            token = Token(TokenType.LBRACKET, self.current_char, None, self.line)
        elif self.current_char == ']':
            token = Token(TokenType.RBRACKET, self.current_char, None, self.line)
        elif self.current_char == '>':
            token = Token(TokenType.GREATER, self.current_char, None, self.line)

        elif self.current_char == '<':
            if self._peek_char() == '-':
                ch = self.current_char
                self._read_char()
                literal = ch + self.current_char
                token = Token(TokenType.ASSIGN, literal, None, self.line)
            else:
                token = Token(TokenType.LESS, self.current_char, None, self.line)
                
        elif self.current_char == '=':
            if self._peek_char() == '=':
                ch = self.current_char
                self._read_char()
                literal = ch + self.current_char
                token = Token(TokenType.EQ, literal, None, self.line)
            else:
                token = Token(TokenType.ILLEGAL, self.current_char, None, self.line)
                
        elif self.current_char == '!':
            if self._peek_char() == '=':
                ch = self.current_char
                self._read_char()
                literal = ch + self.current_char
                token = Token(TokenType.NOT_EQ, literal, None, self.line)
            else:
                token = Token(TokenType.ILLEGAL, self.current_char, None, self.line)

        elif self.current_char == '\0':
            token = Token(TokenType.EOF, "", None, self.line)
            
        else:
            token = Token(TokenType.ILLEGAL, self.current_char, None, self.line)

        self._read_char()
        
        return token
