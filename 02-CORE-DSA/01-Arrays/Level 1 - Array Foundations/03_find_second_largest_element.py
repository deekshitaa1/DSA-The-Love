# 1. UNDERSTAND THE PROBLEM
# Find the second largest DISTINCT element.
# Example:
# Input:  [10, 5, 20, 8, 20]
# Output: 10
# Explanation: Largest = 20, second largest = 10.

# 2. CONSTRAINTS
# Use the constraints from the official problem statement.
# No constraints provided in the roadmap.

# 3. BRUTE FORCE
# Idea: Sort the array and find the second largest distinct value.
# Steps:
# 1. Sort the array.
# 2. Start from the largest element.
# 3. Find the first value smaller than the largest.

# 4. BRUTE FORCE DRY RUN
# [5, 10, 20, 8, 20]
# Sorted: [5, 8, 10, 20, 20]
# Largest = 20
# Second largest = 10

# 5. BRUTE FORCE COMPLEXITY
# TC: O(n log n) - Sorting.
# SC: Depends on sorting implementation.

# 6. OPTIMIZED APPROACH
# Pattern: Single traversal.
# Idea: Track largest and second largest.
# Update both whenever a larger value is found.
# Handle duplicates separately.

# 7. OPTIMIZED DRY RUN
# Input: [5, 10, 20, 8]
# Largest: 5 -> 10 -> 20
# Second largest: None -> 5 -> 10
# Output: 10

# 8. OPTIMIZED COMPLEXITY
# TC: O(n) - One traversal.
# SC: O(1) - Two variables.

# 9. EDGE CASES
# [5]             -> None
# [5, 5, 5]       -> None
# [5, 10, 20]     -> 10
# [-5, -2, -9]    -> -5
# [1, 2, 3, 4]    -> 3
# [9, 4, 2, 1]    -> 4
# []              -> None

# 10. INTERVIEW VARIATIONS
# 1. Second largest DISTINCT element.
# 2. Second largest element allowing duplicates.
# 3. Find the Kth largest element.
#code
class Solution():
    def second_largest(self,arr:list[int])->int|None:
        largest=0
        sec_largest=None
        for num in arr:
            if num>largest:
                sec_largest=None
                largest=num
            elif num != largest and ( sec_largest is None or num>sec_largest):
                sec_largest=num
        return sec_largest
arr=list(map(int,input("enter an array: ").split()))
obj=Solution
print(obj.second_largest(arr))
