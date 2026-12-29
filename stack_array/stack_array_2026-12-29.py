# Largest Rectangle in Histogram
# Difficulty: Medium
# Topic: Stack, Array
# Time: O(n) | Space: O(n)
#
# Approach:
# Use a stack to maintain the indices of the bars in the histogram. Iterate through the heights and for each bar, determine how far back you can extend to find a rectangle by popping from the stack for shorter bars. This way, you can calculate the area efficiently.
#
# Solution:

def largestRectangleArea(heights):
    stack = []
    max_area = 0
    heights.append(0)  # Append sentinel
    for i in range(len(heights)):
        while stack and heights[stack[-1]] > heights[i]:
            h = heights[stack.pop()]
            w = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, h * w)
        stack.append(i)
    return max_area
