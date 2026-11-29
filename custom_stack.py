def is_valid_parentheses(s: str) -> bool:
    """
    Return whether (), {}, and [] are balanced using a stack.

    Opening brackets are pushed; each closing bracket must match the most
    recent opening bracket. Non-bracket characters are ignored.
    """
    opening_to_closing = {"(": ")", "[": "]", "{": "}"}
    closing_brackets = set(opening_to_closing.values())
    stack = []

    for character in s:
        if character in opening_to_closing:
            stack.append(character)
        elif character in closing_brackets:
            if not stack or opening_to_closing[stack.pop()] != character:
                return False

    return not stack
