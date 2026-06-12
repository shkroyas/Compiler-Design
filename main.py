# Run this code block to test the program and show sample outputs
def check_valid(s: str) -> bool:
    # Check for invalid characters
    for ch in s:
        if ch not in ('a', 'b', 'e'):
            return False

    # Handle epsilon (e = empty string)
    if len(s) == 1 and s[0] == 'e':
        return False  # epsilon is invalid for this language

    # Normal case
    if len(s) < 2:
        return False

    start = s[0]
    end = s[-1]

    if (start == 'a' and end == 'b') or (start == 'b' and end == 'a'):
        return True

    return False

# Test the program with various inputs
test_strings = ["ab", "ba", "aab", "bba", "aaab", "bbba", "a", "b", "abc", "ae", "eb", "e", "aba", "bab"]

print("=" * 50)
print("Regular Expression Validator")
print("RE: (a(a+b)*b) + (b(a+b)*a)")
print("=" * 50)
print(f"{'Input String':<15} {'Status':<10}")
print("-" * 30)

for test in test_strings:
    result = "VALID" if check_valid(test) else "INVALID"
    print(f"{test:<15} {result:<10}")
print("=" * 50)