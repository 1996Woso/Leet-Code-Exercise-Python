import time
#1296. Divide Array in Sets of K Consecutive Numbers*
# * Given an array of integers nums and a positive integer k, 
# * check whether it is possible to divide this array into sets of k consecutive numbers.
# * Return true if it is possible. Otherwise, return false.
#nums = [3,2,1,2,3,4,3,4,5,9,10,11]
nums = [1,2,3,3,4,4,5,6,1000000000,999999999,999999998,999999997]
k= 4
start = time.time()
def is_possible_divide(nums, k):
    if k == 1: 
        return True
    result = False
    nums_list = list(nums)

    if len(nums_list) % k == 0:
        total_arrays = len(nums_list) / k
        loop = 1
        while loop <= total_arrays:
            minimum = min(nums_list)

            nums_list.remove(minimum)
            for i in range(1,k):
                if (minimum + i) in nums_list:
                    nums_list.remove(minimum + i)
                    result = True
                else:
                    result = False
                    loop = total_arrays + 1
                    break
            loop += 1
    return result

result = is_possible_divide(nums, k)
print(result)
end = time.time()
print(f"{end - start}s")
#*1295. Find Numbers with Even Number of Digits
#*Given an array nums of integers, return how many of them contain an even number of digits.
def find_numbers(nums):
    count = 0
    for num in nums:
        if len(str(num)) % 2 == 0:
            count += 1
    return count
nums1 = [12,345,2,6,7896]
nums1 = [555,901,482,1771]
print(find_numbers(nums1))
#1. Two Sum
# *Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
def two_sum(nums, target):
    output = [0,0]
    for i in range(len(nums)):
        for j in range(len(nums)):
            if (i != j) and (nums[i] + nums[j] == target):
                output[0] = i
                output[1] = j
                break
    return output
nums = [2,7,11,15]
target = 22
print(two_sum(nums, target))
#5. Longest Palindromic Substring
#*Given a string s, return the longest palindromic substring in s.
def palindrome_test(s):
    s = str(s)
    if len(s) == 1:
        return True
    s = s.lower()
    left = 0
    right = len(s) - 1
    is_palindrome = False
    while left < right:
        if s[left] == s[right]:
            is_palindrome = True
            left += 1
            right -= 1
        else:
            is_palindrome = False
            break
    return is_palindrome

print(palindrome_test(121))
                 
