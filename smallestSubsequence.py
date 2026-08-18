def smallestSubsequence(s):
    occurance = [0] * 26

    for i in s:
        asc_no = ord(i) - ord('a')
        occurance[asc_no] += 1

    ans = []
    for i in range(26):
        if occurance[i] > 0:
            ans.append(chr(i + ord('a')))

    return "".join(ans)

print(smallestSubsequence("cbacdcbc"))