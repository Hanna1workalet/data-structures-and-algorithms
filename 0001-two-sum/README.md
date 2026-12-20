<h2><a href="https://leetcode.com/problems/two-sum">1. Two Sum</a></h2><h3>Easy</h3><hr><p>You are given an array of integers <code>nums</code>&nbsp;and an integer <code>target</code>, return <em>indices of the two numbers such that they add up to <code>target</code></em>.</p>

<p>You may assume that each input would have <strong><em>exactly</em> one solution</strong>, and you may not use the <em>same</em> element twice.</p>

<p>You can return the answer in any order.</p>

<p>&nbsp;</p>
<p><strong>Example 1:</strong></p>

<p><strong>Input:</strong> <code>nums = [2,7,11,15], target = 9</code></p>

<p><strong>Output:</strong> <code>[0,1]</code></p>

<p><strong>Explanation:</strong></p>

<p>The sum of <code>nums[0]</code> and <code>nums[1]</code> is <code>2 + 7 = 9</code>, which equals the target. Therefore, the indices <code>[0, 1]</code> are returned.</p>

<p><strong>Example 2:</strong></p>

<p><strong>Input:</strong> <code>nums = [3,2,4], target = 6</code></p>

<p><strong>Output:</strong> <code>[1,2]</code></p>

<p><strong>Explanation:</strong></p>

<p>The sum of <code>nums[1]</code> and <code>nums[2]</code> is <code>2 + 4 = 6</code>, which equals the target. Therefore, the indices <code>[1, 2]</code> are returned.</p>

<p><strong>Example 3:</strong></p>

<p><strong>Input:</strong> <code>nums = [3,3], target = 6</code></p>

<p><strong>Output:</strong> <code>[0,1]</code></p>

<p><strong>Explanation:</strong></p>

<p>The sum of <code>nums[0]</code> and <code>nums[1]</code> is <code>3 + 3 = 6</code>, which equals the target. Therefore, the indices <code>[0, 1]</code> are returned.</p>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>2 &lt;= nums.length &lt;= 10<sup>4</sup></code></li>
	<li><code>-10<sup>9</sup> &lt;= nums[i] &lt;= 10<sup>9</sup></code></li>
	<li><code>-10<sup>9</sup> &lt;= target &lt;= 10<sup>9</sup></code></li>
	<li><strong>Only one valid answer exists.</strong></li>
</ul>

<p>&nbsp;</p>
<strong>Follow-up:&nbsp;</strong>Can you come up with an algorithm that is less than <code>O(n<sup>2</sup>)</code><font face="monospace">&nbsp;</font>time complexity?
# Two Sum

**Problem Number:** 1
**Difficulty:** Easy
**Topic:** Arrays / Hash Tables

**Problem Link:** [LeetCode - Two Sum](https://leetcode.com/problems/two-sum/)

## 1. Problem Statement

Given:

- `nums`: An array of integers.
- `target`: An integer representing the required sum.

**Required:**

Return the indices of two distinct elements in `nums` whose values add up to `target`.

## 2. Approach

### Brute Force Approach

The straightforward approach is to iterate through each element and check its sum with every subsequent element until a valid pair is found.

This requires nested loops, resulting in **O(n²)** time complexity.

### Searching for the Complement

Another approach is to iterate through `nums`, subtract each element from `target`, and search for the resulting complement in the original array.

However, searching through an array takes O(n) time in the worst case. Repeating this for every element results in **O(n²)** time complexity.

### Optimized Approach: Hash Table

A hash table allows us to search for a complement more efficiently.

The approach is to maintain a hash table (`seen`) containing previously visited elements as keys and their corresponding indices as values.

For each element:

1. Calculate its complement by subtracting the current element from `target`.
2. Check whether the complement exists in `seen`.
3. If it exists, return the stored index of the complement and the current index.
4. Otherwise, add the current element and its index to `seen`.

Importantly, the lookup happens **before insertion**.

This ensures that the complement, if found, belongs to a previously visited element with a different index.

It also allows duplicate values to form a valid pair without requiring the same element to be used twice.

## 3. Why This Approach Works

For every element `n`, we calculate:

`complement = target - n`

There are two possible situations:

- **Complement found:** Since `seen` contains only previously visited elements, the complement belongs to a different index. Their values add up to the target, so we can immediately return both indices.
- **Complement not found:** We store the current element and its index. If a future element needs this value as its complement, it can retrieve the stored index.

Since every element is examined, if a valid pair exists, the second element encountered will find the first element in the hash table.

Therefore, the algorithm finds a valid pair while ensuring that the two indices are distinct.

## 4. Complexity Analysis

**Time Complexity: O(n) expected**

Each element is visited once. For every element, we perform a hash table lookup and, if necessary, an insertion.

Python dictionary lookups and insertions take O(1) expected time.

Therefore, processing all `n` elements takes O(n) expected time.

**Space Complexity: O(n) worst case**

In the worst case, the hash table stores up to `n` elements before a valid pair is found.

Therefore, the additional space required grows linearly with the input size.

## 5. Important Edge Cases

- **Duplicate values:** For example, `nums = [3, 3]`, `target = 6`. The algorithm correctly returns `[0, 1]`.
- **Negative numbers:** The complement calculation works with negative integers.
- **Zero values:** For example, `nums = [0, 4]`, `target = 4`.
- **Negative target:** The algorithm also works when the target is negative.

## 6. Implementation

```python
def twoSum(nums, target):
    seen = {}

    for i, n in enumerate(nums):
        complement = target - n

        if complement in seen:
            return [seen[complement], i]

        seen[n] = i
```

## 7. Lessons Learned

- Hash tables provide efficient complement lookups compared with repeated linear searches through an array.
- Processing elements incrementally eliminates the need to prepopulate the hash table.
- Checking for the complement before inserting the current element guarantees that the two returned indices are distinct.
- Duplicate values can still form a valid answer as long as they occur at different indices.
- Hash table collisions are handled internally by Python dictionaries and are different from duplicate values or indices.
