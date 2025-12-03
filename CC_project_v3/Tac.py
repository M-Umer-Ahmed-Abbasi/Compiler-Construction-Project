"""
Three-Address Code (TAC) Generator Module
==========================================

This module generates Three-Address Code (TAC) from the optimized AST.
TAC is an intermediate representation that is closer to machine code
but still maintains some high-level structure.

Theory:
-------
- TAC is a linear sequence of instructions
- Each instruction has at most 3 addresses (operands)
- Simplifies code generation and optimization
- Common format: dest = operand1 op operand2

TAC Instruction Types:
----------------------
1. assign: dest = value
2. binop: dest = left op right
3. call: dest = call func, [args]
4. return: return value
5. label: label L (jump target)
6. goto: goto L (unconditional jump)
7. ifFalse: ifFalse cond goto L (conditional jump)
8. print: print value
9. func: func name (function start)
10. endfunc: endfunc (function end)

Temporary Variables:
--------------------
- Generated for intermediate results: t0, t1, t2, ...
- Each expression evaluation creates new temporaries
- Example: a + b * c becomes:
  t0 = b * c
  t1 = a + t0

Labels:
-------
- Used for control flow (if, while, function calls)
- Generated as: L0, L1, L2, ...
- Mark jump targets in the code

Control Flow Translation:
--------------------------
If statement:
    if (cond) { then } else { else }
    →
    evaluate cond to t0
    ifFalse t0 goto Lelse
    then code
    goto Lend
    label Lelse
    else code
    label Lend

While loop:
    while (cond) { body }
    →
    label Lstart
    evaluate cond to t0
    ifFalse t0 goto Lend
    body code
    goto Lstart
    label Lend
"""

class TACGenerator:
    """
    Generates Three-Address Code from an AST.
    
    Maintains lists of generated code, temporaries, and labels.
    """
    
    def __init__(self):
        """
        Initialize the TAC generator.
        
        code: List of TAC instructions (tuples)
        temp: Counter for temporary variables
        label: Counter for labels
        """
        self.code = []
        self.temp = 0
        self.label = 0

    def new_temp(self):
        """
        Generate a new temporary variable name.
        
        Returns:
            str: Temporary variable name (t0, t1, t2, ...)
        """
        t = f"t{self.temp}"
        self.temp += 1
        return t

    def new_label(self):
        """
        Generate a new label name.
        
        Returns:
            str: Label name (L0, L1, L2, ...)
        """
        L = f"L{self.label}"
        self.label += 1
        return L

    def generate(self, n):
        """
        Generate TAC for an AST node.
        
        Recursively traverses the AST and emits TAC instructions.
        
        Args:
            n (tuple): AST node
            
        Returns:
            str: Temporary variable or value holding the result (for expressions)
            None: For statements
        """
        tag = n[0]

        # Program: generate code for all statements
        if tag == "Program":
            for s in n[1]:
                self.generate(s)
            return

        # Function definition
        if tag == "FuncDef":
            name = n[1]
            params = n[2]
            self.code.append(("func", name))
            # Map parameters p0, p1, ... to actual parameter names
            for i, param in enumerate(params):
                self.code.append(("assign", param, f"p{i}"))
            self.generate(n[3])  # Generate body
            self.code.append(("endfunc",))
            return

        # Block: generate code for all statements
        if tag == "Block":
            for s in n[1]:
                self.generate(s)
            return

        # Assignment: id = expr
        if tag == "Assign":
            v = self.generate(n[2])  # Evaluate right-hand side
            self.code.append(("assign", n[1], v))
            return

        # Print statement
        if tag == "Print":
            v = self.generate(n[1])  # Evaluate argument
            self.code.append(("print", v))
            return

        # Return statement
        if tag == "Return":
            v = self.generate(n[1])  # Evaluate return value
            self.code.append(("return", v))
            return

        # If statement: if (cond) then [else]
        if tag == "If":
            cond = self.generate(n[1])  # Evaluate condition
            Lelse = self.new_label()
            Lend = self.new_label()

            self.code.append(("ifFalse", cond, Lelse))
            self.generate(n[2])  # Then block
            self.code.append(("goto", Lend))
            self.code.append(("label", Lelse))
            if n[3]:
                self.generate(n[3])  # Else block
            self.code.append(("label", Lend))
            return

        # While loop: while (cond) body
        if tag == "While":
            Lstart = self.new_label()
            Lend = self.new_label()

            self.code.append(("label", Lstart))
            cond = self.generate(n[1])  # Evaluate condition
            self.code.append(("ifFalse", cond, Lend))
            self.generate(n[2])  # Body
            self.code.append(("goto", Lstart))
            self.code.append(("label", Lend))
            return

        # Function call: fname(args)
        if tag == "Call":
            args = [self.generate(a) for a in n[2]]  # Evaluate arguments
            t = self.new_temp()
            self.code.append(("call", t, n[1], args))
            return t

        # Binary operation: left op right
        if tag == "BinOp":
            L = self.generate(n[2])  # Evaluate left operand
            R = self.generate(n[3])  # Evaluate right operand
            t = self.new_temp()
            self.code.append(("binop", t, L, n[1], R))
            return t

        # Number literal
        if tag == "Num": return n[1]
        
        # String literal (wrap in quotes for TAC)
        if tag == "Str": return '"' + n[1] + '"'
        
        # Variable reference
        if tag == "Var": return n[1]
