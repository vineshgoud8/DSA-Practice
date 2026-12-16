class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        mp = {}
        for num in nums:
            if num in mp:
                return True     # Found a duplicate immediately!
            else:
                mp[num] = 1          # Record that we have seen 'num'
        else:
            return False             # Checked all elements, no duplicates found
