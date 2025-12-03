"""
Virtual Machine Module - Execution Phase
=========================================

This module implements a stack-based virtual machine that executes
Three-Address Code (TAC) instructions.

Theory:
-------
- Interprets TAC instructions sequentially
- Maintains program counter (PC) for instruction sequencing
- Uses environment (symbol table) for variable storage
- Supports function calls with separate environments (scoping)
- Implements control flow via labels and jumps

VM Architecture:
----------------
1. Code: List of TAC instructions
2. Environment (env): Dictionary mapping variables to values
3. Program Counter (PC): Index of current instruction
4. Function Table (funcs): Maps function names to entry points

Execution Model:
----------------
- Fetch-decode-execute cycle
- PC points to current instruction
- Instructions modify environment and/or PC
- Execution continues until PC reaches end of code or return

Function Calls:
---------------
- Each call creates new environment (lexical scoping)
- Parameters passed as p0, p1, p2, ...
- Return value passed back to caller
- Old environment restored after call (stack-like behavior)

Control Flow:
-------------
- Labels mark jump targets
- goto: unconditional jump to label
- ifFalse: conditional jump (jump if condition is 0/false)
- Function calls: jump to function entry, return to call site
"""

class VM:
    """
    Virtual Machine for executing Three-Address Code.
    
    Implements an interpreter for TAC instructions with support for
    variables, functions, control flow, and I/O.
    """
    
    def __init__(self, code):
        """
        Initialize the virtual machine.
        
        Args:
            code (list): List of TAC instruction tuples
        """
        self.code = code          # TAC instruction list
        self.env = {}             # Environment: variable name → value
        self.funcs = {}           # Function table: name → entry point (PC)
        self.pc = 0               # Program counter
        
        # Initialize log file for debugging
        with open("vm_log.txt", "w") as f:
            f.write("VM Initialized\\n")

        # Pre-scan code to build function table
        # Maps function names to their entry points (line numbers)
        for i, c in enumerate(code):
            if c[0] == "func":
                self.funcs[c[1]] = i

    def log(self, msg):
        """
        Write a debug message to the log file.
        
        Args:
            msg (str): Message to log
        """
        with open("vm_log.txt", "a") as f:
            f.write(msg + "\\n")

    def eval(self, L, op, R):
        """
        Evaluate a binary operation.
        
        Args:
            L: Left operand (already unwrapped)
            op (str): Operator token (PLUS, MINUS, etc.)
            R: Right operand (already unwrapped)
            
        Returns:
            Result of the operation
            
        Supported operations:
            Arithmetic: +, -, *, / (integer division)
            Comparison: <, <=, >, >=, ==, != (return 1 for true, 0 for false)
        """
        # Arithmetic operations
        if op == "PLUS": return L + R
        if op == "MINUS": return L - R
        if op == "MULTIPLY": return L * R
        if op == "DIVIDE": return L // R  # Integer division

        # Comparison operations (return 1 for true, 0 for false)
        if op == "LT": return int(L < R)
        if op == "LE": return int(L <= R)
        if op == "GT": return int(L > R)
        if op == "GE": return int(L >= R)
        if op == "EQ": return int(L == R)
        if op == "NE": return int(L != R)

        raise Exception("Unknown op: " + op)

    def unwrap_value(self, v):
        """
        Unwrap a value - resolve variables and strip quotes from strings.
        
        Args:
            v: Value to unwrap (can be variable name, literal, or temp)
            
        Returns:
            Actual value (number or string)
            
        Process:
        1. If v is a variable name in environment, return its value
        2. If v is a string literal (quoted), strip quotes
        3. Otherwise, return v as-is (number or temp)
        """
        while isinstance(v, str):
            if v in self.env:
                # Variable reference - get its value
                v = self.env[v]
            elif v.startswith('"') and v.endswith('"'):
                # String literal - strip quotes
                return v[1:-1]
            else:
                # Not a variable or string - return as-is
                break
        return v

    def find_label(self, lbl):
        """
        Find the instruction index of a label.
        
        Args:
            lbl (str): Label name to find
            
        Returns:
            int: Instruction index of the label
            
        Raises:
            Exception: If label not found
        """
        for i, c in enumerate(self.code):
            if c[0] == "label" and c[1] == lbl:
                return i
        raise Exception("Label not found: " + lbl)

    def exec_call(self, fname, args):
        """
        Execute a function call.
        
        Creates new environment, executes function body, restores old environment.
        
        Args:
            fname (str): Function name
            args (list): Argument values (already unwrapped)
            
        Returns:
            Return value of the function (or None)
            
        Process:
        1. Save current PC and environment
        2. Create new environment with parameters (p0, p1, ...)
        3. Jump to function entry point
        4. Execute until return or endfunc
        5. Restore old environment and PC
        6. Return the function's return value
        """
        start = self.funcs[fname]  # Function entry point
        old_pc = self.pc           # Save caller's PC
        old_env = self.env.copy()  # Save caller's environment

        self.log(f"CALL {fname} args={args}")

        # Set up parameters in new environment
        for i, a in enumerate(args):
            self.env[f"p{i}"] = a

        # Jump to function body (skip "func" instruction)
        self.pc = start + 1
        ret = None

        # Execute function body until return or endfunc
        while True:
            instr = self.code[self.pc]
            if instr[0] == "return":
                # Return statement - get return value
                ret = self.env[instr[1]] if instr[1] in self.env else instr[1]
                break
            if instr[0] == "endfunc":
                # End of function without explicit return
                break
            # Execute one instruction
            self.run_single()
        
        self.log(f"RET {fname} val={ret}")
        
        # Restore caller's environment and PC
        self.env = old_env
        self.pc = old_pc
        return ret

    def run_single(self):
        """
        Execute a single TAC instruction (used within function calls).
        
        Handles all instruction types except top-level control flow.
        Advances PC appropriately for each instruction type.
        """
        instr = self.code[self.pc]
        op = instr[0]

        # Assignment: dest = value
        if op == "assign":
            self.env[instr[1]] = self.unwrap_value(instr[2])
            self.pc += 1

        # Binary operation: dest = left op right
        elif op == "binop":
            dest, L, op, R = instr[1:]
            L = self.unwrap_value(L)
            R = self.unwrap_value(R)
            self.env[dest] = self.eval(L, op, R)
            self.pc += 1

        # Function call: dest = call func, [args]
        # CRITICAL: This handler was missing, causing infinite loops in recursion
        elif op == "call":
            dest, fname, args = instr[1:]
            args = [self.unwrap_value(a) for a in args]
            ret = self.exec_call(fname, args)
            self.env[dest] = ret
            self.pc += 1

        # Unconditional jump: goto label
        elif op == "goto":
            self.pc = self.find_label(instr[1])

        # Conditional jump: ifFalse cond goto label
        elif op == "ifFalse":
            cond = self.unwrap_value(instr[1])
            if cond == 0:
                self.pc = self.find_label(instr[2])
            else:
                self.pc += 1

        # Label: (no operation, just a marker)
        elif op == "label":
            self.pc += 1

        # Return: (handled by exec_call, just advance PC here)
        elif op == "return":
            self.pc += 1

        # End of function: (handled by exec_call, just advance PC here)
        elif op == "endfunc":
            self.pc += 1

    def run(self):
        """
        Execute the entire TAC program.
        
        Main execution loop for top-level code (outside functions).
        
        Returns:
            Return value if program ends with return, None otherwise
            
        Process:
        1. Start at PC = 0
        2. Fetch instruction at PC
        3. Execute instruction (may modify PC)
        4. Repeat until PC reaches end of code
        """
        while self.pc < len(self.code):
            instr = self.code[self.pc]
            op = instr[0]

            # Function definition: skip function body
            if op == "func":
                # Skip to endfunc
                while self.code[self.pc][0] != "endfunc":
                    self.pc += 1
                self.pc += 1  # Skip endfunc

            # End of function: skip (shouldn't reach here in top-level code)
            elif op == "endfunc":
                self.pc += 1

            # Assignment: dest = value
            elif op == "assign":
                self.env[instr[1]] = self.unwrap_value(instr[2])
                self.pc += 1

            # Print: output value
            elif op == "print":
                v = self.unwrap_value(instr[1])
                print(v)
                self.pc += 1

            # Binary operation: dest = left op right
            elif op == "binop":
                dest, L, op, R = instr[1:]
                L = self.unwrap_value(L)
                R = self.unwrap_value(R)
                self.env[dest] = self.eval(L, op, R)
                self.pc += 1

            # Function call: dest = call func, [args]
            elif op == "call":
                dest, fname, args = instr[1:]
                args = [self.unwrap_value(a) for a in args]
                ret = self.exec_call(fname, args)
                self.env[dest] = ret
                self.pc += 1

            # Unconditional jump: goto label
            elif op == "goto":
                self.pc = self.find_label(instr[1])

            # Conditional jump: ifFalse cond goto label
            elif op == "ifFalse":
                cond = self.unwrap_value(instr[1])
                if cond == 0:
                    self.pc = self.find_label(instr[2])
                else:
                    self.pc += 1

            # Label: (no operation, just a marker)
            elif op == "label":
                self.pc += 1

            # Return: exit program with return value
            elif op == "return":
                return self.unwrap_value(instr[1])

        return None
