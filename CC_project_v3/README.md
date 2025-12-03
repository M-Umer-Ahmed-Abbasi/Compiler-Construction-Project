# Calc Compiler

A complete compiler implementation for the `.calc` programming language, featuring tokenization, parsing, semantic analysis, optimization, three-address code (TAC) generation, and virtual machine execution.

## Features

- **Recursive Functions**: Full support for recursive function calls
- **Control Flow**: If-else conditionals and while loops
- **Operations**: Arithmetic operations and string concatenation
- **Type Support**: Numbers and strings
- **Optimization**: Constant folding optimization pass

## Project Structure

```
CC_project_v3/
├── Tokenizer.py           # Lexical analysis - converts source code to tokens
├── Syntax_Analyzer.py     # Parser - builds Abstract Syntax Tree (AST)
├── Semantic_Analyzer.py   # Semantic analysis - type checking and validation
├── Optimiser.py           # Optimization pass - constant folding
├── Tac.py                 # Three-Address Code (TAC) generator
├── Vm.py                  # Virtual Machine - executes TAC instructions
├── main.py                # Main entry point for the compiler
└── examples/              # Example .calc programs
    ├── add.calc           # Simple arithmetic
    ├── string.calc        # String concatenation
    ├── fib.calc           # Recursive Fibonacci
    └── fact.calc          # Iterative factorial with while loop
```

## Language Syntax

### Variables and Assignment
```javascript
a = 5;
b = "Hello";
```

### Functions
```javascript
function add(x, y) {
  return x + y;
}
```

### Control Flow
```javascript
// If-else
if (n <= 1) {
  return n;
} else {
  return n * 2;
}

// While loop
i = 0;
while (i < 10) {
  i = i + 1;
}
```

### Built-in Functions
```javascript
print(value);  // Output a value
```

## Usage

### Run Examples
```bash
python main.py
```
Select option `1` to run all example programs.

### Run Custom Code
```bash
python main.py
```
Select option `2` and enter your code (blank line to finish).

### Programmatic Usage
```python
from Tokenizer import Tokenizer
from Syntax_Analyzer import Parser
from Semantic_Analyzer import SemanticAnalyzer
from Optimiser import constant_fold
from Tac import TACGenerator
from Vm import VM

code = """
function fib(n) {
  if (n <= 1) {
    return n;
  }
  return fib(n-1) + fib(n-2);
}
print(fib(5));
"""

# Compile
tokens = Tokenizer(code).tokenize()
ast = Parser(tokens).parse_program()
sem = SemanticAnalyzer()
sem.analyze(ast)
opt_ast = constant_fold(ast)
tac = TACGenerator()
tac.generate(opt_ast)

# Execute
vm = VM(tac.code)
result = vm.run()
```

## Example Programs

### Fibonacci (Recursive)
```javascript
function fib(n) {
  if (n <= 1) {
    return n;
  }
  return fib(n-1) + fib(n-2);
}
print(fib(2));  // Output: 1
```

### Factorial (Iterative with While Loop)
```javascript
function fact(n) {
  res = 1;
  i = 1;
  while (i <= n) {
    res = res * i;
    i = i + 1;
  }
  return res;
}
print(fact(5));  // Output: 120
```

### String Concatenation
```javascript
a = "Hello, ";
b = "world!";
c = a + b;
print(c);  // Output: Hello, world!
```

## Compiler Pipeline

1. **Tokenization** (`Tokenizer.py`): Converts source code into tokens
2. **Parsing** (`Syntax_Analyzer.py`): Builds an Abstract Syntax Tree (AST)
3. **Semantic Analysis** (`Semantic_Analyzer.py`): Validates types and semantics
4. **Optimization** (`Optimiser.py`): Performs constant folding
5. **TAC Generation** (`Tac.py`): Generates three-address code
6. **Execution** (`Vm.py`): Executes TAC on a virtual machine

## Requirements

- Python 3.6+

## License

Educational project for compiler design and implementation.
