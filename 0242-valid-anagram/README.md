<h2><a href="https://leetcode.com/problems/valid-anagram">242. Valid Anagram</a></h2><h3>Easy</h3><hr><p>Given two strings <code>s</code> and <code>t</code>, return <code>true</code> if <code>t</code> is an <span data-keyword="anagram">anagram</span> of <code>s</code>, and <code>false</code> otherwise.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;anagram&quot;, t = &quot;nagaram&quot;</span></p>

<p><strong>Output:</strong> <span class="example-io">true</span></p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;rat&quot;, t = &quot;car&quot;</span></p>

<p><strong>Output:</strong> <span class="example-io">false</span></p>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length, t.length &lt;= 5 * 10<sup>4</sup></code></li>
	<li><code>s</code> and <code>t</code> consist of lowercase English letters.</li>
</ul>

<p>&nbsp;</p>
<p><strong>Follow up:</strong> What if the inputs contain Unicode characters? How would you adapt your solution to such a case?</p>
# Valid Anagram

**Problem Number:** 242  
**Difficulty:** Easy  
**Topic:** Strings / Hash Tables

**Problem Link:** [LeetCode - Valid Anagram](https://leetcode.com/problems/valid-anagram/)

## 1. Problem Statement

Given:

- `s`: A string.
- `t`: Another string.

**Required:**

Return `True` if `t` is an anagram of `s`, otherwise return `False`.

Two strings are anagrams if they contain exactly the same characters with the same frequencies, regardless of their order.

## 2. Approach

### Approach 1: Frequency Counting Using Two Hash Tables

Create two hash tables to record the frequency of each character in their respective strings.

1. Check whether both strings have equal lengths. If not, return `False`.
2. Iterate through both strings.
3. Count the occurrences of each character in its respective hash table.
4. Compare the two hash tables.
5. Return `True` if they are equal; otherwise, return `False`.

### Approach 2: Frequency Difference Using One Hash Table

Instead of maintaining two separate hash tables, maintain one hash table that tracks the difference between the character frequencies of both strings.

1. Check whether both strings have equal lengths. If not, return `False`.
2. Iterate through both strings simultaneously.
3. For every character in `t`, increment its frequency in the hash table.
4. For every character in `s`, decrement its frequency in the hash table.
5. If a character's frequency becomes zero, remove it from the hash table.
6. After processing both strings, check whether the hash table is empty.

If the hash table is empty, return `True`. Otherwise, return `False`.

### Approach 3: Python Counter

Python's `collections.Counter` provides a built-in way to count the occurrences of elements in an iterable.

By creating a Counter for each string and comparing them, we can determine whether their character frequencies are identical.

```python
from collections import Counter

def isAnagram(s, t):
    return Counter(s) == Counter(t)
```

This provides a concise implementation without manually managing character frequencies.

## 3. Why This Approach Works

The implemented one-hash-table approach works because two strings are anagrams if and only if every character appears the same number of times in both strings.

The hash table maintains the difference between the frequency of each character in `t` and its frequency in `s`.

For every character:

- Its occurrence in `t` increases its count by one.
- Its occurrence in `s` decreases its count by one.

If the frequencies match, their difference becomes zero, and the character is removed from the hash table.

At the end, an empty hash table means that every character has an identical frequency in both strings.

Therefore, the strings are anagrams if and only if the hash table is empty.

## 4. Complexity Analysis

**Time Complexity: O(n)**

Each character in both strings is visited exactly once.

For every character, we perform a hash table lookup followed by an insertion, update, or deletion.

Python dictionary operations take O(1) expected time.

Therefore, processing both strings takes O(n) expected time.

**Space Complexity: O(k)**

The hash table stores characters whose frequency differences are nonzero.

Where `k` is the number of distinct characters appearing across both strings.

In the worst case, the number of distinct characters grows proportionally with the input size, giving O(n) space complexity.

For strings restricted to lowercase English letters, the number of possible distinct characters is fixed at 26, making auxiliary space O(1).

## 5. Important Edge Cases

- **Different string lengths:** `"ab"`, `"abc"` → False.
- **Empty strings:** `""`, `""` → True.
- **Identical characters in different orders:** `"anagram"`, `"nagaram"` → True.
- **Different characters:** `"rat"`, `"car"` → False.
- **Repeated characters with different frequencies:** `"aacc"`, `"ccac"` → False.
- **Single-character strings:** `"a"`, `"a"` → True.
- **Same character at corresponding positions:** `"abc"`, `"abc"` → True.

## 6. Implementation

```python
def isAnagram(self, s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    myHash = {}

    for i in range(len(t)):
        if t[i] in myHash:
            myHash[t[i]] += 1
            if myHash[t[i]] == 0:
                del myHash[t[i]]
        else:
            myHash[t[i]] = 1

        if s[i] in myHash:
            myHash[s[i]] -= 1
            if myHash[s[i]] == 0:
                del myHash[s[i]]
        else:
            myHash[s[i]] = -1

    return not myHash
```

## 7. Lessons Learned

- Hash tables can efficiently track character frequencies.
- Character frequency matters more than character position when checking for anagrams.
- A single hash table can track frequency differences instead of maintaining two separate frequency dictionaries.
- Removing zero-frequency entries makes it possible to determine whether all frequency differences have been resolved by checking whether the dictionary is empty.
- Python's `Counter` provides a convenient alternative for frequency comparison.
- Checking string lengths first avoids unnecessary processing when the strings cannot possibly be anagrams.
