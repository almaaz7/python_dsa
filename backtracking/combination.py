def combination(n, k):
    result = []

    def backtrack(start, current):

        if len(current) == k:
            result.append(current.copy())
            return

        for i in range(start, n+1):
            current.append(i)
            backtrack(i+1, current)
            current.pop()

    backtrack(1, [])

    return result

print(combination(4,2))