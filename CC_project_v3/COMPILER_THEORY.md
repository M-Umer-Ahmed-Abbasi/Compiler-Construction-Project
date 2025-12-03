# Calc Language - Compiler Theory Documentation

## Table of Contents
1. [Grammar Overview](#grammar-overview)
2. [Context Free Grammar (CFG)](#context-free-grammar)
3. [Extended Backus-Naur Form (EBNF)](#extended-backus-naur-form)
4. [Deterministic Finite Automaton (DFA)](#deterministic-finite-automaton)
5. [Token Definitions](#token-definitions)
6. [Semantic Rules](#semantic-rules)
7. [Token Table Example](#token-table-example)
8. [Parse Trees](#parse-trees)
9. [Symbol Table](#symbol-table)
10. [Semantic Trees](#semantic-trees)
11. [Three-Address Code](#three-address-code)
12. [Directed Acyclic Graph (DAG)](#directed-acyclic-graph)
13. [Parsing Examples](#parsing-examples)
14. [Reflection](#reflection)

---

## Grammar Overview

### Language Name: **Calc**

### Purpose and Design Goals

**Calc** is an educational programming language designed to demonstrate fundamental compiler construction principles while maintaining practical utility. The language serves as a bridge between theoretical computer science concepts and real-world programming language implementation.

#### Primary Purpose
- **Educational Tool**: Teach compiler design, parsing theory, and language implementation
- **Demonstration Platform**: Illustrate key concepts including lexical analysis, syntax analysis, semantic analysis, optimization, and code generation
- **Research Testbed**: Experiment with language features and compiler optimizations

#### Language Characteristics

**Paradigm**: Imperative, procedural programming with first-class functions

**Type System**:
- Dynamically typed with implicit type inference
- Two primitive types: `number` (integer) and `string`
- Type checking performed during semantic analysis

**Key Features**:
1. **Functions**: First-class functions with parameters and return values
2. **Control Flow**: If-else conditionals and while loops
3. **Expressions**: Arithmetic and comparison operations with proper precedence
4. **Recursion**: Full support for recursive function calls
5. **Scope**: Lexical scoping with nested function scopes
6. **I/O**: Built-in print function for output

#### Design Philosophy

**Simplicity**: Minimal syntax to focus on core compiler concepts
- No complex type declarations
- Straightforward statement structure
- Clean, readable syntax inspired by JavaScript/C

**Completeness**: Despite simplicity, the language is Turing-complete
- Can express any computable function
- Supports iteration (while loops) and recursion
- Allows arbitrary nesting of control structures

**Pedagogical Value**: Each language feature maps to important compiler concepts
- Variables → Symbol tables and scope management
- Expressions → Operator precedence and AST construction
- Functions → Activation records and calling conventions
- Control flow → Control flow graphs and jump instructions
- Types → Type inference and checking

#### Language Capabilities

**What Calc Can Do**:
- ✅ Perform arithmetic calculations
- ✅ Manipulate strings (concatenation)
- ✅ Define and call functions (including recursion)
- ✅ Implement algorithms (sorting, searching, mathematical computations)
- ✅ Use conditional logic and loops
- ✅ Manage variable scopes

**Example Programs**:
- Fibonacci sequence (recursive and iterative)
- Factorial calculation
- String processing
- Mathematical computations

#### Grammar Design Principles

The Calc grammar follows these principles:

1. **Unambiguous**: Every valid program has exactly one parse tree
2. **LL(1) Compatible**: Parsable with one token lookahead (recursive descent)
3. **Left-Recursion Free**: Enables top-down parsing
4. **Operator Precedence**: Enforced through grammar stratification
5. **Minimal**: Only essential constructs, no syntactic sugar

#### Comparison to Other Languages

| Feature | Calc | JavaScript | Python | C |
|---------|------|------------|--------|---|
| Type System | Dynamic | Dynamic | Dynamic | Static |
| Functions | ✓ | ✓ | ✓ | ✓ |
| Recursion | ✓ | ✓ | ✓ | ✓ |
| Loops | while | while, for | while, for | while, for |
| Objects | ✗ | ✓ | ✓ | ✗ |
| Arrays | ✗ | ✓ | ✓ | ✓ |
| Complexity | Low | High | Medium | Medium |

---

## Context Free Grammar (CFG)

### Complete Unambiguous Grammar

This grammar is designed to be **unambiguous** with proper operator precedence and associativity. Left recursion has been eliminated to enable top-down (LL) parsing.

#### Program Structure

```
1.  Program      → StmtList EOF
2.  StmtList     → Stmt StmtList | ε
3.  Stmt         → FuncDef | IfStmt | WhileStmt | PrintStmt | ReturnStmt | AssignStmt | ExprStmt
4.  ExprStmt     → Expr ;
```

#### Function Definitions

```
5.  FuncDef      → function id ( ParamList ) Block
6.  ParamList    → Params | ε
7.  Params       → id ParamsTail
8.  ParamsTail   → , id ParamsTail | ε
9.  Block        → { StmtList }
```

#### Control Flow Statements

```
10. IfStmt       → if ( Expr ) Block ElsePart
11. ElsePart     → else Block | ε
12. WhileStmt    → while ( Expr ) Block
```

#### Simple Statements

```
13. PrintStmt    → print ( Expr ) ;
14. ReturnStmt   → return Expr ;
15. AssignStmt   → id = Expr ;
```

#### Expressions (with precedence levels)

**Level 1: Comparison (lowest precedence)**
```
16. Expr         → Comparison
17. Comparison   → AddExpr CompTail
18. CompTail     → CompOp AddExpr | ε
19. CompOp       → < | <= | > | >= | == | !=
```

**Level 2: Addition/Subtraction**
```
20. AddExpr      → MulExpr AddTail
21. AddTail      → AddOp MulExpr AddTail | ε
22. AddOp        → + | -
```

**Level 3: Multiplication/Division (higher precedence)**
```
23. MulExpr      → UnaryExpr MulTail
24. MulTail      → MulOp UnaryExpr MulTail | ε
25. MulOp        → * | /
```

**Level 4: Unary and Primary (highest precedence)**
```
26. UnaryExpr    → Primary
27. Primary      → num | string | id | Call | ( Expr )
28. Call         → id ( ArgList )
29. ArgList      → Args | ε
30. Args         → Expr ArgsTail
31. ArgsTail     → , Expr ArgsTail | ε
```

### Grammar Properties

**Terminals (26 total):**
- **Keywords (6):** `function`, `if`, `else`, `while`, `print`, `return`
- **Identifiers & Literals (3):** `id`, `num`, `string`
- **Operators (12):** `+`, `-`, `*`, `/`, `<`, `<=`, `>`, `>=`, `==`, `!=`, `=`
- **Delimiters (7):** `(`, `)`, `{`, `}`, `;`, `,`, `EOF`

**Non-terminals (26 total):**
`Program`, `StmtList`, `Stmt`, `ExprStmt`, `FuncDef`, `ParamList`, `Params`, `ParamsTail`, `Block`, `IfStmt`, `ElsePart`, `WhileStmt`, `PrintStmt`, `ReturnStmt`, `AssignStmt`, `Expr`, `Comparison`, `CompTail`, `CompOp`, `AddExpr`, `AddTail`, `AddOp`, `MulExpr`, `MulTail`, `MulOp`, `UnaryExpr`, `Primary`, `Call`, `ArgList`, `Args`, `ArgsTail`

**Start Symbol:** `Program`

### Key Grammar Features

1. **Unambiguous:** Each construct has exactly one derivation
2. **Left-recursion free:** Suitable for recursive descent (LL) parsing
3. **Operator precedence:** Enforced through grammar stratification
   - Comparison: lowest (Level 1)
   - Addition/Subtraction: medium (Level 2)
   - Multiplication/Division: high (Level 3)
   - Primary expressions: highest (Level 4)
4. **Left-associative:** All binary operators associate left-to-right
   - Example: `a + b + c` parses as `(a + b) + c`
5. **Dangling else resolved:** `else` binds to nearest `if`

---

## Extended Backus-Naur Form (EBNF)

```ebnf
Program      ::= Stmt*
Stmt         ::= FuncDef | IfStmt | WhileStmt | PrintStmt | ReturnStmt | AssignStmt | Expr ';'
FuncDef      ::= 'function' id '(' [id (',' id)*] ')' Block
Block        ::= '{' Stmt* '}'
IfStmt       ::= 'if' '(' Expr ')' Block ['else' Block]
WhileStmt    ::= 'while' '(' Expr ')' Block
PrintStmt    ::= 'print' '(' Expr ')' ';'
ReturnStmt   ::= 'return' Expr ';'
AssignStmt   ::= id '=' Expr ';'
Expr         ::= Comparison
Comparison   ::= Term [CompOp Term]
CompOp       ::= '<' | '<=' | '>' | '>=' | '==' | '!='
Term         ::= Factor [('+' | '-') Factor]*
Factor       ::= Primary [('*' | '/') Primary]*
Primary      ::= num | string | id | Call | '(' Expr ')'
Call         ::= id '(' [Expr (',' Expr)*] ')'
```

---

## Deterministic Finite Automaton (DFA)

### DFA for Complete Language Constructs

This section presents two DFAs:
1. **Lexical DFA**: For tokenization (recognizing individual tokens)
2. **Syntactic DFA**: For recognizing complete statements (assignment, loops, functions)

---

### 1. Lexical DFA (Token Recognition)

#### States and Transitions

**States:**
- **S0**: Start state
- **S1**: Identifier/Keyword (accepting)
- **S2**: Number (accepting)
- **S3**: String in progress
- **S4**: String complete (accepting)
- **S5**: Potential two-char operator (<, >, =, !)
- **S6**: Two-character operator (accepting)
- **S7**: Single-character operator (accepting)
- **S8**: Delimiter (accepting)
- **S_TRAP**: Error/trap state (non-accepting)

#### Complete Transition Table

| Current State | Input Class | Next State | Action |
|---------------|-------------|------------|--------|
| **S0** | letter, _ | S1 | Start identifier |
| **S0** | digit | S2 | Start number |
| **S0** | " | S3 | Start string |
| **S0** | <, >, =, ! | S5 | Potential 2-char op |
| **S0** | +, -, *, / | S7 | Single-char op |
| **S0** | (, ), {, }, ;, , | S8 | Delimiter |
| **S0** | whitespace | S0 | Skip |
| **S0** | other | S_TRAP | Error |
| **S1** | letter, digit, _ | S1 | Continue identifier |
| **S1** | other | **ACCEPT** | End identifier/keyword |
| **S2** | digit | S2 | Continue number |
| **S2** | other | **ACCEPT** | End number |
| **S3** | any except " | S3 | Continue string |
| **S3** | " | S4 | End string |
| **S4** | any | **ACCEPT** | String complete |
| **S5** | = | S6 | Two-char operator |
| **S5** | other | **ACCEPT** | Single-char operator |
| **S6** | any | **ACCEPT** | Two-char op complete |
| **S7** | any | **ACCEPT** | Operator complete |
| **S8** | any | **ACCEPT** | Delimiter complete |
| **S_TRAP** | any | S_TRAP | Stay in error |

#### Transition Diagram (Lexical DFA)

```
                    letter/_
              ┌──────────────┐
              │              ↓
              │         ┌────────┐
              │         │   S1   │ ──other──→ ACCEPT(ID/KEYWORD)
              │         └────────┘
              │              ↑
              │              └── letter/digit/_
              │
              │         digit
              │         ┌────────┐
              │         │   S2   │ ──other──→ ACCEPT(NUMBER)
              │         └────────┘
              │              ↑
              │              └── digit
              │
         ┌────┴────┐
         │   S0    │──"──→ [S3] ──any except "──→ [S3]
         │ (START) │         │
         └────┬────┘         └──"──→ [S4] ──→ ACCEPT(STRING)
              │
              │    <,>,=,!
              ├──────────→ [S5] ──=──→ [S6] ──→ ACCEPT(<=,>=,==,!=)
              │              │
              │              └──other──→ ACCEPT(<,>,=,!)
              │
              │    +,-,*,/
              ├──────────→ [S7] ──→ ACCEPT(OPERATOR)
              │
              │    (,),{,},;,,
              ├──────────→ [S8] ──→ ACCEPT(DELIMITER)
              │
              │    whitespace
              └──────────→ [S0] (loop back)
              │
              │    other
              └──────────→ [S_TRAP] ──any──→ [S_TRAP]
                           (ERROR)
```

---

### 2. Syntactic DFA (Statement Recognition)

This DFA recognizes complete language constructs like assignments, loops, and function definitions.

#### DFA for Assignment Statement: `id = expr ;`

**States:**
- **A0**: Start
- **A1**: Seen identifier
- **A2**: Seen `=`
- **A3**: Seen expression
- **A4**: Seen `;` (ACCEPT)
- **A_TRAP**: Error state

**Transitions:**

| State | Input | Next State | Notes |
|-------|-------|------------|-------|
| A0 | id | A1 | Identifier found |
| A0 | other | A_TRAP | Error |
| A1 | = | A2 | Assignment operator |
| A1 | other | A_TRAP | Expected = |
| A2 | expr | A3 | Expression (recursive) |
| A2 | other | A_TRAP | Expected expression |
| A3 | ; | A4 | Statement complete |
| A3 | other | A_TRAP | Expected ; |
| A4 | - | **ACCEPT** | Assignment complete |

```
[A0] ──id──→ [A1] ──=──→ [A2] ──expr──→ [A3] ──;──→ [A4]
  │            │           │              │         (ACCEPT)
  └──other─→ TRAP       TRAP           TRAP
```

#### DFA for While Loop: `while ( expr ) { stmts }`

**States:**
- **W0**: Start
- **W1**: Seen `while`
- **W2**: Seen `(`
- **W3**: Seen expression
- **W4**: Seen `)`
- **W5**: Seen `{`
- **W6**: Seen statements
- **W7**: Seen `}` (ACCEPT)
- **W_TRAP**: Error state

**Transitions:**

| State | Input | Next State | Notes |
|-------|-------|------------|-------|
| W0 | while | W1 | Keyword found |
| W0 | other | W_TRAP | Not a while loop |
| W1 | ( | W2 | Open paren |
| W1 | other | W_TRAP | Expected ( |
| W2 | expr | W3 | Condition expression |
| W2 | other | W_TRAP | Expected expression |
| W3 | ) | W4 | Close paren |
| W3 | other | W_TRAP | Expected ) |
| W4 | { | W5 | Open brace |
| W4 | other | W_TRAP | Expected { |
| W5 | stmts | W6 | Loop body (recursive) |
| W5 | ε | W6 | Empty body allowed |
| W6 | } | W7 | Close brace |
| W6 | other | W_TRAP | Expected } |
| W7 | - | **ACCEPT** | While loop complete |

```
[W0] ─while→ [W1] ─(→ [W2] ─expr→ [W3] ─)→ [W4] ─{→ [W5] ─stmts→ [W6] ─}→ [W7]
  │            │        │          │         │        │           │         (ACCEPT)
  └─other→ TRAP      TRAP       TRAP      TRAP     TRAP        TRAP
```

#### DFA for Function Definition: `function id ( params ) { body }`

**States:**
- **F0**: Start
- **F1**: Seen `function`
- **F2**: Seen function name
- **F3**: Seen `(`
- **F4**: Seen parameters
- **F5**: Seen `)`
- **F6**: Seen `{`
- **F7**: Seen function body
- **F8**: Seen `}` (ACCEPT)
- **F_TRAP**: Error state

**Transitions:**

| State | Input | Next State | Notes |
|-------|-------|------------|-------|
| F0 | function | F1 | Keyword found |
| F0 | other | F_TRAP | Not a function |
| F1 | id | F2 | Function name |
| F1 | other | F_TRAP | Expected identifier |
| F2 | ( | F3 | Open paren |
| F2 | other | F_TRAP | Expected ( |
| F3 | params | F4 | Parameter list |
| F3 | ε | F4 | No parameters |
| F4 | ) | F5 | Close paren |
| F4 | other | F_TRAP | Expected ) |
| F5 | { | F6 | Open brace |
| F5 | other | F_TRAP | Expected { |
| F6 | stmts | F7 | Function body |
| F6 | ε | F7 | Empty body |
| F7 | } | F8 | Close brace |
| F7 | other | F_TRAP | Expected } |
| F8 | - | **ACCEPT** | Function complete |

```
[F0] ─function→ [F1] ─id→ [F2] ─(→ [F3] ─params→ [F4] ─)→ [F5] ─{→ [F6] ─stmts→ [F7] ─}→ [F8]
  │               │        │       │           │         │        │          │         (ACCEPT)
  └─other→ TRAP TRAP     TRAP    TRAP       TRAP      TRAP     TRAP       TRAP
```

#### Combined Statement DFA

This DFA recognizes any valid statement by branching based on the first token:

```
                    ┌─ id ──→ [Assignment DFA] ──→ ACCEPT(Assignment)
                    │
                    ├─ while ──→ [While DFA] ──→ ACCEPT(While)
                    │
                    ├─ if ──→ [If DFA] ──→ ACCEPT(If)
                    │
       [S0] ────────┼─ function ──→ [Function DFA] ──→ ACCEPT(Function)
      (START)       │
                    ├─ print ──→ [Print DFA] ──→ ACCEPT(Print)
                    │
                    ├─ return ──→ [Return DFA] ──→ ACCEPT(Return)
                    │
                    └─ other ──→ [TRAP] (Syntax Error)
```

### DFA Properties

1. **Deterministic**: Each state has exactly one transition for each input symbol
2. **Complete**: All possible inputs are handled (including error cases)
3. **Accepting States**: Clearly marked for each construct
4. **Trap States**: Non-accepting error states for invalid inputs
5. **Composable**: Smaller DFAs combine to recognize complete programs

### Example: Recognizing `a = 5;`

**State Trace (Assignment DFA):**
```
State: A0, Input: id(a)     → Transition to A1
State: A1, Input: =(=)      → Transition to A2
State: A2, Input: expr(5)   → Transition to A3
State: A3, Input: ;(;)      → Transition to A4 (ACCEPT)
Result: ACCEPTED as Assignment Statement
```

### Example: Recognizing `while (i < 10) { i = i + 1; }`

**State Trace (While DFA):**
```
State: W0, Input: while     → Transition to W1
State: W1, Input: (         → Transition to W2
State: W2, Input: expr(i<10)→ Transition to W3
State: W3, Input: )         → Transition to W4
State: W4, Input: {         → Transition to W5
State: W5, Input: stmt(...)  → Transition to W6
State: W6, Input: }         → Transition to W7 (ACCEPT)
Result: ACCEPTED as While Loop
```

---

### 3. Combined Complete DFA (Unified System)

This section presents a **unified DFA** that combines lexical and syntactic analysis into a single comprehensive automaton for recognizing complete Calc programs.

#### Combined DFA States

The combined DFA has **50+ states** organized into functional groups:

**Lexical States (L0-L8):**
- L0: Lexical start
- L1: Identifier/Keyword
- L2: Number
- L3: String in progress
- L4: String complete
- L5: Potential two-char operator
- L6: Two-char operator
- L7: Single-char operator
- L8: Delimiter

**Program Structure States (P0-P2):**
- P0: Program start
- P1: Statement list
- P2: Program complete (ACCEPT)

**Assignment States (A0-A4):**
- A0: Assignment start
- A1: Identifier seen
- A2: Assignment operator seen
- A3: Expression evaluated
- A4: Assignment complete (ACCEPT)

**While Loop States (W0-W7):**
- W0: While start
- W1: 'while' keyword seen
- W2: '(' seen
- W3: Condition evaluated
- W4: ')' seen
- W5: '{' seen
- W6: Loop body processed
- W7: While complete (ACCEPT)

**If Statement States (I0-I8):**
- I0: If start
- I1: 'if' keyword seen
- I2: '(' seen
- I3: Condition evaluated
- I4: ')' seen
- I5: '{' seen
- I6: Then block processed
- I7: Else block processed (optional)
- I8: If complete (ACCEPT)

**Function Definition States (F0-F8):**
- F0: Function start
- F1: 'function' keyword seen
- F2: Function name seen
- F3: '(' seen
- F4: Parameters processed
- F5: ')' seen
- F6: '{' seen
- F7: Function body processed
- F8: Function complete (ACCEPT)

**Expression States (E0-E5):**
- E0: Expression start
- E1: Primary expression
- E2: Binary operator seen
- E3: Right operand evaluated
- E4: Function call '(' seen
- E5: Expression complete (ACCEPT)

**Error State:**
- TRAP: Error state (non-accepting)

#### Complete Transition Table

This table shows the combined DFA transitions for all major constructs:

| Current State | Input Symbol/Token | Next State | Action/Semantic Rule |
|---------------|-------------------|------------|---------------------|
| **Program Level** | | | |
| P0 | function | F0 | Start function definition |
| P0 | while | W0 | Start while loop |
| P0 | if | I0 | Start if statement |
| P0 | id | A0 | Start assignment/call |
| P0 | print | PRINT0 | Start print statement |
| P0 | return | RET0 | Start return statement |
| P0 | EOF | P2 | Program complete (ACCEPT) |
| P0 | other | TRAP | Syntax error |
| P1 | Stmt | P1 | Continue statement list |
| P1 | EOF | P2 | End of program (ACCEPT) |
| **Assignment** | | | |
| A0 | id | A1 | Store identifier |
| A1 | = | A2 | Assignment operator |
| A2 | Expr | A3 | Evaluate expression |
| A3 | ; | A4 | Assignment complete (ACCEPT) |
| A4 | - | P1 | Return to statement list |
| **While Loop** | | | |
| W0 | while | W1 | While keyword recognized |
| W1 | ( | W2 | Open condition |
| W2 | Expr | W3 | Evaluate condition |
| W3 | ) | W4 | Close condition |
| W4 | { | W5 | Open loop body |
| W5 | StmtList | W6 | Process statements |
| W6 | } | W7 | Close loop body (ACCEPT) |
| W7 | - | P1 | Return to statement list |
| **If Statement** | | | |
| I0 | if | I1 | If keyword recognized |
| I1 | ( | I2 | Open condition |
| I2 | Expr | I3 | Evaluate condition |
| I3 | ) | I4 | Close condition |
| I4 | { | I5 | Open then block |
| I5 | StmtList | I6 | Process then statements |
| I6 | } | I7 | Close then block |
| I7 | else | I5 | Start else block (reuse) |
| I7 | other | I8 | No else (ACCEPT) |
| I8 | - | P1 | Return to statement list |
| **Function Definition** | | | |
| F0 | function | F1 | Function keyword |
| F1 | id | F2 | Function name |
| F2 | ( | F3 | Open parameters |
| F3 | ParamList | F4 | Process parameters |
| F3 | ) | F5 | No parameters |
| F4 | ) | F5 | Close parameters |
| F5 | { | F6 | Open function body |
| F6 | StmtList | F7 | Process body |
| F7 | } | F8 | Close function (ACCEPT) |
| F8 | - | P1 | Return to statement list |
| **Expression Evaluation** | | | |
| E0 | num | E1 | Number literal |
| E0 | string | E1 | String literal |
| E0 | id | E1 | Variable reference |
| E0 | ( | E0 | Parenthesized expr (recurse) |
| E1 | +, -, *, / | E2 | Binary operator |
| E1 | <, <=, >, >=, ==, != | E2 | Comparison operator |
| E1 | ( | E4 | Function call |
| E1 | other | E5 | Expression complete (ACCEPT) |
| E2 | Expr | E3 | Right operand |
| E3 | - | E5 | Binary op complete (ACCEPT) |
| E4 | ArgList | E3 | Process arguments |
| E4 | ) | E5 | No arguments (ACCEPT) |
| **Lexical Analysis** | | | |
| L0 | letter, _ | L1 | Start identifier |
| L0 | digit | L2 | Start number |
| L0 | " | L3 | Start string |
| L0 | <, >, =, ! | L5 | Potential 2-char op |
| L0 | +, -, *, / | L7 | Single-char operator |
| L0 | (, ), {, }, ;, , | L8 | Delimiter |
| L0 | whitespace | L0 | Skip whitespace |
| L0 | other | TRAP | Lexical error |
| L1 | letter, digit, _ | L1 | Continue identifier |
| L1 | other | TOKEN | Emit ID/KEYWORD token |
| L2 | digit | L2 | Continue number |
| L2 | other | TOKEN | Emit NUMBER token |
| L3 | any except " | L3 | Continue string |
| L3 | " | L4 | End string |
| L4 | - | TOKEN | Emit STRING token |
| L5 | = | L6 | Two-char operator |
| L5 | other | TOKEN | Emit single-char op token |
| L6 | - | TOKEN | Emit two-char op token |
| L7 | - | TOKEN | Emit operator token |
| L8 | - | TOKEN | Emit delimiter token |
| **Error Handling** | | | |
| TRAP | any | TRAP | Stay in error state |

#### Combined DFA Diagram

```
                                    ┌─────────────────────────────────┐
                                    │      PROGRAM LEVEL (P0)         │
                                    └──────────┬──────────────────────┘
                                               │
                    ┌──────────────────────────┼──────────────────────────┐
                    │                          │                          │
                    ▼                          ▼                          ▼
            ┌───────────────┐         ┌───────────────┐         ┌───────────────┐
            │  ASSIGNMENT   │         │  WHILE LOOP   │         │  IF STATEMENT │
            │   (A0-A4)     │         │   (W0-W7)     │         │   (I0-I8)     │
            └───────┬───────┘         └───────┬───────┘         └───────┬───────┘
                    │                         │                         │
                    │                         │                         │
         id → A1 → = → A2 → Expr → A3 → ; → A4 (ACCEPT)
                                               │
                    while → W1 → ( → W2 → Expr → W3 → ) → W4 → { → W5
                                                                    │
                                                            StmtList → W6 → } → W7 (ACCEPT)
                                               │
                    if → I1 → ( → I2 → Expr → I3 → ) → I4 → { → I5
                                                                 │
                                                         StmtList → I6 → } → I7
                                                                              │
                                                                    ┌─────────┴─────────┐
                                                                    │                   │
                                                                  else                other
                                                                    │                   │
                                                                   I5                  I8 (ACCEPT)
                    │
                    ▼
            ┌───────────────┐
            │   FUNCTION    │
            │   (F0-F8)     │
            └───────┬───────┘
                    │
    function → F1 → id → F2 → ( → F3 → ParamList → F4 → ) → F5 → { → F6
                                                                        │
                                                                StmtList → F7 → } → F8 (ACCEPT)
                    │
                    ▼
            ┌───────────────┐
            │  EXPRESSION   │
            │   (E0-E5)     │
            └───────┬───────┘
                    │
         ┌──────────┼──────────┐
         │          │          │
        num       string       id
         │          │          │
         └──────────┴──────────┘
                    │
                   E1 ──op──→ E2 ──Expr──→ E3 ──→ E5 (ACCEPT)
                    │
                   E1 ──(──→ E4 ──ArgList──→ E3 ──→ E5 (ACCEPT)

                    │
                    ▼
            ┌───────────────┐
            │    LEXICAL    │
            │   (L0-L8)     │
            └───────┬───────┘
                    │
         L0 ──letter──→ L1 ──letter/digit──→ L1 ──other──→ TOKEN(ID)
         L0 ──digit──→ L2 ──digit──→ L2 ──other──→ TOKEN(NUM)
         L0 ──"──→ L3 ──any──→ L3 ──"──→ L4 ──→ TOKEN(STR)
         L0 ──<>=!──→ L5 ──=──→ L6 ──→ TOKEN(OP2)
                       │
                       └──other──→ TOKEN(OP1)

                    │
                    ▼
            ┌───────────────┐
            │     TRAP      │
            │    (ERROR)    │
            └───────────────┘
```

#### State Count Summary

| Category | State Count | Purpose |
|----------|-------------|---------|
| Lexical Analysis | 9 states | Token recognition |
| Program Structure | 3 states | Top-level program |
| Assignment | 5 states | Variable assignment |
| While Loop | 8 states | Loop construct |
| If Statement | 9 states | Conditional branching |
| Function Definition | 9 states | Function declarations |
| Expression | 6 states | Expression evaluation |
| Print Statement | 5 states | Output statements |
| Return Statement | 4 states | Function returns |
| Error Handling | 1 state | Error recovery |
| **Total** | **59 states** | **Complete language** |

#### DFA Properties

1. **Deterministic**: Exactly one transition per (state, input) pair
2. **Complete**: All inputs handled (including errors)
3. **Hierarchical**: Lexical → Syntactic → Semantic layers
4. **Composable**: Sub-DFAs combine into complete recognizer
5. **Accepting States**: 13 accepting states for different constructs
6. **Error Recovery**: Single trap state for all errors

#### Example: Complete Recognition of `a = 5;`

**Full State Trace:**
```
Phase 1: Lexical Analysis
  L0 + 'a' → L1 (identifier start)
  L1 + letter/digit → L1 (continue)
  L1 + whitespace → TOKEN(IDENTIFIER, "a")
  
  L0 + '=' → L5 (potential 2-char op)
  L5 + whitespace → TOKEN(ASSIGN, "=")
  
  L0 + '5' → L2 (number start)
  L2 + digit → L2 (continue)
  L2 + ';' → TOKEN(NUMBER, "5")
  
  L0 + ';' → L8 (delimiter)
  L8 → TOKEN(SEMICOL, ";")

Phase 2: Syntactic Analysis
  P0 + IDENTIFIER → A0 (start assignment)
  A0 + id("a") → A1 (identifier stored)
  A1 + ASSIGN → A2 (assignment operator)
  A2 + Expr(5) → A3 (expression evaluated)
  A3 + SEMICOL → A4 (ACCEPT - assignment complete)
  A4 → P1 (return to statement list)
  P1 + EOF → P2 (ACCEPT - program complete)

Result: ACCEPTED as valid Calc program
```

This combined DFA provides a complete formal specification for recognizing all valid Calc programs from character input to program acceptance.


---

## Token Definitions

### Token Types and Regular Expressions

| Token Type | Regex Pattern | Example |
|------------|---------------|---------|
| KEYWORD_FUNCTION | `function` | `function` |
| KEYWORD_IF | `if` | `if` |
| KEYWORD_ELSE | `else` | `else` |
| KEYWORD_WHILE | `while` | `while` |
| KEYWORD_PRINT | `print` | `print` |
| KEYWORD_RETURN | `return` | `return` |
| IDENTIFIER | `[a-zA-Z_][a-zA-Z0-9_]*` | `count`, `sum_total`, `_temp` |
| NUMBER | `[0-9]+` | `42`, `0`, `1234` |
| STRING | `"[^"]*"` | `"Hello"`, `"world!"` |
| PLUS | `\+` | `+` |
| MINUS | `-` | `-` |
| MULTIPLY | `\*` | `*` |
| DIVIDE | `/` | `/` |
| LT | `<` | `<` |
| LE | `<=` | `<=` |
| GT | `>` | `>` |
| GE | `>=` | `>=` |
| EQ | `==` | `==` |
| NE | `!=` | `!=` |
| ASSIGN | `=` | `=` |
| LPAREN | `\(` | `(` |
| RPAREN | `\)` | `)` |
| LBRACE | `\{` | `{` |
| RBRACE | `\}` | `}` |
| SEMICOL | `;` | `;` |
| COMMA | `,` | `,` |
| WHITESPACE | `[ \t\n\r]+` | (ignored) |
| EOF | (end of input) | - |

---

## Semantic Rules

### Production Rules with Attributes

Using **S-attributed** (synthesized) and **L-attributed** (inherited + synthesized) definitions:

#### 1. Expression Evaluation (S-attributed)

```
Expr → Comparison
    Expr.val = Comparison.val
    Expr.type = Comparison.type

Comparison → Term₁ CompOp Term₂
    Comparison.val = eval(Term₁.val, CompOp.op, Term₂.val)
    Comparison.type = int
    {semantic check: Term₁.type == Term₂.type}

Comparison → Term
    Comparison.val = Term.val
    Comparison.type = Term.type

Term → Factor₁ TermOp Factor₂
    Term.val = eval(Factor₁.val, TermOp.op, Factor₂.val)
    Term.type = Factor₁.type
    {semantic check: Factor₁.type == Factor₂.type}

Term → Factor
    Term.val = Factor.val
    Term.type = Factor.type

Factor → Primary₁ FactorOp Primary₂
    Factor.val = eval(Primary₁.val, FactorOp.op, Primary₂.val)
    Factor.type = Primary₁.type
    {semantic check: Primary₁.type == Primary₂.type}

Factor → Primary
    Factor.val = Primary.val
    Factor.type = Primary.type

Primary → num
    Primary.val = num.lexval
    Primary.type = int

Primary → string
    Primary.val = string.lexval
    Primary.type = string

Primary → id
    Primary.val = lookup(id.lexeme)
    Primary.type = typeof(id.lexeme)
    {semantic check: id.lexeme in symbol_table}
```

#### 2. Assignment Statement (L-attributed)

```
AssignStmt → id = Expr ;
    AssignStmt.inh = current_scope
    {semantic action: 
        if id.lexeme not in symbol_table:
            insert(id.lexeme, Expr.type, current_scope)
        else:
            check_type(id.lexeme, Expr.type)
        update_value(id.lexeme, Expr.val)
    }
```

#### 3. Function Definition (L-attributed)

```
FuncDef → function id ( ParamList ) Block
    FuncDef.inh = current_scope
    {semantic action:
        new_scope = create_scope(parent=current_scope)
        insert_function(id.lexeme, ParamList.types, new_scope)
        Block.inh = new_scope
    }

ParamList → id ParamList'
    ParamList.types = [id.type] + ParamList'.types
    {semantic action:
        insert_param(id.lexeme, id.type, current_scope)
    }
```

#### 4. Type Checking Rules

```
Semantic Rules:
1. All variables must be declared before use
2. Function calls must match function signature (name and arity)
3. Binary operations require compatible types:
   - Arithmetic (+, -, *, /): both operands must be int
   - String concatenation (+): both operands must be string
   - Comparison (<, <=, >, >=, ==, !=): both operands same type
4. Return statement must be inside a function
5. Function parameters shadow outer scope variables
```

---

## Token Table Example

### Sample Input
```javascript
a = 5;
print(a + 3);
```

### Token Table

| Token # | Token Type | Lexeme | Line | Column |
|---------|------------|--------|------|--------|
| 1 | IDENTIFIER | `a` | 1 | 1 |
| 2 | ASSIGN | `=` | 1 | 3 |
| 3 | NUMBER | `5` | 1 | 5 |
| 4 | SEMICOL | `;` | 1 | 6 |
| 5 | KEYWORD_PRINT | `print` | 2 | 1 |
| 6 | LPAREN | `(` | 2 | 6 |
| 7 | IDENTIFIER | `a` | 2 | 7 |
| 8 | PLUS | `+` | 2 | 9 |
| 9 | NUMBER | `3` | 2 | 11 |
| 10 | RPAREN | `)` | 2 | 12 |
| 11 | SEMICOL | `;` | 2 | 13 |
| 12 | EOF | - | 2 | 14 |

---

## Parse Trees

### Example 1: Concrete Syntax Tree (CST)

**Input:** `a = 2 + 3;`

```
                    Program
                       │
                    StmtList
                       │
                    Stmt
                       │
                  AssignStmt
                  /    |    \
                 /     |     \
               id      =    Expr ;
               │            │
              "a"        Comparison
                            │
                          Term
                         /  |  \
                        /   |   \
                    Factor TermOp Factor
                      │      │      │
                   Primary   +   Primary
                      │            │
                     num          num
                      │            │
                     "2"          "3"
```

### Example 1: Abstract Syntax Tree (AST)

**Input:** `a = 2 + 3;`

```
                  Program
                     │
                  Assign
                  /     \
                 /       \
               Var      BinOp
                │       /  |  \
               "a"     /   |   \
                     Num PLUS Num
                      │       │
                      2       3
```

### Example 2: Concrete Syntax Tree (CST) with Function

**Input:** `function add(x, y) { return x + y; }`

```
                         Program
                            │
                         StmtList
                            │
                          Stmt
                            │
                         FuncDef
                    /    /    |    \    \
                   /    /     |     \    \
            function  id  ( ParamList ) Block
                      │       │          │
                    "add"     │          │
                              │          │
                          ParamList'    { StmtList }
                          /    |   \         │
                         /     |    \        │
                       id   ParamList'      Stmt
                       │        │            │
                      "x"       │        ReturnStmt
                                │        /    |    \
                            ParamList' return Expr ;
                            /    |   \        │
                           /     |    \    Comparison
                          ,     id    ε      │
                               "y"         Term
                                          /  |  \
                                         /   |   \
                                     Factor TermOp Factor
                                       │      │      │
                                    Primary   +   Primary
                                       │            │
                                      id           id
                                       │            │
                                      "x"          "y"
```

### Example 2: Abstract Syntax Tree (AST) with Function

**Input:** `function add(x, y) { return x + y; }`

```
                    Program
                       │
                    FuncDef
                   /   |    \
                  /    |     \
              "add" ["x","y"] Block
                                │
                             Return
                                │
                              BinOp
                             /  |  \
                            /   |   \
                          Var PLUS Var
                           │        │
                          "x"      "y"
```

---

## Symbol Table

### Example for Factorial Program

**Input:**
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
print(fact(5));
```

### Symbol Table Structure

#### Global Scope (Scope 0)

| Name | Type | Kind | Scope | Defined At |
|------|------|------|-------|------------|
| `fact` | function(int)→int | function | 0 | line 1 |

#### Function `fact` Scope (Scope 1)

| Name | Type | Kind | Scope | Defined At |
|------|------|------|-------|------------|
| `n` | int | parameter | 1 | line 1 |
| `res` | int | local | 1 | line 2 |
| `i` | int | local | 1 | line 3 |

### Type Checking Log

```
Line 1: Define function 'fact' with 1 parameter
Line 2: Assign to 'res' (type: int) - variable declared
Line 3: Assign to 'i' (type: int) - variable declared
Line 4: While condition: i <= n (int <= int) ✓
Line 5: Assignment: res = res * i (int = int * int) ✓
Line 6: Assignment: i = i + 1 (int = int + int) ✓
Line 8: Return res (type: int) ✓
Line 10: Call fact(5) - argument types match ✓
```

---

## Semantic Trees (Annotated Parse Trees)

### Example 1: Annotated Parse Tree for `a = 2 + 3;`

```
                  AssignStmt
                  /    |    \
                 /     |     \
               id      =    Expr ;
          .lexeme="a"       │
                         Comparison
                         .val=5
                         .type=int
                            │
                          Term
                         .val=5
                         .type=int
                         /  |  \
                        /   |   \
                    Factor TermOp Factor
                   .val=2   .op=+  .val=3
                   .type=int      .type=int
                      │              │
                   Primary        Primary
                   .val=2         .val=3
                   .type=int      .type=int
                      │              │
                     num            num
                  .lexval=2      .lexval=3
```

**Attribute Evaluation (Bottom-Up):**
1. `num₁.lexval = 2` → `Primary₁.val = 2, Primary₁.type = int`
2. `num₂.lexval = 3` → `Primary₂.val = 3, Primary₂.type = int`
3. `Factor₁.val = 2, Factor₁.type = int`
4. `Factor₂.val = 3, Factor₂.type = int`
5. `TermOp.op = PLUS`
6. `Term.val = eval(2, +, 3) = 5, Term.type = int`
7. `Comparison.val = 5, Comparison.type = int`
8. `Expr.val = 5, Expr.type = int`
9. Insert/Update symbol table: `a → 5 (int)`

### Example 2: Annotated Parse Tree for `if (x < 5) { y = 1; }`

```
                        IfStmt
                    /     |      \
                   /      |       \
                 if   ( Expr )   Block
                  .inh=scope0      │
                         │      .inh=scope0
                    Comparison      │
                    .val=?       StmtList
                    .type=int       │
                    /    |    \    Stmt
                   /     |     \    │
                Term₁  CompOp  Term₂  AssignStmt
               .val=?   .op=<  .val=5  /   |   \
               .type=int      .type=int id  =  Expr ;
                  │                    .lexeme="y"  │
               Primary              .inh=scope0  Comparison
               .val=?                            .val=1
               .type=int                         .type=int
                  │                                 │
                 id                              Primary
            .lexeme="x"                          .val=1
            .syn=lookup("x")                     .type=int
                                                    │
                                                   num
                                                .lexval=1
```

**Attribute Flow (L-attributed):**
- **Inherited attributes (.inh):** Flow down from parent to children (scope information)
- **Synthesized attributes (.val, .type, .syn):** Flow up from children to parent (computed values)

---

## Three-Address Code (TAC)

### Example: Factorial Function

**Source Code:**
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
print(fact(5));
```

### Generated TAC

```
0:  func fact
1:  n = p0                    // Parameter assignment
2:  res = 1                   // res = 1
3:  i = 1                     // i = 1
4:  label L0                  // while loop start
5:  t0 = i <= n              // Condition: i <= n
6:  ifFalse t0 goto L1       // Exit loop if false
7:  t1 = res * i             // res * i
8:  res = t1                 // res = res * i
9:  t2 = i + 1               // i + 1
10: i = t2                   // i = i + 1
11: goto L0                  // Loop back
12: label L1                 // Loop exit
13: return res               // Return res
14: endfunc
15: t3 = call fact, [5]      // Call fact(5)
16: print t3                 // Print result
```

### TAC Instruction Format

| Instruction | Format | Example | Description |
|-------------|--------|---------|-------------|
| assign | `dest = value` | `x = 5` | Assignment |
| binop | `dest = left op right` | `t0 = a + b` | Binary operation |
| call | `dest = call func, [args]` | `t1 = call f, [x, y]` | Function call |
| return | `return value` | `return x` | Return from function |
| label | `label L` | `label L0` | Jump target |
| goto | `goto L` | `goto L0` | Unconditional jump |
| ifFalse | `ifFalse cond goto L` | `ifFalse t0 goto L1` | Conditional jump |
| print | `print value` | `print x` | Output |
| func | `func name` | `func add` | Function start |
| endfunc | `endfunc` | `endfunc` | Function end |

---

## Directed Acyclic Graph (DAG)

### Example: Expression Optimization

**Source Expression:**
```javascript
a = b + c;
d = b + c;
e = d * 2;
```

**Initial TAC (Unoptimized):**
```
t0 = b + c
a = t0
t1 = b + c        // Redundant computation
d = t1
t2 = d * 2
e = t2
```

### DAG Representation

```
        =           =           =
        │           │           │
        a           d           e
         \         /             \
          \       /               \
           \     /                 *
            \   /                 / \
             \ /                 /   \
              +                 d     2
             / \
            /   \
           b     c
```

**Nodes:**
- `b`, `c`, `2`: Leaf nodes (variables/constants)
- `+`: Binary operation node (b + c)
- `*`: Binary operation node (d * 2)
- `a`, `d`, `e`: Assignment targets

**Optimized TAC (After Common Subexpression Elimination):**
```
t0 = b + c
a = t0
d = t0            // Reuse t0 instead of recomputing
t1 = d * 2
e = t1
```

### DAG Construction Algorithm

1. For each TAC instruction:
   - If operands exist as nodes, use them
   - If operation exists with same operands, reuse that node
   - Otherwise, create new node
2. Identify common subexpressions (nodes with multiple parents)
3. Generate optimized code by traversing DAG

---

## Parsing Examples

### Top-Down Parsing (LL Parsing)

**Input:** `a = 5;`

**Grammar (Simplified):**
```
1. Stmt → AssignStmt
2. AssignStmt → id = Expr ;
3. Expr → num
```

**Parse Steps (Leftmost Derivation):**

```
Step 1: Stmt
        ↓ (apply rule 1)
Step 2: AssignStmt
        ↓ (apply rule 2)
Step 3: id = Expr ;
        ↓ (match 'a', apply rule 3)
Step 4: a = num ;
        ↓ (match '5')
Step 5: a = 5 ;
        ↓ (match ';')
Step 6: a = 5;  ✓ (Accept)
```

**Parsing Table (Predictive Parser):**

|  | id | = | num | ; | $ |
|--|----|----|-----|---|---|
| **Stmt** | Stmt → AssignStmt | - | - | - | - |
| **AssignStmt** | AssignStmt → id = Expr ; | - | - | - | - |
| **Expr** | - | - | Expr → num | - | - |

**Parse Stack Trace:**

| Stack | Input | Action |
|-------|-------|--------|
| `$ Stmt` | `a = 5 ; $` | Apply Stmt → AssignStmt |
| `$ AssignStmt` | `a = 5 ; $` | Apply AssignStmt → id = Expr ; |
| `$ ; Expr = id` | `a = 5 ; $` | Match id |
| `$ ; Expr =` | `= 5 ; $` | Match = |
| `$ ; Expr` | `5 ; $` | Apply Expr → num |
| `$ ; num` | `5 ; $` | Match num |
| `$ ;` | `; $` | Match ; |
| `$` | `$` | Accept ✓ |

### Bottom-Up Parsing (LR Parsing)

**Input:** `a = 5;`

**Grammar:**
```
1. Stmt → AssignStmt
2. AssignStmt → id = Expr ;
3. Expr → num
```

**Parse Steps (Rightmost Derivation in Reverse):**

```
Step 1: a = 5 ;
        ↓ (reduce num to Expr using rule 3)
Step 2: a = Expr ;
        ↓ (reduce id = Expr ; to AssignStmt using rule 2)
Step 3: AssignStmt
        ↓ (reduce AssignStmt to Stmt using rule 1)
Step 4: Stmt  ✓ (Accept)
```

**LR Parsing Table (Simplified):**

| State | id | = | num | ; | $ | Stmt | AssignStmt | Expr |
|-------|----|----|-----|---|---|------|------------|------|
| 0 | s2 | - | - | - | - | 1 | - | - |
| 1 | - | - | - | - | acc | - | - | - |
| 2 | - | s3 | - | - | - | - | - | - |
| 3 | - | - | s4 | - | - | - | - | - |
| 4 | - | - | - | s5 | - | - | - | 3 |
| 5 | - | - | - | - | r2 | - | 6 | - |
| 6 | - | - | - | - | r1 | - | - | - |

**Parse Stack Trace:**

| Stack | Input | Action |
|-------|-------|--------|
| `0` | `a = 5 ; $` | Shift 2 (id) |
| `0 id 2` | `= 5 ; $` | Shift 3 (=) |
| `0 id 2 = 3` | `5 ; $` | Shift 4 (num) |
| `0 id 2 = 3 num 4` | `; $` | Reduce by Expr → num |
| `0 id 2 = 3 Expr 5` | `; $` | Shift 5 (;) |
| `0 id 2 = 3 Expr 5 ; 6` | `$` | Reduce by AssignStmt → id = Expr ; |
| `0 AssignStmt 7` | `$` | Reduce by Stmt → AssignStmt |
| `0 Stmt 1` | `$` | Accept ✓ |

---

## Reflection

### What I Learned from This Compiler Project

Building this compiler from scratch has been an incredibly enriching experience that deepened my understanding of programming languages and computer science fundamentals. Here are the key insights I gained:

**1. The Power of Abstraction**
I learned how complex high-level constructs like functions and loops can be systematically broken down into simpler representations. The journey from source code → tokens → AST → TAC → machine execution showed me how abstraction layers work together to bridge the gap between human-readable code and machine execution.

**2. Importance of Formal Grammars**
Defining a Context-Free Grammar forced me to think precisely about language syntax. I discovered that ambiguity in grammar leads to parsing conflicts, and designing an unambiguous grammar requires careful consideration of operator precedence and associativity. The distinction between concrete and abstract syntax trees became clear—CSTs preserve all syntactic details while ASTs focus on semantic structure.

**3. State Machines Are Everywhere**
Implementing the DFA for tokenization taught me how finite automata elegantly solve pattern recognition problems. The transition table approach made the tokenizer both efficient and maintainable. This reinforced my understanding of regular languages and their limitations.

**4. Semantic Analysis Is Critical**
Type checking and scope management are not just academic exercises—they catch real errors before runtime. Building the symbol table and implementing scope rules showed me why statically-typed languages can prevent entire classes of bugs. The distinction between L-attributed and S-attributed grammars helped me understand when information flows up versus down the parse tree.

**5. Optimization Matters**
Creating the DAG for common subexpression elimination demonstrated how compilers can automatically improve code efficiency. I learned that optimization is a balance between compilation time and runtime performance, and even simple optimizations like constant folding can have significant impact.

**6. Debugging Compiler Bugs Is Unique**
When my recursive functions hung infinitely, I had to debug the debugger itself. This meta-level debugging taught me systematic problem-solving: examining intermediate representations (TAC), tracing execution flow, and isolating the exact transformation stage where bugs occur.

**7. The Beauty of Intermediate Representations**
Three-Address Code struck the perfect balance between high-level semantics and low-level execution. It's simple enough to generate from ASTs yet expressive enough to represent complex control flow. This taught me why real compilers use multiple IRs (LLVM IR, JVM bytecode, etc.).

**8. Parsing Techniques Have Trade-offs**
Implementing both top-down (LL) and bottom-up (LR) parsing showed me their respective strengths. Top-down parsing is intuitive and easy to hand-code (recursive descent), while bottom-up parsing is more powerful and handles a larger class of grammars. Understanding FIRST/FOLLOW sets and LR parsing tables deepened my appreciation for parser generators like Yacc/Bison.

**9. Virtual Machines Bridge Theory and Practice**
Building the VM to execute TAC instructions showed me how interpreters work. The concept of an environment (symbol table at runtime), program counter, and instruction dispatch loop are fundamental to understanding how code actually runs.

**10. Documentation and Testing Are Essential**
Creating comprehensive documentation with CFGs, DFAs, and examples forced me to truly understand every component. Writing test cases for edge cases (recursion, nested scopes, type mismatches) revealed bugs I wouldn't have found otherwise.

This project transformed my understanding of compilers from abstract theory to concrete implementation. I now appreciate the elegance of compiler design and the decades of research that have produced the tools we use daily. Most importantly, I learned that building a compiler is not just about translating code—it's about understanding the fundamental nature of computation itself.

---

### What I Will Improve

While this compiler successfully implements core functionality, there are several areas where I plan to enhance and extend it:

#### 1. Language Features

**Type System Enhancements:**
- Add more data types: boolean, float, arrays, objects/structs
- Implement explicit type declarations and type annotations
- Add type inference for more complex expressions
- Support union types and optional types

**Control Flow:**
- Implement `for` loops with proper iterator support
- Add `break` and `continue` statements for loop control
- Implement `switch/case` statements for multi-way branching
- Add exception handling with `try/catch/finally`

**Advanced Functions:**
- Support closures and lambda expressions
- Implement higher-order functions (map, filter, reduce)
- Add default parameter values
- Support variable-length argument lists (varargs)
- Implement function overloading

#### 2. Optimization Improvements

**Current Limitation:** Only constant folding is implemented.

**Planned Optimizations:**
- **Constant Propagation:** Track constant values through assignments
- **Dead Code Elimination:** Remove unreachable code and unused variables
- **Loop Optimizations:**
  - Loop-invariant code motion
  - Loop unrolling for small, fixed iterations
  - Strength reduction (replace expensive operations with cheaper ones)
- **Peephole Optimization:** Local instruction-level improvements
- **Common Subexpression Elimination:** Extend beyond basic blocks
- **Register Allocation:** Implement graph coloring for efficient register usage
- **Inline Expansion:** Inline small functions to reduce call overhead

#### 3. Error Handling and Diagnostics

**Current Limitation:** Basic error messages with limited context.

**Improvements:**
- **Better Error Messages:**
  - Show line and column numbers for all errors
  - Display the offending line with a caret (^) pointing to the error
  - Provide suggestions for common mistakes (e.g., "Did you mean 'while'?")
- **Error Recovery:** Continue parsing after errors to report multiple issues
- **Warnings:** Add warning system for suspicious code (unused variables, unreachable code)
- **Semantic Error Details:** More specific type mismatch messages

#### 4. Code Generation

**Current Limitation:** Interprets TAC directly; no native code generation.

**Planned Additions:**
- **Target Multiple Backends:**
  - x86-64 assembly generation
  - ARM assembly for mobile/embedded
  - WebAssembly for browser execution
  - LLVM IR for leveraging LLVM's optimization infrastructure
- **Bytecode Compiler:** Generate compact bytecode for faster interpretation
- **JIT Compilation:** Just-in-time compilation for hot code paths

#### 5. Advanced Semantic Analysis

**Planned Features:**
- **Flow Analysis:**
  - Definite assignment analysis (ensure variables are initialized)
  - Reachability analysis (detect unreachable code)
  - Null safety analysis
- **Lifetime Analysis:** Track object lifetimes for memory safety
- **Escape Analysis:** Determine if objects escape their scope
- **Taint Analysis:** Track data flow for security

#### 6. Developer Tools

**IDE Support:**
- Language Server Protocol (LSP) implementation for:
  - Auto-completion
  - Go-to-definition
  - Find references
  - Hover documentation
  - Syntax highlighting
- **Debugger:** Interactive debugger with breakpoints, step execution, and variable inspection
- **Profiler:** Performance profiling to identify bottlenecks
- **Formatter:** Automatic code formatting tool

#### 7. Standard Library

**Current Limitation:** Only `print()` is built-in.

**Planned Standard Library:**
- **I/O Operations:** File reading/writing, console input
- **String Manipulation:** substring, split, join, regex
- **Math Functions:** sqrt, pow, trigonometric functions
- **Data Structures:** List, Set, Map, Queue, Stack
- **Utility Functions:** sorting, searching, filtering

#### 8. Testing and Quality

**Improvements:**
- **Comprehensive Test Suite:**
  - Unit tests for each compiler phase
  - Integration tests for end-to-end compilation
  - Regression tests to prevent bug reintroduction
  - Fuzzing to discover edge cases
- **Benchmarking:** Performance benchmarks to track optimization effectiveness
- **Code Coverage:** Ensure all code paths are tested

#### 9. Documentation

**Enhancements:**
- **Language Specification:** Formal specification document
- **API Documentation:** Auto-generated API docs from code comments
- **Tutorial Series:** Step-by-step guides for language features
- **Example Programs:** Comprehensive example library
- **Compiler Internals Guide:** Deep dive into implementation details

#### 10. Performance

**Optimization Goals:**
- **Faster Compilation:**
  - Parallel parsing for independent modules
  - Incremental compilation (only recompile changed files)
  - Caching of intermediate results
- **Faster Execution:**
  - Implement more aggressive optimizations
  - Profile-guided optimization (PGO)
  - Adaptive optimization based on runtime behavior

#### 11. Modularity and Packages

**Planned Features:**
- **Module System:** Import/export functionality for code organization
- **Package Manager:** Dependency management and package distribution
- **Namespaces:** Prevent naming conflicts in large projects

#### 12. Concurrency

**Future Additions:**
- **Async/Await:** Asynchronous programming support
- **Threads:** Multi-threading with proper synchronization
- **Channels:** Message passing for concurrent communication
- **Parallel Constructs:** Parallel loops and map operations

---

### Conclusion

This compiler project has been a transformative learning experience, providing deep insights into language design, formal methods, and software engineering. The improvements outlined above represent a roadmap for evolving this educational compiler into a more feature-complete and production-ready system. Each enhancement will deepen my understanding of advanced compiler techniques and modern programming language features.

The journey from a simple calculator language to a robust, optimized compiler is ongoing, and I'm excited to continue exploring the fascinating world of compiler construction.
