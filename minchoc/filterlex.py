"""Lexer."""
# ruff:file-ignore[unconventional-docstring-quotes, docstring-summary-without-period, mixed-case-variable-in-global-scope]
from __future__ import annotations

from typing import Any

from ply import lex

__all__ = ('tokens',)

states = (('string', 'exclusive'),)
tokens = ('AND', 'COMMA', 'EQ', 'FIELD', 'ISLATESTVERSION', 'LPAREN', 'NE', 'NULL', 'OR', 'RPAREN',
          'STRING', 'SUBSTRINGOF', 'TOLOWER')

t_AND = r'and'
t_COMMA = r','
t_EQ = r'eq'
t_FIELD = r'Description|Id|Tags'
t_ISLATESTVERSION = r'IsLatestVersion'
t_LPAREN = r'\('
t_NE = r'ne'
t_NULL = r'null'
t_OR = r'or'
t_RPAREN = r'\)'
t_SUBSTRINGOF = r'substringof'
t_TOLOWER = r'tolower'

t_ignore = ' '
t_string_ignore = ' '


def t_error(t: Any) -> None:
    t.lexer.skip(1)


def t_string(t: lex.LexToken) -> None:
    r"'"
    t.lexer.code_start = t.lexer.lexpos
    t.lexer.begin('string')


def t_string_escapedquote(_t: lex.LexToken) -> None:
    r"\\'"
    # Do nothing


def t_string_quote(t: lex.LexToken) -> lex.LexToken:
    """
    Finish a string literal and emit a ``STRING`` token.

    Parameters
    ----------
    t : lex.LexToken
        The current lexer token at the closing quote.

    Returns
    -------
    lex.LexToken
        The token with ``type`` set to ``STRING`` and ``value`` set to the literal text.
    """
    t.value = t.lexer.lexdata[t.lexer.code_start:t.lexer.lexpos - 1]
    t.type = 'STRING'
    t.lexer.lineno += t.value.count('\n')
    t.lexer.begin('INITIAL')
    return t


t_string_quote.__doc__ = r"'"


def t_string_error(t: lex.LexToken) -> None:
    # print("illegal character '%s'" % t.value[0])  # ruff:ignore[commented-out-code]
    t.lexer.skip(1)


lexer = lex.lex()
