s = "cbaebabacd"
p = "abc"

def findanagram(s, p):

    if len(p) > len(s):
        return []

    p_count = [0] * 26
    window_count = [0] * 26
    result = []

    for char in p:
        p_count[ord(char) - ord('a')] += 1

    for right in range(len(s)):
        window_count[ord(s[right]) - ord('a')] += 1
        print(window_count)

        if right >= len(p):
            left_char = s[right - len(p)]
            print(left_char)
            window_count[ord(left_char) - ord('a')] -= 1
            print(window_count)

        if right >= len(p) - 1:
            if p_count == window_count:
                result.append(right - len(p) + 1)

    return result

print(findanagram(s,p))
    