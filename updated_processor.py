def sanitize_string(s):
    """Remove special characters, handling edge cases"""
    # Handle None and non-string inputs
    if s is None:
        return ""
    if not isinstance(s, str):
        return ""
    # Remove special characters
    return ''.join(c for c in s if c.isalnum() or c.isspace())

def parse_int_list(s):
    """Parse comma-separated integers, handling edge cases"""
    # Handle None
    if s is None:
        return []
    # Handle non-string inputs
    if not isinstance(s, str):
        return []
    # Handle empty string
    if not s.strip():
        return []
    
    result = []
    for item in s.split(','):
        item = item.strip()
        if item:  # Skip empty items
            try:
                result.append(int(item))
            except ValueError:
                # Skip invalid integers
                continue
    return result

def reverse_words(s):
    """Reverse words in a string, handling edge cases"""
    # Handle None
    if s is None:
        return ""
    # Handle non-string inputs
    if not isinstance(s, str):
        return ""
    # Handle empty string
    if not s.strip():
        return ""
    
    words = s.split()
    return ' '.join(reversed(words))

# Test the functions with basic inputs
if __name__ == "__main__":
    print("Testing sanitize_string:")
    print(sanitize_string("Hello! World@123"))
    print(f"With None: '{sanitize_string(None)}'")
    
    print("\nTesting parse_int_list:")
    print(parse_int_list("1,2,3,4"))
    print(f"With None: {parse_int_list(None)}")
    print(f"With empty: {parse_int_list('')}")
    
    print("\nTesting reverse_words:")
    print(reverse_words("Hello World"))
    print(f"With None: '{reverse_words(None)}'")
