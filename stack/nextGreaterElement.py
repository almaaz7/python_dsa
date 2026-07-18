nums1 = [4,1,2]
nums2 = [1,3,4,2]

def nextGreaterElement(nums1, nums2):

    greater_map = {}
    stack = []

    for num in nums2:

        while stack and num > stack[-1]:

            smaller_num = stack.pop()

            greater_map[smaller_num] = num
        
        stack.append(num)

    print(greater_map)
    print(stack)

    return ""

print(nextGreaterElement(nums1,nums2))

