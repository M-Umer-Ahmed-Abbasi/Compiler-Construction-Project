"""
Syntax Analyzer Module - Parsing Phase
=======================================

This module implements the syntax analyzer (parser) for the Calc language.
It builds an Abstract Syntax Tree (AST) from the token stream using
recursive descent parsing (a top-down parsing technique).

Theory:
-------
- Implements a recursive descent parser (LL parsing)
- Each non-terminal in the grammar has a corresponding parse method
- Uses predictive parsing with one token lookahead
- Builds an AST (not a concrete syntax tree) - omits syntactic sugar
- Handles operator precedence through grammar stratification:
  * Comparison (lowest precedence): <, <=, >, >=, ==, !=
  * Term (addition/subtraction): +, -
  * Factor (multiplication/division): *, /
  * Primary (highest precedence): literals, identifiers, function calls, parentheses

Grammar (Simplified):
--------------------
Program → Stmt*
Stmt → FuncDef | IfStmt | WhileStmt | PrintStmt | ReturnStmt | AssignStmt | Expr ;
FuncDef → function id ( ParamList ) Block
IfStmt → if ( Expr ) Block [else Block]
WhileStmt → while ( Expr ) Block
Expr → Comparison
Comparison → Term [CompOp Term]
Term → Factor [(+|-) Factor]*
Factor → Primary [(*|/) Primary]*
Primary → num | string | id | Call | ( Expr )

AST Node Format:
----------------
All AST nodes are tuples with the first element being the node type:
- ("Program", [statements])
- ("FuncDef", name, [params], body)
- ("Block", [statements])
- ("If", condition, then_block, else_block)
- ("While", condition, body)
- ("Print", expression)
- ("Return", expression)
- ("Assign", variable_name, expression)
- ("BinOp", operator, left, right)
- ("Call", function_name, [arguments])
- ("Var", variable_name)
- ("Num", value)
- ("Str", value)
"""

