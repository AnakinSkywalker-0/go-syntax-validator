import ply.lex as lex

tokens = [
    'IDENTIFIER', 'NUMBER', 'STRING',
    'PLUS', 'MINUS', 'MULTIPLY', 'DIVIDE', 'MODULO',
    'DECLARE_ASSIGN', 'ASSIGN', 'EQUALS', 'NOT_EQUALS', 'LESS_THAN', 'GREATER_THAN',
    'AND', 'OR', 'LPAREN', 'RPAREN', 'LBRACE', 'RBRACE',
    'COMMA', 'SEMICOLON', 'DOT'
]

reserved = {
    'func': 'FUNC',
    'var': 'VAR',
    'if': 'IF',
    'else': 'ELSE',
    'for': 'FOR',
    'return': 'RETURN',
    'package': 'PACKAGE',
    'import': 'IMPORT',
    'int': 'INT',
    'string': 'STRING_TYPE',
    'bool': 'BOOL',
    'true': 'TRUE',
    'false': 'FALSE'
}

tokens += list(reserved.values())

# Simple tokens
t_PLUS = r'\+'
t_MINUS = r'-'
t_MULTIPLY = r'\*'
t_DIVIDE = r'/'
t_MODULO = r'%'
t_DECLARE_ASSIGN = r':='
t_ASSIGN = r'='
t_EQUALS = r'=='
t_NOT_EQUALS = r'!='
t_LESS_THAN = r'<'
t_GREATER_THAN = r'>'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LBRACE = r'\{'
t_RBRACE = r'\}'

t_COMMA = r','
t_SEMICOLON = r';'
t_DOT = r'\.'



# Logical operators and increment/decrement
t_AND = r'&&'
t_OR = r'\|\|'

# Ignored characters
t_ignore = ' \t'

def t_IDENTIFIER(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*'
    t.type = reserved.get(t.value, 'IDENTIFIER')
    return t

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_STRING(t):
    r'\"([^\\\n]|(\\.))*?\"'
    return t

def t_COMMENT(t):
    r'//.*'
    pass

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print(f"Illegal character '{t.value[0]}'")
    t.lexer.skip(1)

lexer = lex.lex()
