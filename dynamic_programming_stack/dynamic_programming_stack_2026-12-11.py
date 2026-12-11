# Maximal Rectangle
# Difficulty: Medium
# Topic: Dynamic Programming, Stack
# Time: O(m * n) | Space: O(n)
#
# Approach:
# To find the largest rectangle containing only 1's in a binary matrix, we can convert each row into a histogram. For each row, calculate the height of consecutive 1's and then apply the largest rectangle in histogram approach using a stack to compute the maximum area.
#
# Solution:

def maximalRectangle(matrix):
    if not matrix:
        return 0
    max_area = 0
    heights = [0] * len(matrix[0])
    for row in matrix:
        for i in range(len(row)):
            heights[i] = heights[i] + 1 if row[i] == '1' else 0
        max_area = max(max_area, largestRectangleArea(heights))
    return max_area


def largestRectangleArea(heights):
    stack = []
    max_area = 0
    heights.append(0)  # Sentinel value
    for i in range(len(heights)):
        while stack and heights[stack[-1]] > heights[i]:
            h = heights[stack.pop()]
            w = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, h * w)
        stack.append(i)
    return max_area
