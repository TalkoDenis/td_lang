from enum import Enum, auto
from dataclasses import dataclass
from typing import Any, Optional

class TokenType(Enum):
    # Литералы и идентификаторы
    INTEGER = auto()     # 1, 2, 100
    FLOAT = auto()       # 3.14
    STRING = auto()      # 'text' или "text"
    IDENTIFIER = auto()  # имена переменных: my_var, x

    # Ключевые слова (строго в нижнем регистре)
    FUNCTION = auto()    # function
    IF = auto()          # if
    ELIF = auto()        # elif
    ELSE = auto()        # else
    WHILE = auto()       # while
    REPEAT = auto()      # repeat
    UNTIL = auto()       # until
    FOR = auto()         # for
    IN = auto()          # in
    TRUE = auto()        # true
    FALSE = auto()       # false
    NULL = auto()        # null
    AND = auto()         # and
    OR = auto()          # or
    NOT = auto()         # not
    RETURN = auto()

    # Типы данных 
    TYPE_INT = auto()    # Int
    TYPE_FLOAT = auto()  # Float
    TYPE_STRING = auto() # String
    TYPE_BOOL = auto()   # Bool
    TYPE_VECTOR = auto() # Vector

    # Операторы и пунктуация
    ASSIGN = auto()      # <-
    PLUS = auto()        # +
    MINUS = auto()       # -
    MUL = auto()         # *
    DIV = auto()         # /
    GREATER = auto()     # >
    LESS = auto()        # <
    
    LPAREN = auto()      # (
    RPAREN = auto()      # )
    LBRACE = auto()      # {
    RBRACE = auto()      # }
    LBRACKET = auto()    # [
    RBRACKET = auto()    # ]
    
    COLON = auto()       # :
    SEMICOLON = auto()   # ;
    COMMA = auto()       # ,
    DOT = auto()         # .

    # Служебные
    EOF = auto()         # Конец файла
    ILLEGAL = auto()     # Неизвестный символ (для ошибок)

    EQ = auto()
    NOT_EQ = auto()

@dataclass
class Token:
    type: TokenType
    lexeme: str              # Исходный текст из кода (например, "<-" или "function")
    literal: Optional[Any]   # Значение для Python (например, число 42 или строка "test")
    line: int                # Номер строки (поможет нам писать красивые ошибки)

    def __repr__(self) -> str:
        return f"Token({self.type.name}, '{self.lexeme}', {self.literal})"

# Словарь для быстрого поиска ключевых слов и типов
KEYWORDS = {
    "function": TokenType.FUNCTION,
    "if": TokenType.IF,
    "elif": TokenType.ELIF,
    "else": TokenType.ELSE,
    "while": TokenType.WHILE,
    "repeat": TokenType.REPEAT,
    "until": TokenType.UNTIL,
    "for": TokenType.FOR,
    "in": TokenType.IN,
    "true": TokenType.TRUE,
    "false": TokenType.FALSE,
    "null": TokenType.NULL,
    "and": TokenType.AND,
    "or": TokenType.OR,
    "not": TokenType.NOT,
    "return": TokenType.RETURN,
    
    # Типы данных 
    "Int": TokenType.TYPE_INT,
    "Float": TokenType.TYPE_FLOAT,
    "String": TokenType.TYPE_STRING,
    "Bool": TokenType.TYPE_BOOL,
    "Vector": TokenType.TYPE_VECTOR,
}

def lookup_identifier(ident: str) -> TokenType:
    """Проверяет, является ли строка ключевым словом. Если нет — это обычный идентификатор."""
    return KEYWORDS.get(ident, TokenType.IDENTIFIER)
