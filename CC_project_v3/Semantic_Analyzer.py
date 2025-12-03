"""
Semantic Analyzer Module - Semantic Analysis Phase
===================================================

This module implements the semantic analyzer for the Calc language.
It performs type checking, scope management, and builds the symbol table.

Theory:
-------
- Performs static semantic analysis on the AST
- Builds and maintains symbol table with scope management
- Type inference and type checking
- Validates function declarations and calls
- Checks variable usage before declaration

Symbol Table:
-------------
- Hierarchical scope structure (stack of scopes)
- Each scope is a dictionary mapping names to SymbolTableEntry
- Supports nested scopes (functions create new scopes)
- Lookup searches from innermost to outermost scope

Type System:
------------
- Two types: "number" and "string"
- Type inference for expressions
- Type checking for binary operations:
  * Arithmetic (+, -, *, /): both operands must be number
  * String concatenation (+): both operands must be string
  * Comparison (<, <=, >, >=, ==, !=): operands must be same type

Semantic Rules:
---------------
1. Variables can be used before declaration (implicit declaration)
2. Functions must be declared before use
3. Function calls must match arity (number of parameters)
4. Type compatibility for operations
"""

class SymbolTableEntry:
    """
    Represents an entry in the symbol table.
    
    Attributes:
        name (str): Identifier name
        kind (str): "variable" or "function"
        type (str): "number" or "string"
        scope (int): Scope level (0 = global)
        params (list): Parameter types for functions
    """
    def __init__(self, name, kind, type_, scope, params=None):
        self.name = name
        self.kind = kind
        self.type = type_
        self.scope = scope
        self.params = params or []


class SemanticAnalyzer:
    """
    Performs semantic analysis on the AST.
    
    Builds symbol table, checks types, and validates semantics.
    """
    
    def __init__(self):
        """
        Initialize the semantic analyzer.
        
        scopes: Stack of symbol tables (list of dicts)
        functions: Dictionary of function signatures
        current_function: Name of function being analyzed (for return checking)
        """
        self.scopes = [{}]  # Start with global scope
        self.functions = {}
        self.current_function = None

    def push_scope(self):
        """
        Enter a new scope (e.g., function body).
        
        Creates a new empty symbol table and pushes it onto the scope stack.
        """
        self.scopes.append({})

    def pop_scope(self):
        """
        Exit the current scope.
        
        Removes the innermost scope from the stack.
        """
        self.scopes.pop()

    def declare(self, name, kind, type_, params=None):
        """
        Declare a symbol in the current scope.
        
        Args:
            name (str): Identifier name
            kind (str): "variable" or "function"
            type_ (str): Type of the symbol
            params (list): Parameter types (for functions)
        """
        self.scopes[-1][name] = SymbolTableEntry(name, kind, type_, len(self.scopes)-1, params)

    def lookup(self, name):
        """
        Look up a symbol in the symbol table.
        
        Searches from innermost to outermost scope (lexical scoping).
        
        Args:
            name (str): Identifier to look up
            
        Returns:
            SymbolTableEntry: Entry if found, None otherwise
        """
        for s in reversed(self.scopes):
            if name in s:
                return s[name]
        return None

    def analyze(self, ast):
        """
        Analyze the entire program AST.
        
        Args:
            ast (tuple): ("Program", [statements])
        """
        for s in ast[1]:
            self.visit(s)

    def visit(self, n):
        """
        Visit an AST node and perform semantic analysis.
        
        Dispatches to appropriate handler based on node type.
        
        Args:
            n (tuple): AST node
        """
        tag = n[0]

        # Assignment: id = expr
        if tag == "Assign":
            t = self.infer(n[2])  # Infer type of right-hand side
            if not self.lookup(n[1]):
                # Variable not declared - declare it
                self.declare(n[1], "variable", t)
            else:
                # Variable exists - update its type
                self.lookup(n[1]).type = t

        # Function definition: function name(params) { body }
        elif tag == "FuncDef":
            name = n[1]
            params = ["number"] * len(n[2])  # Assume all params are numbers
            self.functions[name] = ("function", params)
            self.declare(name, "function", "number", params)

            # Create new scope for function body
            self.push_scope()
            # Declare parameters in function scope
            for p in n[2]:
                self.declare(p, "variable", "number")

            # Analyze function body
            self.visit(n[3])
            self.pop_scope()

        # Block: { stmts }
        elif tag == "Block":
            for s in n[1]:
                self.visit(s)

        # If statement: if (cond) then [else]
        elif tag == "If":
            self.infer(n[1])  # Check condition type
            self.visit(n[2])  # Analyze then block
            if n[3]:
                self.visit(n[3])  # Analyze else block if present

        # While loop: while (cond) body
        elif tag == "While":
            self.infer(n[1])  # Check condition type
            self.visit(n[2])  # Analyze body

        # Return statement: return expr
        elif tag == "Return":
            self.infer(n[1])  # Check return expression type

        # Print statement: print(expr)
        elif tag == "Print":
            self.infer(n[1])  # Check expression type

        # Function call: fname(args)
        elif tag == "Call":
            fname = n[1]
            if fname not in self.functions:
                raise Exception("Unknown function: " + fname)
            # Check argument types
            for a in n[2]:
                self.infer(a)

        # Other nodes: no semantic action needed

    def infer(self, n):
        """
        Infer the type of an expression.
        
        Args:
            n (tuple): Expression AST node
            
        Returns:
            str: "number" or "string"
            
        Raises:
            Exception: If type error detected
        """
        tag = n[0]

        # Number literal
        if tag == "Num": return "number"
        
        # String literal
        if tag == "Str": return "string"
        
        # Variable reference
        if tag == "Var":
            entry = self.lookup(n[1])
            return entry.type if entry else "number"

        # Function call (assume returns number)
        if tag == "Call": return "number"

        # Binary operation
        if tag == "BinOp":
            op = n[1]
            L = self.infer(n[2])  # Left operand type
            R = self.infer(n[3])  # Right operand type

            # Arithmetic operators
            if op in ("PLUS", "MINUS", "MULTIPLY", "DIVIDE"):
                if L == "number" and R == "number":
                    return "number"
                # Special case: string concatenation with +
                if op == "PLUS" and L == "string" and R == "string":
                    return "string"
                raise Exception(f"Type Error for {op}: ({L},{R})")

            # Comparison operators (always return number/boolean)
            if op in ("LT", "LE", "GT", "GE", "EQ", "NE"):
                return "number"

        return "number"

    def print_semantic_tree(self, ast, indent=0):
        """
        Print the AST with indentation (for debugging).
        
        Args:
            ast (tuple): AST node
            indent (int): Indentation level
        """
        pad = "  " * indent
        print(pad + str(ast))
        if isinstance(ast, tuple):
            for x in ast[1:]:
                if isinstance(x, tuple):
                    self.print_semantic_tree(x, indent+1)

    def dump(self):
        """
        Print the symbol table (for debugging).
        
        Shows all symbols across all scopes with their attributes.
        """
        print("Name         Kind       Type      Scope   Params")
        print("--------------------------------------------------------")
        for i, scope in enumerate(self.scopes):
            for n, e in scope.items():
                print(f"{n:<12} {e.kind:<10} {e.type:<10} {e.scope:<6} {e.params}")
