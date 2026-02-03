import logging
logging.getLogger('ply.yacc').addHandler(logging.NullHandler())


from lexer import lexer
from parser import parser, syntax_error_occurred
import parser as myparser

def validate_go_syntax(code):
    """
    Validate Golang syntax and return whether it's accepted or rejected
    """
    try:
        # Reset the error flag
        myparser.syntax_error_occurred = False
        result = parser.parse(code, lexer=lexer)
        if result and not myparser.syntax_error_occurred:
            return "Accepted"
        else:
            return "Rejected"
    except Exception as e:
        return f"Rejected: {str(e)}"



def test_go_examples():
    """Test various Golang code examples"""
    
    test_cases = [
        # Valid examples
        ("""
package main
import "fmt"
func main() {
    var x int = 10
    if x > 5 {
        return true
    }
}
""", "Valid function with if statement"),

        ("""
package main
var count int = 0
func increment() {
    count = count + 1
}
""", "Valid variable and function"),

        ("""
package main
func calculate(a int, b int) int {
    for i := 0; i < 10; i = i + 1 {
        if i % 2 == 0 {
            return i
        }
    }
    return -1
}
""", "Valid function with for and if"),

        # Invalid examples
        ("""
package main
func test() {
    if x > 5 { 
    // Missing closing brace
""", "Invalid - missing brace"),

        ("""
package main
var x int = 
// Missing value
""", "Invalid - incomplete declaration")
    ]

    print("Golang Syntax Validation Tests:")
    print("=" * 50)
    
    for i, (code, description) in enumerate(test_cases, 1):
        result = validate_go_syntax(code)
        print(f"Test {i}: {description}")
        print(f"Result: {result}")
        print("-" * 30)

if __name__ == "__main__":
    # Test with examples
    # test_go_examples()
    
    # Interactive mode
    print("Interactive Golang Syntax Validator")
    print("To quit, just type 'exit' and press Ctrl+Z.")
    
    while True: # NEW: Outer loop to keep running
        print("\n--- Enter Golang Code ---")
        try:
            code_lines = []
            while True:
                try:
                    line = input()
                    code_lines.append(line)
                except EOFError:
                    break # Stops reading lines for this block
            
            code = '\n'.join(code_lines)
            
            # NEW: Check for exit command
            if code.strip().lower() == 'exit':
                print("\nExiting...")
                break # Exits the outer 'while True' loop
            
            if code.strip():
                result = validate_go_syntax(code)
                print(f"\nResult: {result}")
            else:
                # This happens if you just press Ctrl+D on a blank input
                print("No code provided. Ready for next input.")
                
        except KeyboardInterrupt:
            print("\nInterrupted. Type 'exit' and Ctrl+D to quit.")