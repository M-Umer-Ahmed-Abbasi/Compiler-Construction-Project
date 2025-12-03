"""
Tokenizer Module - Lexical Analysis Phase
==========================================

This module implements the lexical analyzer (scanner) for the Calc language.
It converts source code text into a stream of tokens using regular expressions.

Theory:
-------
- Implements a DFA (Deterministic Finite Automaton) for pattern matching
- Uses longest match rule: when multiple patterns match, choose the longest
- Token priority: defined by order in specs list (earlier = higher priority)
- Handles keywords, identifiers, numbers, strings, operators, and delimiters

Token Categories:
-----------------
1. Keywords: function, if, else, while, return, print
2. Identifiers: variable and function names
3. Literals: numbers and strings
4. Operators: arithmetic (+, -, *, /), comparison (<, <=, >, >=, ==, !=), assignment (=)
5. Delimiters: (, ), {, }, ;, ,
6. Whitespace and comments: ignored during tokenization
"""

import re

class Tokenizer:
    """
    Lexical analyzer that converts source code into tokens.
    
    Uses regular expressions to match token patterns and produces
    a list of (token_type, lexeme) pairs.
    """
    
    def __init__(self, text):
        """
        Initialize the tokenizer with source code.
        
        Args:
            text (str): Source code to tokenize
        """
        self.text = text

        # Token specifications: (TOKEN_TYPE, REGEX_PATTERN)
        # Order matters! Earlier patterns have higher priority
        # Two-character operators must come before single-character ones
        self.specs = [
            # Whitespace and comments (ignored)
            ("WHITESPACE", r"[ \t\n]+"),           # Spaces, tabs, newlines
            ("COMMENT", r"//[^\n]*"),              # Single-line comments

            # Two-character comparison operators (must precede single-char ops)
            ("LE", r"<="),                         # Less than or equal
            ("GE", r">="),                         # Greater than or equal
            ("EQ", r"=="),                         # Equality
            ("NE", r"!="),                         # Not equal

            # Single-character comparison operators
            ("LT", r"<"),                          # Less than
            ("GT", r">"),                          # Greater than

            # Arithmetic operators
            ("PLUS", r"\+"),                       # Addition
            ("MINUS", r"-"),                       # Subtraction
            ("MULTIPLY", r"\*"),                   # Multiplication
            ("DIVIDE", r"/"),                      # Division

            # Assignment operator
            ("ASSIGN", r"="),                      # Assignment

            # Delimiters
            ("LPAREN", r"\("),                     # Left parenthesis
            ("RPAREN", r"\)"),                     # Right parenthesis
            ("LBRACE", r"\{"),                     # Left brace
            ("RBRACE", r"\}"),                     # Right brace
            ("SEMICOL", r";"),                     # Semicolon
            ("COMMA", r","),                       # Comma

            # Literals
            ("STRING", r"\"([^\"\\]|\\.)*\""),     # String literals (with escape sequences)
            ("NUMBER", r"\d+"),                    # Integer literals

            # Keywords (must use word boundaries \b to avoid matching prefixes)
            ("KEYWORD_FUNCTION", r"\bfunction\b"),
            ("KEYWORD_IF", r"\bif\b"),
            ("KEYWORD_ELSE", r"\belse\b"),
            ("KEYWORD_WHILE", r"\bwhile\b"),
            ("KEYWORD_FOR", r"\bfor\b"),
            ("KEYWORD_RETURN", r"\breturn\b"),
            ("KEYWORD_PRINT", r"\bprint\b"),

            # Identifiers (must come after keywords to avoid conflicts)
            ("IDENTIFIER", r"[A-Za-z_][A-Za-z0-9_]*"),
        ]

        # Compile all patterns into a single master regex
        # Each pattern is wrapped in a named group for identification
        self.master = re.compile("|".join(f"(?P<{name}>{pattern})" 
                                          for name, pattern in self.specs))

    def tokenize(self):
        """
        Tokenize the source code into a list of tokens.
        
        Returns:
            list: List of (token_type, lexeme) tuples
            
        Raises:
            Exception: If an unexpected character is encountered
            
        Algorithm:
        ----------
        1. Start at position 0
        2. Try to match master regex at current position
        3. If match found:
           - Identify which pattern matched (using named groups)
           - Extract the matched text (lexeme)
           - Skip whitespace and comments
           - Add token to list
           - Advance position to end of match
        4. If no match: raise error (invalid character)
        5. Repeat until end of input
        6. Append EOF token
        """
        pos = 0
        tokens = []

        while pos < len(self.text):
            # Try to match any token pattern at current position
            m = self.master.match(self.text, pos)
            if not m:
                # No pattern matched - invalid character
                raise Exception(f"Unexpected character at position {pos}: {self.text[pos]}")

            # Identify which pattern matched
            kind = m.lastgroup
            value = m.group()

            # Add token to list (skip whitespace and comments)
            if kind not in ("WHITESPACE", "COMMENT"):
                tokens.append((kind, value))

            # Move to end of matched text
            pos = m.end()

        # Add end-of-file marker
        tokens.append(("EOF", None))
        return tokens
