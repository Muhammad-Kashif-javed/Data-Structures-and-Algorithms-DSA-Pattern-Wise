class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers)-1
        while i < j:
            s = numbers[i]+numbers[j]
            if s==target:
                return [i+1,j+1]
            elif s<target:
                i =i+1
            else:
                s>target
                j=j-1
        
        
"""Two Pointers
Opposite Direction Pointers
Time Complexity: O(n)
i starts from the left.
j starts from the right.
In each iteration, one pointer moves.
No pointer ever moves backward.
At most, each pointer moves n times total. Even though it looks like the pointers move toward the middle, 
the worst-case time complexity is still O(n), not O(n/2). 
Although the pointers move toward each other and perform roughly n/2 iterations, Big-O notation ignores constant factors, 
so the time complexity is written as: Time Complexity = O(n)

Space Complexity: O(1)
we only use a few variables: i j s
No extra array, list, dictionary, or set is created.
Memory used does not grow with input size."""