class Parser:
    """
    Recursive descent parser that builds an Abstract Syntax Tree.
    
    Uses one token lookahead (LL(1) parsing) to make parsing decisions.
    """
    
    def __init__(self, tokens):
        """
        Initialize the parser with a token stream.
        
        Args:
            tokens (list): List of (token_type, lexeme) tuples from tokenizer
        """
        self.tokens = tokens
        self.i = 0  # Current position in token stream

    def peek(self):
        """
        Look at the current token without consuming it.
        
        Returns:
            tuple: (token_type, lexeme) of current token
        """
        return self.tokens[self.i]

    def advance(self):
        """
        Consume the current token and move to the next one.
        """
        self.i += 1

    def match(self, kind):
        """
        Try to match and consume a specific token type.
        
        Args:
            kind (str): Expected token type
            
        Returns:
            bool: True if matched and consumed, False otherwise
        """
        if self.peek()[0] == kind:
            self.advance()
            return True
        return False

    # ========== PROGRAM ==========
    def parse_program(self):
        """
        Parse the entire program.
        
        Grammar: Program → Stmt*
        
        Returns:
            tuple: ("Program", [statements])
        """
        stmts = []
        while self.peek()[0] != "EOF":
            stmts.append(self.parse_statement())
        return ("Program", stmts)

    # ========== STATEMENT ==========
    def parse_statement(self):
        """
        Parse a single statement.
        
        Grammar: Stmt → FuncDef | IfStmt | WhileStmt | PrintStmt | 
                        ReturnStmt | AssignStmt | Expr ;
        
        Uses lookahead to determine which type of statement to parse.
        
        Returns:
            tuple: AST node for the statement
        """
        tok, val = self.peek()

        # Function definition: function id ( ... ) { ... }
        if tok == "KEYWORD_FUNCTION":
            return self.parse_function()

        # If statement: if ( ... ) { ... } [else { ... }]
        if tok == "KEYWORD_IF":
            return self.parse_if()

        # While loop: while ( ... ) { ... }
        if tok == "KEYWORD_WHILE":
            return self.parse_while()

        # Print statement: print ( ... ) ;
        if tok == "KEYWORD_PRINT":
            return self.parse_print()

        # Return statement: return ... ;
        if tok == "KEYWORD_RETURN":
            return self.parse_return()

        # Assignment: id = ... ;
        # Lookahead two tokens to distinguish from expression
        if tok == "IDENTIFIER" and self.tokens[self.i+1][0] == "ASSIGN":
            name = val
            self.advance()  # consume identifier
            self.advance()  # consume =
            expr = self.parse_expression()
            self.match("SEMICOL")
            return ("Assign", name, expr)

        # Expression statement: expr ;
        expr = self.parse_expression()
        self.match("SEMICOL")
        return expr

    # ========== FUNCTION DEFINITION ==========
    def parse_function(self):
        """
        Parse a function definition.
        
        Grammar: FuncDef → function id ( ParamList ) Block
                 ParamList → id (, id)* | ε
        
        Returns:
            tuple: ("FuncDef", name, [params], body)
        """
        self.match("KEYWORD_FUNCTION")
        name = self.peek()[1]
        self.match("IDENTIFIER")
        self.match("LPAREN")

        # Parse parameter list
        params = []
        if self.peek()[0] != "RPAREN":
            params.append(self.peek()[1])
            self.match("IDENTIFIER")
            while self.match("COMMA"):
                params.append(self.peek()[1])
                self.match("IDENTIFIER")

        self.match("RPAREN")
        body = self.parse_block()
        return ("FuncDef", name, params, body)

    # ========== BLOCK ==========
    def parse_block(self):
        """
        Parse a block of statements.
        
        Grammar: Block → { Stmt* }
        
        Returns:
            tuple: ("Block", [statements])
        """
        self.match("LBRACE")
        stmts = []
        while self.peek()[0] != "RBRACE":
            stmts.append(self.parse_statement())
        self.match("RBRACE")
        return ("Block", stmts)

    # ========== CONTROL FLOW ==========
    def parse_if(self):
        """
        Parse an if statement with optional else clause.
        
        Grammar: IfStmt → if ( Expr ) Block [else Block]
        
        Returns:
            tuple: ("If", condition, then_block, else_block)
                   else_block is None if no else clause
        """
        self.match("KEYWORD_IF")
        self.match("LPAREN")
        cond = self.parse_expression()
        self.match("RPAREN")
        then_b = self.parse_block()
        else_b = None
        if self.match("KEYWORD_ELSE"):
            else_b = self.parse_block()
        return ("If", cond, then_b, else_b)

    def parse_while(self):
        """
        Parse a while loop.
        
        Grammar: WhileStmt → while ( Expr ) Block
        
        Returns:
            tuple: ("While", condition, body)
        """
        self.match("KEYWORD_WHILE")
        self.match("LPAREN")
        cond = self.parse_expression()
        self.match("RPAREN")
        body = self.parse_block()
        return ("While", cond, body)

    # ========== SIMPLE STATEMENTS ==========
    def parse_print(self):
        """
        Parse a print statement.
        
        Grammar: PrintStmt → print ( Expr ) ;
        
        Returns:
            tuple: ("Print", expression)
        """
        self.match("KEYWORD_PRINT")
        self.match("LPAREN")
        expr = self.parse_expression()
        self.match("RPAREN")
        self.match("SEMICOL")
        return ("Print", expr)

    def parse_return(self):
        """
        Parse a return statement.
        
        Grammar: ReturnStmt → return Expr ;
        
        Returns:
            tuple: ("Return", expression)
        """
        self.match("KEYWORD_RETURN")
        expr = self.parse_expression()
        self.match("SEMICOL")
        return ("Return", expr)

    # ========== EXPRESSIONS ==========
    # Expressions are parsed with precedence levels:
    # 1. Comparison (lowest): <, <=, >, >=, ==, !=
    # 2. Term: +, -
    # 3. Factor: *, /
    # 4. Primary (highest): literals, identifiers, calls, parentheses

    def parse_expression(self):
        """
        Parse an expression (entry point).
        
        Grammar: Expr → Comparison
        
        Returns:
            tuple: AST node for the expression
        """
        node = self.parse_comparison()
        return node

    def parse_comparison(self):
        """
        Parse comparison expressions (lowest precedence binary operators).
        
        Grammar: Comparison → Term [CompOp Term]
                 CompOp → < | <= | > | >= | == | !=
        
        Left-associative: a < b < c parses as (a < b) < c
        
        Returns:
            tuple: ("BinOp", operator, left, right) or lower-level node
        """
        node = self.parse_term_expr()

        while self.peek()[0] in ("LT", "LE", "GT", "GE", "EQ", "NE"):
            op = self.peek()[0]
            self.advance()
            right = self.parse_term_expr()
            node = ("BinOp", op, node, right)

        return node

    def parse_term_expr(self):
        """
        Parse addition and subtraction (medium precedence).
        
        Grammar: Term → Factor [(+|-) Factor]*
        
        Left-associative: a + b + c parses as (a + b) + c
        
        Returns:
            tuple: ("BinOp", operator, left, right) or lower-level node
        """
        node = self.parse_term()

        while self.peek()[0] in ("PLUS", "MINUS"):
            op = self.peek()[0]
            self.advance()
            right = self.parse_term()
            node = ("BinOp", op, node, right)

        return node

    def parse_term(self):
        """
        Parse multiplication and division (high precedence).
        
        Grammar: Factor → Primary [(*|/) Primary]*
        
        Left-associative: a * b * c parses as (a * b) * c
        
        Returns:
            tuple: ("BinOp", operator, left, right) or lower-level node
        """
        node = self.parse_factor()

        while self.peek()[0] in ("MULTIPLY", "DIVIDE"):
            op = self.peek()[0]
            self.advance()
            right = self.parse_factor()
            node = ("BinOp", op, node, right)

        return node

    def parse_factor(self):
        """
        Parse primary expressions (highest precedence).
        
        Grammar: Primary → num | string | id | Call | ( Expr )
        
        Returns:
            tuple: ("Num", value) | ("Str", value) | ("Var", name) | 
                   ("Call", name, args) | expression
        """
        tok, val = self.peek()

        # Number literal
        if tok == "NUMBER":
            self.advance()
            return ("Num", int(val))

        # String literal
        if tok == "STRING":
            self.advance()
            return ("Str", val.strip('"'))

        # Identifier (variable or function call)
        if tok == "IDENTIFIER":
            return self.parse_identifier_or_call()

        # Parenthesized expression
        if tok == "LPAREN":
            self.advance()
            expr = self.parse_expression()
            self.match("RPAREN")
            return expr

        raise Exception("Unexpected token " + tok)

    def parse_identifier_or_call(self):
        """
        Parse an identifier (variable reference or function call).
        
        Grammar: id | id ( ArgList )
                 ArgList → Expr (, Expr)* | ε
        
        Uses lookahead to distinguish between variable and function call.
        
        Returns:
            tuple: ("Var", name) | ("Call", name, [arguments])
        """
        name = self.peek()[1]
        self.match("IDENTIFIER")

        # Function call: id ( ... )
        if self.match("LPAREN"):
            args = []
            if self.peek()[0] != "RPAREN":
                args.append(self.parse_expression())
                while self.match("COMMA"):
                    args.append(self.parse_expression())
            self.match("RPAREN")
            return ("Call", name, args)

        # Variable reference
        return ("Var", name)
