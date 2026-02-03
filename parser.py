import ply.yacc as yacc
from lexer import tokens
# Track if we encountered any syntax errors
syntax_error_occurred = False

# --- Grammar Rules ---

def p_program(p):
    '''program : package_decl import_decl declarations'''
    p[0] = True

def p_package_decl(p):
    '''package_decl : PACKAGE IDENTIFIER'''
    p[0] = True

def p_import_decl(p):
    '''import_decl : IMPORT import_spec
                   | empty'''
    p[0] = True

def p_import_spec(p):
    '''import_spec : STRING
                   | LPAREN import_strings RPAREN'''
    p[0] = True

def p_import_strings(p):
    '''import_strings : STRING
                      | import_strings STRING'''
    p[0] = True

def p_declarations(p):
    '''declarations : declaration
                    | declarations declaration'''
    p[0] = True

def p_declaration(p):
    '''declaration : var_declaration
                   | func_declaration'''
    p[0] = True

# Variable Declaration - SIMPLIFIED
def p_var_declaration(p):
    '''var_declaration : VAR IDENTIFIER type ASSIGN expression
                       | VAR IDENTIFIER ASSIGN expression
                       | VAR IDENTIFIER type'''
    # Note: We can leave this rule as-is. Top-level 'var'
    # is often followed by a newline, which our lexer ignores.
    # The 'optional_semicolon' is more important for statements.
    p[0] = True

def p_type(p):
    '''type : INT
            | STRING_TYPE
            | BOOL'''
    p[0] = True

# Function Declaration - SIMPLIFIED
def p_func_declaration(p):
    '''func_declaration : FUNC IDENTIFIER LPAREN parameters RPAREN return_type block'''
    p[0] = True

def p_parameters(p):
    '''parameters : parameter_list
                  | empty'''
    p[0] = True

def p_parameter_list(p):
    '''parameter_list : parameter
                      | parameter_list COMMA parameter'''
    p[0] = True

def p_parameter(p):
    '''parameter : IDENTIFIER type'''
    p[0] = True

def p_return_type(p):
    '''return_type : type
                   | empty'''
    p[0] = True

def p_block(p):
    '''block : LBRACE statements RBRACE
             | LBRACE RBRACE'''
    p[0] = True

# Statements
def p_statements(p):
    '''statements : statement
                  | statements statement'''
    p[0] = True

def p_statement(p):
    '''statement : var_declaration
                 | if_stmt
                 | for_stmt
                 | return_stmt
                 | expression_stmt
                 | short_var_decl'''
    p[0] = True

# MODIFIED: Semicolon is now optional
def p_expression_stmt(p):
    '''expression_stmt : expression optional_semicolon'''
    p[0] = True

# MODIFIED: Semicolon is now optional
def p_short_var_decl(p):
    '''short_var_decl : IDENTIFIER DECLARE_ASSIGN expression optional_semicolon'''
    p[0] = True

# If-Else Statement - SIMPLIFIED
def p_if_stmt(p):
    '''if_stmt : IF expression block else_part'''
    p[0] = True

def p_else_part(p):
    '''else_part : ELSE block
                 | ELSE if_stmt
                 | empty'''
    p[0] = True

# MODIFIED: Re-written to match Go syntax (no parens)
# This replaces p_for_stmt
def p_for_stmt(p):
    '''for_stmt : FOR for_clause block
                 | FOR expression block
                 | FOR block'''
    p[0] = True

# --- AFTER ---

# NEW: A single, unambiguous rule for the "init; condition; post" part
def p_for_clause(p):
    '''for_clause : optional_for_init SEMICOLON optional_for_expr SEMICOLON optional_for_post'''
    p[0] = True

# NEW: Helper rule for the optional init statement
def p_optional_for_init(p):
    '''optional_for_init : for_init_stmt
                         | empty'''
    p[0] = True

# NEW: Helper rule for the optional condition expression
def p_optional_for_expr(p):
    '''optional_for_expr : expression
                         | empty'''
    p[0] = True

# NEW: Helper rule for the optional post statement
def p_optional_for_post(p):
    '''optional_for_post : for_post_stmt
                         | empty'''
    p[0] = True

# MODIFIED: Removed 'empty' from this rule
def p_for_init_stmt(p):
    '''for_init_stmt : expression
                     | short_var_decl_no_semi'''
    p[0] = True

# MODIFIED: Removed 'empty' from this rule
def p_for_post_stmt(p):
    '''for_post_stmt : expression'''
    p[0] = True


# NEW: A short var declaration without a semicolon, for the 'for' loop
def p_short_var_decl_no_semi(p):
    '''short_var_decl_no_semi : IDENTIFIER DECLARE_ASSIGN expression'''
    p[0] = True

# MODIFIED: Semicolon is now optional
def p_return_stmt(p):
    '''return_stmt : RETURN expression optional_semicolon
                   | RETURN optional_semicolon'''
    p[0] = True

# Expressions
def p_expression(p):
    '''expression : logical_expression'''
    p[0] = True

def p_logical_expression(p):
    '''logical_expression : comparison_expression
                          | logical_expression AND comparison_expression
                          | logical_expression OR comparison_expression'''
    p[0] = True

def p_comparison_expression(p):
    '''comparison_expression : additive_expression
                             | comparison_expression EQUALS additive_expression
                             | comparison_expression NOT_EQUALS additive_expression
                             | comparison_expression LESS_THAN additive_expression
                             | comparison_expression GREATER_THAN additive_expression'''
    p[0] = True

def p_additive_expression(p):
    '''additive_expression : multiplicative_expression
                           | additive_expression PLUS multiplicative_expression
                           | additive_expression MINUS multiplicative_expression'''
    p[0] = True

# MODIFIED: Changed primary_expression to unary_expression
def p_multiplicative_expression(p):
    '''multiplicative_expression : unary_expression
                                 | multiplicative_expression MULTIPLY unary_expression
                                 | multiplicative_expression DIVIDE unary_expression
                                 | multiplicative_expression MODULO unary_expression'''
    p[0] = True
    
# NEW: Rule to handle unary minus (e.g., -1)
def p_unary_expression(p):
    '''unary_expression : primary_expression
                        | MINUS primary_expression'''
    p[0] = True

def p_assignment_expression(p):
    '''assignment_expression : IDENTIFIER ASSIGN expression'''
    p[0] = True

def p_primary_expression(p):
    '''primary_expression : IDENTIFIER
                          | NUMBER
                          | STRING
                          | TRUE
                          | FALSE
                          | LPAREN expression RPAREN
                          | function_call
                          | assignment_expression'''
    p[0] = True

# --- AFTER ---

def p_function_call(p):
    '''function_call : IDENTIFIER LPAREN arguments RPAREN
                     | IDENTIFIER DOT IDENTIFIER LPAREN arguments RPAREN'''
    p[0] = True


def p_arguments(p):
    '''arguments : expression_list
                 | empty'''
    p[0] = True

def p_expression_list(p):
    '''expression_list : expression
                       | expression_list COMMA expression'''
    p[0] = True

# NEW: Rule to make semicolons optional
def p_optional_semicolon(p):
    '''optional_semicolon : SEMICOLON
                          | empty'''
    p[0] = True

def p_empty(p):
    'empty :'
    p[0] = True

def p_error(p):
    global syntax_error_occurred
    syntax_error_occurred = True
    if p:
        #print(f"Syntax error at token {p.type} ('{p.value}') at line {p.lineno}")
        pass
    else:
        #print("Syntax error at EOF")
        pass
import logging
parser = yacc.yacc()
