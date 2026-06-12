# First, let's create a sample input file
sample_code = """
int main() {
    int x = 10;
    float y = 20.5;
    if (x <= y && x != 0) {
        x++;
    }
    return 0;
}
"""

with open("File.txt", "w") as f:
    f.write(sample_code)

print("Created File.txt with sample C code")
print("=" * 50)

# Now run the lexical analyzer
import sys

def is_operator2(a: str, b: str) -> bool:
    """Check if two characters form a valid two‑character operator."""
    op = a + b
    return op in ("==", "!=", "<=", ">=", "&&", "||", "++", "--")

def main():
    try:
        with open("File.txt", "r") as f:
            content = f.read()
    except FileNotFoundError:
        print("File not found")
        return

    n = len(content)
    i = 0

    # Print table header
    print("\n---------------------------------")
    print("| %-15s | %-12s |" % ("LEXEME", "TOKEN"))
    print("---------------------------------")

    while i < n:
        ch = content[i]

        # Skip whitespace
        if ch in " \t\n":
            i += 1
            continue

        # Identifier or keyword
        if ch.isalpha():
            start = i
            while i < n and (content[i].isalpha() or content[i].isdigit()):
                i += 1
            lexeme = content[start:i]
            if lexeme in ("int", "float", "char"):
                token = "KEYWORD"
                print("| %-15s | %-12s |" % (lexeme, token))
            else:
                token = "IDENTIFIER"
                print("| %-15s | %-12s |" % (lexeme, token))

        # Number
        elif ch.isdigit():
            start = i
            while i < n and content[i].isdigit():
                i += 1
            lexeme = content[start:i]
            print("| %-15s | %-12s |" % (lexeme, "NUMBER"))

        # Operator (including two‑character operators)
        elif ch in "+-*/%=<>!&|^":
            # Peek at next character
            if i + 1 < n and is_operator2(ch, content[i + 1]):
                lexeme = ch + content[i + 1]
                i += 2
            else:
                lexeme = ch
                i += 1
            print("| %-15s | %-15s |" % (lexeme, "OPERATOR"))

        # Delimiter
        elif ch in ";,()":
            lexeme = ch
            i += 1
            print("| %-15c | %-12s |" % (lexeme, "DELIMITER"))

        # Any other character (ignored by original)
        else:
            i += 1

    print("---------------------------------")

if __name__ == "__main__":
    main()