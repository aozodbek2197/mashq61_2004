# 1-mashq
def find_kth_largest(nums, k):
    import heapq
    return heapq.nlargest(k, nums)[-1]

print(find_kth_largest([3,2,1,5,6,4], 2))
# 2-mashq
def top_k_frequent(nums, k):
    from collections import Counter
    count = Counter(nums)
    return [item[0] for item in count.most_common(k)]

print(top_k_frequent([1,1,1,2,2,3], 2))
# 3-mashq
def is_valid_bst(root):
    def helper(node, low=float('-inf'), high=float('inf')):
        if not node: return True
        if node.val <= low or node.val >= high: return False
        return helper(node.left, low, node.val) and helper(node.right, node.val, high)
    return helper(root)
