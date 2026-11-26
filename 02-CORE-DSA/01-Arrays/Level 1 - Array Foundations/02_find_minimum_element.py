# 02 - Find Minimum Element
# Arrays DSA Study Notes

# 5. BRUTE FORCE COMPLEXITY
# Time Complexity: O(n²)
# Space Complexity: O(1)

# 8. OPTIMIZED COMPLEXITY
# Time Complexity: O(n) - Single array traversal.
# Space Complexity: O(1) - Only one variable (maximum).

# 9. EDGE CASES
# [5]              -> 5
# [-5, -2, -9]     -> -9
# [7, 7, 7]        -> 7
# [1, 2, 3, 4]     -> 1
# [9, 4, 2, 1]     -> 1
# []               -> None
#code
class Solution:
    def minimum(self,nums:list[int])-> int|None:
        if not nums:
            return None
        minimum=nums[0]
        for num in nums:
            if minimum>num:
                minimum=num


        return int(minimum)
nums=list(map(int,input("enter an input: ").split()))
obj=Solution()
print(obj.minimum(nums))
