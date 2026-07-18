s = "abbaca"

def removeDuplicates(s):
    stack = []

    for i in s:
        if stack and stack[-1] == i:
            stack.pop()
        else:
            stack.append(i)

    return "".join(stack)
        

print(removeDuplicates(s))