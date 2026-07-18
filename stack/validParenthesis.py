s = "]"

def isValid(s):

    stack = []
    for i in s:
        if i == "(" or i == "{" or i == "[":
            stack.append(i)
        elif not stack: return False
        else:
            if stack:
                if i == ")" and stack[-1] == "(":
                    stack.pop()
                elif i == "}" and stack[-1] == "{":
                    stack.pop()
                elif i == "]" and stack[-1] == "[":
                    stack.pop()
                else:
                    return False

    if stack:
        return False
    else:
        return True

print(isValid(s))

