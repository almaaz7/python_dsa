s = "y#fo##f"
t = "y#f#o##f"

def backspaceCompare(s,t):
    stack_s = []
    stack_t = []

    for char in s:
        if stack_s and char == "#":
            stack_s.pop()
        else:
            stack_s.append(char)

    for char in t:
        if stack_t and char == "#":
            stack_t.pop()
        else:
            if char == "#":
                continue
            stack_t.append(char)

    print(stack_s,stack_t)

    if stack_s == stack_t:
        return True
    else:
        return False

print(backspaceCompare(s,t))