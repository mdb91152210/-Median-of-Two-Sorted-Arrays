import sys

class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        m, n = len(nums1), len(nums2)
        # ensure nums1 is the smaller array
        if m > n:
            return self.findMedianSortedArrays(nums2, nums1)

        total_length = m + n
        half = total_length // 2
        low, high = 0, m

        while low <= high:
            i = (low + high) // 2
            j = half - i

            max_left_nums1 = float('-inf') if i == 0 else nums1[i - 1]
            min_right_nums1 = float('inf') if i == m else nums1[i]

            max_left_nums2 = float('-inf') if j == 0 else nums2[j - 1]
            min_right_nums2 = float('inf') if j == n else nums2[j]

            if max_left_nums1 <= min_right_nums2 and max_left_nums2 <= min_right_nums1:
                if total_length % 2 == 0:
                    return (max(max_left_nums1, max_left_nums2) + min(min_right_nums1, min_right_nums2)) / 2
                else:
                    return max(max_left_nums1, max_left_nums2)
            elif max_left_nums1 > min_right_nums2:
                high = i - 1
            else:
                low = i + 1

        return -1.0

if __name__ == "__main__":
    solver = Solution()
    result = solver.findMedianSortedArrays([1, 4], [3])
    print(result)
    
            
