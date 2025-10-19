import sys

def findMedianSortedArrays(nums1: list[int], nums2: list[int]) -> float:
    # 1. Ensure nums1 is the shorter array
    if len(nums1) > len(nums2):
        return findMedianSortedArrays(nums2, nums1)

    m, n = len(nums1), len(nums2)
    low, high = 0, m
    half_len = (m + n + 1) // 2

    while low <= high:
        i = (low + high) // 2
        j = half_len - i

        # Define the four boundary elements for the split
        INT_MIN, INT_MAX = -sys.maxsize, sys.maxsize
        
        L1 = nums1[i - 1] if i > 0 else INT_MIN
        R1 = nums1[i] if i < m else INT_MAX

        L2 = nums2[j - 1] if j > 0 else INT_MIN
        R2 = nums2[j] if j < n else INT_MAX

        # 2. Check for the Perfect Partition
        if L1 <= R2 and L2 <= R1:
            max_of_left = max(L1, L2)
            
            # Calculate the median
            if (m + n) % 2 == 1:
                return float(max_of_left)
            else:
                min_of_right = min(R1, R2)
                return (max_of_left + min_of_right) / 2.0

        # 3. Adjust Binary Search Bounds
        elif L1 > R2:
            high = i - 1
        else: # L2 > R1
            low = i + 1

    return 0.0

# --- Execution Block to see the output ---
# Example 1: Odd total length (Median is 2)
nums1_ex1 = [1, 3]
nums2_ex1 = [2]
result_ex1 = findMedianSortedArrays(nums1_ex1, nums2_ex1)
print(f"Example 1 Input: nums1={nums1_ex1}, nums2={nums2_ex1}")
print(f"Example 1 Output: {result_ex1}")

# Example 2: Even total length (Median is (2+3)/2 = 2.5)
nums1_ex2 = [1, 2]
nums2_ex2 = [3, 4]
result_ex2 = findMedianSortedArrays(nums1_ex2, nums2_ex2)
print(f"Example 2 Input: nums1={nums1_ex2}, nums2={nums2_ex2}")
print(f"Example 2 Output: {result_ex2}")