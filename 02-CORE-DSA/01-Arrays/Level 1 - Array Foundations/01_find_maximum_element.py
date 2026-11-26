# 01 - Find Maximum Element

# 5. BRUTE FORCE COMPLEXITY
# Time Complexity: O(n²)
# Space Complexity: O(1)

# 8. OPTIMIZED COMPLEXITY
# Time Complexity: O(n) - Single array traversal.
# Space Complexity: O(1) - Only one variable (maximum).

# 9. EDGE CASES
# [5]              -> 5
# [-5, -2, -9]     -> -2
# [7, 7, 7]        -> 7
# [1, 2, 3, 4]     -> 4
# [9, 4, 2, 1]     -> 9
# []               -> None
#code
class Solution:
    def maximum(self,nums:list[int])->int|None:
        if not nums:
            return None
        maximum=nums[0]
        for num in nums:
            if num>maximum:
                maximum=num

        return int(maximum)
nums=list(map(int,input("enter an input: ").split()))
obj=Solution()
print(obj.maximum(nums))
