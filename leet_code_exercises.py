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
