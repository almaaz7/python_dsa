# def lengthOfLongestSubstring(s):
#     char_set = []
#     left = 0
#     max_length = 0

#     for right in range(len(s)):
#         while s[right] in char_set:
#             char_set.remove(s[left])
#             left += 1

#         char_set.append(s[right])

#         max_length = max(max_length, len(char_set))
    
#     return max_length

def lengthOfLongestSubstring(s):
    # Dictionary to store the most recent index of each character
    char_index_map = {}
    left = 0
    max_length = 0

    for right in range(len(s)):
        current_char = s[right]
        
        # If we've seen this character BEFORE, and it's INSIDE our current window
        if current_char in char_index_map and char_index_map[current_char] >= left:
            # Teleport the left pointer to the right of the duplicate
            left = char_index_map[current_char] + 1
            
        # Update the dictionary with the character's new/current index
        char_index_map[current_char] = right
        
        # Update our max length
        max_length = max(max_length, right - left + 1)

    return max_length

print(lengthOfLongestSubstring('abcabcbb'))