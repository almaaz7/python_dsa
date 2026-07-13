s = "abciiidef"
k = 3
vowels = "aeiou"

current_vowels = sum(1 for char in s[:k] if char in vowels)
max_vowel_count = current_vowels

for i in range(k,len(s)):
    if s[i] in vowels:
        current_vowels += 1

    if s[i-k] in vowels:
        current_vowels -= 1

    max_vowel_count = max(current_vowels, max_vowel_count)

print(max_vowel_count)
        