"""
Optimizer Module - Code Optimization Phase
===========================================

This module implements optimization passes on the AST.
Currently implements constant folding optimization.

Theory:
-------
- Operates on the AST (before TAC generation)
- Performs compile-time evaluation of constant expressions
- Reduces runtime computation and code size
- Preserves program semantics (optimization must be correct)

Optimization Techniques:
------------------------
1. Constant Folding: Evaluate constant expressions at compile time
   Example: 2 + 3 → 5
            x = 10 * 2 → x = 20

2. Constant Propagation: Replace variables with their constant values
   (Not implemented in this version)

3. Dead Code Elimination: Remove unreachable code
   (Not implemented in this version)

Benefits:
---------
- Faster execution (fewer runtime operations)
- Smaller code size (fewer instructions)
- Enables further optimizations (constant propagation after folding)

Algorithm:
----------
Recursive tree traversal (post-order):
1. Optimize children first (bottom-up)
2. If node is a binary operation with two constant operands:
   - Evaluate the operation at compile time
   - Replace the operation node with the result
3. Otherwise, keep the node but with optimized children
"""

def constant_fold(node):
    """
    Perform constant folding optimization on an AST.
    
    Recursively traverses the AST and evaluates constant expressions.
    
    Args:
        node (tuple): AST node
        
    Returns:
        tuple: Optimized AST node
        
    Examples:
        ("BinOp", "PLUS", ("Num", 2), ("Num", 3)) → ("Num", 5)
        ("BinOp", "MULTIPLY", ("Num", 4), ("Num", 5)) → ("Num", 20)
        ("BinOp", "PLUS", ("Var", "x"), ("Num", 3)) → unchanged (not constant)
    """
    tag = node[0]

    # Program: optimize all statements
    if tag == "Program":
        return ("Program", [constant_fold(s) for s in node[1]])

    # Block: optimize all statements
    if tag == "Block":
        return ("Block", [constant_fold(s) for s in node[1]])

    # Assignment: optimize right-hand side
    if tag == "Assign":
        return ("Assign", node[1], constant_fold(node[2]))

    # Return: optimize return expression
    if tag == "Return":
        return ("Return", constant_fold(node[1]))

    # Print: optimize argument
    if tag == "Print":
        return ("Print", constant_fold(node[1]))

    # If: optimize condition, then block, and else block
    if tag == "If":
        return ("If", constant_fold(node[1]),
                constant_fold(node[2]),
                constant_fold(node[3]) if node[3] else None)

    # While: optimize condition and body
    if tag == "While":
        return ("While", constant_fold(node[1]), constant_fold(node[2]))

    # Function definition: optimize body (keep name and params unchanged)
    if tag == "FuncDef":
        return ("FuncDef", node[1], node[2], constant_fold(node[3]))

    # Function call: optimize arguments
    if tag == "Call":
        return ("Call", node[1], [constant_fold(a) for a in node[2]])

    # Binary operation: try to fold if both operands are constants
    if tag == "BinOp":
        op = node[1]
        L = constant_fold(node[2])  # Optimize left operand
        R = constant_fold(node[3])  # Optimize right operand

        # Both operands are number literals - evaluate at compile time
        if L[0] == "Num" and R[0] == "Num":
            # Arithmetic operations
            if op == "PLUS": return ("Num", L[1] + R[1])
            if op == "MINUS": return ("Num", L[1] - R[1])
            if op == "MULTIPLY": return ("Num", L[1] * R[1])
            if op == "DIVIDE": return ("Num", L[1] // R[1])  # Integer division
            
            # Comparison operations (return 1 for true, 0 for false)
            if op == "LT": return ("Num", int(L[1] < R[1]))
            if op == "LE": return ("Num", int(L[1] <= R[1]))
            if op == "GT": return ("Num", int(L[1] > R[1]))
            if op == "GE": return ("Num", int(L[1] >= R[1]))
            if op == "EQ": return ("Num", int(L[1] == R[1]))
            if op == "NE": return ("Num", int(L[1] != R[1]))

        # Cannot fold - return operation with optimized operands
        return ("BinOp", op, L, R)

    # Leaf nodes (Num, Str, Var) - return unchanged
    return node
