from td.tokens import Token, TokenType, lookup_identifier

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

    def _skip_comment(self):
        while self.current_char != '\n' and self.current_char != '\0':
            self._read_char()

    def next_token(self) -> Token:
        # Пропускаем пробелы
        self._skip_whitespace()

        # Если наткнулись на комментарий, пропускаем его и снова проверяем пробелы
        while self.current_char == '#':
            self._skip_comment()
            self._skip_whitespace()

        token: Token

        # Проверяем буквы (идентификаторы и ключевые слова)
        if self._is_letter(self.current_char):
            line = self.line
            lexeme = self._read_identifier()
            token_type = lookup_identifier(lexeme)
            
            # Привязываем реальные значения Python для булевых типов
            literal_value = None
            if token_type == TokenType.TRUE:
                literal_value = True
            elif token_type == TokenType.FALSE:
                literal_value = False
                
            return Token(token_type, lexeme, literal_value, line)
            
        # Проверяем цифры (числа Int и Float)
        elif self._is_digit(self.current_char):
            line = self.line
            lexeme, is_float = self._read_number()
            
            if is_float:
                return Token(TokenType.FLOAT, lexeme, float(lexeme), line)
            else:
                return Token(TokenType.INTEGER, lexeme, int(lexeme), line)
            # Односимвольные и многосимвольные токены
        elif self.current_char == '+':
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
                token = Token(TokenType.ASSIGN, ch + self.current_char, None, self.line)
            else:
                token = Token(TokenType.LESS, self.current_char, None, self.line)
                
        elif self.current_char == '=':
            if self._peek_char() == '=':
                ch = self.current_char
                self._read_char()
                token = Token(TokenType.EQ, ch + self.current_char, None, self.line)
            else:
                token = Token(TokenType.ILLEGAL, self.current_char, None, self.line)
                
        elif self.current_char == '!':
            if self._peek_char() == '=':
                ch = self.current_char
                self._read_char()
                token = Token(TokenType.NOT_EQ, ch + self.current_char, None, self.line)
            else:
                token = Token(TokenType.ILLEGAL, self.current_char, None, self.line)

        elif self.current_char == '\0':
            token = Token(TokenType.EOF, "", None, self.line)
            
        else:
            token = Token(TokenType.ILLEGAL, self.current_char, None, self.line)

        self._read_char()
        return token


    def _is_letter(self, ch: str) -> bool:
        """Считаем буквой латинский алфавит и подчеркивание (для snake_case)."""
        return 'a' <= ch <= 'z' or 'A' <= ch <= 'Z' or ch == '_'

    def _is_digit(self, ch: str) -> bool:
        """Проверка на цифру."""
        return '0' <= ch <= '9'

    def _read_identifier(self) -> str:
        """Читает слово целиком, пока идут буквы или цифры (например, my_var_1)."""
        start_position = self.position
        while self._is_letter(self.current_char) or self._is_digit(self.current_char):
            self._read_char()
        return self.source[start_position:self.position]

    def _read_number(self) -> tuple[str, bool]:
        """Читает число целиком. Возвращает само число (строкой) и флаг, есть ли в нем точка."""
        start_position = self.position
        is_float = False
        
        while self._is_digit(self.current_char) or self.current_char == '.':
            if self.current_char == '.':
                is_float = True
            self._read_char()
            
        return self.source[start_position:self.position], is_float
