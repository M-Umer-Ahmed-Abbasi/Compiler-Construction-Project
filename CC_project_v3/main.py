from Tokenizer import Tokenizer
from Syntax_Analyzer import Parser
from Semantic_Analyzer import SemanticAnalyzer
from Optimiser import constant_fold
from Tac import TACGenerator
from Vm import VM

def compile_and_run(code):
    print("\n=== TOKENS ===")
    tokens = Tokenizer(code).tokenize()
    for t in tokens:
        print(t)

    print("\n=== PARSING ===")
    parser = Parser(tokens)
    ast = parser.parse_program()
    print(ast)

    print("\n=== SEMANTIC ANALYSIS ===")
    sem = SemanticAnalyzer()
    sem.analyze(ast)
    sem.dump()

    print("\n=== SEMANTIC TREE ===")
    sem.print_semantic_tree(ast)

    print("\n=== AST BEFORE OPTIMIZATION ===")
    print(ast)

    print("\n=== OPTIMIZER (constant folding) ===")
    opt_ast = constant_fold(ast)
    print(opt_ast)

    print("\n=== TAC ===")
    tac = TACGenerator()
    tac.generate(opt_ast)
    for c in tac.code:
        print(c)

    print("\n=== EXECUTE ===")
    vm = VM(tac.code)
    result = vm.run()
    if result is not None:
        print("OUTPUT:", result)

def run_input():
    print("Enter your code. Blank line to finish:")
    lines = []
    while True:
        l = input()
        if l.strip() == "":
            break
        lines.append(l)
    compile_and_run("\n".join(lines))

def run_examples():
    for name in ["fib.calc", "string.calc", "add.calc", "fact.calc"]:
        try:
            print(f"\n--- Running {name} ---")
            code = open("examples/" + name).read()
            compile_and_run(code)
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    print("1) run examples  2) enter code")
    c = input("Select: ")
    if c == "1":
        run_examples()
    else:
        run_input()
