
Go Language Parser (AFLL Project)
This project is a syntax validator for a custom subset of the Go programming language, built using the ply (Python Lex-Yacc) library.

It consists of three main files:

lexer.py: Defines the language's tokens.

parser.py: Defines the language's Context-Free Grammar (CFG).

main.py: A driver to run tests and an interactive validator.

Rules for Writing Valid Code
This parser validates a specific subset of Go. Real Go code may not work. To get your code "Accepted", you must follow these rules.

1. The 3 Most Important Rules
NO Parentheses on if or for: The parser will reject if (x > 10) or for (i := 0; ... ).

Correct: if x > 10 { ... }

Correct: for i := 0; i < 5; i = i + 1 { ... }

Semicolons (;) are OPTIONAL: Your grammar does not require semicolons at the end of statements.

Correct: x := 10

Correct: return -1

Negative Numbers Work: The parser understands unary minus.

Correct: x = -5

Correct: return -1

✅ Supported Constructs (The CFG)
Your parser is designed to accept the following syntax:

File & Data Structure
Packages: package main (Must be at the start)

Imports: import "fmt" (single) and import ("fmt" "math") (multi-line)

Function Declaration/Definition: func myFunc() { ... } (This parser handles the full function block).

Simple Data-Type Declaration: var x int = 10, var x string, var x bool.

Short Declaration: x := 10

Assignment: x = 5

Control Flow
Selection Statements: if x > 1 { ... } else if x == 0 { ... } else { ... } (This covers if, if-else, and nested if ladders).

for Loop (C-style): for i := 0; i < 10; i = i + 1 { ... }

for Loop (While-style): for x < 100 { ... }

for Loop (Infinite): for { ... }

return: return, return x, return 10, return -1

Expressions (The Building Blocks)
Arithmetic: +, -, *, /, %

Comparisons: ==, !=, <, >

Logic: &&, ||

Literals: 123 (Number), "hello" (String), true, false

Function Calls: myFunc(a, b)

Grouping: (a + b) * c (Parentheses are allowed in expressions)

❌ Unsupported Constructs (Not in CFG)
Your parser will "Reject" any code that uses the following syntax, as it is not part of your Context-Free Grammar:

++ or --: (e.g., i++). You must use i = i + 1.

Arrays or Slices: (e.g., x[0] or var x []int).

Lists, Tuples, Sets, Dictionaries: None of these complex data structures are supported.

Dot Notation / Package Calls: (e.g., fmt.Println("hi")).

Colons (:): (e.g., map[string]int).

switch statements.

do-while loops: (This construct does not exist in Go, and your parser does not implement it).

struct or interface definitions.

Notes on the Go Language
The list below describes features that are intentionally not part of the Go language itself. These are not limitations of your parser, but rather design choices of Go.

Classes and Inheritance: Go does not have class or extends keywords. It uses structs and interfaces, favoring composition over inheritance.

Exceptions (try...catch): Go has no try...catch blocks. Errors are handled explicitly by returning an (value, error) pair and checking if err != nil.

while or do-while Loops: Go has only one loop: for. It is flexible enough to replace while (e.g., for x < 10 { ... }) and do-while is not supported.

Ternary Operator (? :): Go does not have the condition ? true_val : false_val operator. You must use a full if/else block.

Function Overloading: You cannot define two functions with the same name in the same package, even if they have different parameters.

Default Function Arguments: All arguments must be passed explicitly; you cannot set a default value (e.g., func myFunc(a int, b int = 10) is not valid Go).