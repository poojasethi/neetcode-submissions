"""
Assumptions:
- There is always a pair of indices that satisfy the condition
- A number cannot be added with itself to reach the target.

Approach:
 - Brute force: Nested loop to check each pair of numbers in the list, O(n^2)
 - Optimized: Put all numbers in a dictionary of {number: list[index]}. Then do a single linear scan  through the list. Check if target - currentNum is a key in the dictionary.

Time: O(n)
Space: O(n)
"""
from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_to_indices = defaultdict(list)

        for i, num in enumerate(nums): 
            num_to_indices[num].append(i)
        
        for i, num in enumerate(nums):
            diff = target - num
            if diff in num_to_indices:
                indices = num_to_indices[diff]
                for j in indices:
                    if j == i:
                        continue
                    else:
                        return [i, j]
        
        return None
        
        

        