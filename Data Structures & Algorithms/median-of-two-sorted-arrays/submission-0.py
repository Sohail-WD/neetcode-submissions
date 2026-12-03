class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        m = len(nums1)
        n = len(nums2)
        
        if m > n:
            nums1, nums2 = nums2, nums1
            m, n = n, m

        leftSize = (m + n + 1) // 2
        
        left = 0
        right = m

        while left <= right:
            mid = (left + right) // 2
            j = leftSize - mid

            left1 = nums1[mid - 1] if mid > 0 else float('-inf')
            right1 = nums1[mid] if mid < m else float('+inf')

            left2 = nums2[j - 1] if j > 0 else float('-inf')
            right2 = nums2[j] if j < n else float('+inf')


            if left1 <= right2 and left2 <= right1:
                maxLeft = max(left1, left2)
                minRight = min(right1, right2)

                if (m + n) % 2 == 0:
                    return (maxLeft + minRight) / 2
                else:
                    return (maxLeft)
    
            elif left1 > right2:
                right = mid - 1
    

            else:
                left = mid + 1

   


        