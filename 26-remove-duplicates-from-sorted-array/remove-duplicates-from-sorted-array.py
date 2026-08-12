class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n =len(nums)
        if n==1:
            return 1
        i=0
        j=i+1
        while j < n:
            if nums[j] != nums[i]:
                i =i+1
                nums[i],nums[j] = nums[j],nums[i] #swap
            j=j+1
        return i+1

"""

Time Complexity: O(n)
We traverse the sorted array once using the j pointer.

Space Complexity: O(1)

The duplicates are removed in-place, and only a constant amount of extra space (i, j, n) is used."""
""" we can use this short syntax
         i = 0

        for j in range(1, len(nums)):
            if nums[j] != nums[i]:
                i += 1
                nums[i] = nums[j]

        return i + 1
        """