# Pick one question from timed_challenge.txt
# Paste the question as a comment below
# Set a timer for 30 minutes and complete the question!

def is_balanced(symbols):
    stack = []
    matching_pairs = {')': '(', ']': '[', '}': '{'}
    
    for char in symbols:
        if char in '([{':
            # Opening bracket - push to stack
            stack.append(char)
        elif char in ')]}':
            # Closing bracket - check if it matches the top of stack
            if not stack or stack[-1] != matching_pairs[char]:
                return False
            stack.pop()

# If stack is empty, all brackets were matched well
    return len(stack) == 0

if __name__ == "__main__":
    test_cases = [
        "{[()]}",      # True
        "{[(])}",      # False  
        "((()))",      # True
        "((())",       # False
        "",            # True (empty string is balanced)
        "[]{}()",      # True
        "[{()}]",      # True
        "[{)]}"        # False
    ]
    
    for test in test_cases:
        result = is_balanced(test)
        print(f"Input: '{test}' -> Output: {result}")