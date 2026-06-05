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
