# Maximal Rectangle
# Difficulty: Medium
# Topic: Dynamic Programming, Stack
# Time: O(m * n), where m is the number of rows and n is the number of columns. | Space: O(n), for the heights array and the stack.
#
# Approach:
# Use a histogram approach to find the maximal rectangle area for each row. Construct an array representing heights, then utilize a stack to determine the largest rectangle in the histogram formed by those heights.
#
# Solution:

def maximalRectangle(matrix):
    if not matrix:
        return 0
    max_area = 0
    heights = [0] * len(matrix[0])
    for row in matrix:
        for i in range(len(row)):
            if row[i] == '1':
                heights[i] += 1
            else:
                heights[i] = 0
        max_area = max(max_area, largestRectangleArea(heights))
    return max_area


def largestRectangleArea(heights):
    heights.append(0)
    stack = []
    max_area = 0
    for i in range(len(heights)):
        while stack and heights[i] < heights[stack[-1]]:
            h = heights[stack.pop()]
            w = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, h * w)
        stack.append(i)
    return max_area
