"""
Assumptions: All letters are lowercase. No special characters.
Approach: 
 - Hash each character of each string into a Counter (dictionary).
 - Then compare the Counters for equality.
    - For Counter objects, == compares whether the keys and values are equal,
    - rather than whether they are the same objects in memory.

Time: O(s + t) where s is the length of string 1 and t is the length of string 2.
Space: O(s + t)
"""

from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter_s = Counter(s)
        counter_t = Counter(t)
        return counter_s == counter_t
