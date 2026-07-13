nums = [2,4,6,1,8]
k = 3

window_sum = sum(nums[:k])
maximum = window_sum

for i in range(k, len(nums)):

    window_sum += nums[i]

    window_sum -= nums[i-k]

    maximum = max(maximum, window_sum)

print(maximum)