# [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)

**Difficulty:** Easy  
**Acceptance Rate:** 64.3%  
**Topics:** `Array` · `Two Pointers`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 115 ms (Beats 5.26%) | 13.8 MB (Beats 8.57%) | 362/362 | 2026-07-27 | [View](https://leetcode.com/submissions/detail/2083857072/) |

---

You are given an integer array `nums` sorted in **non-decreasing order**. Let `k` be the number of distinct elements in `nums`.

Your task is to:

- Modify `nums` [in-place](https://en.wikipedia.org/wiki/In-place_algorithm) so that its first `k` elements contain each distinct value exactly once, in sorted order.

- Return `k`.

Only the first `k` elements of `nums` are checked. The remaining elements can have any value, and you do not need to change the length of the array.

**Custom Judge:**

The judge will test your solution with the following code:

```text
int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i < k; i++) {
    assert nums[i] == expectedNums[i];
}
```

If all assertions pass, then your solution will be **accepted**.

**Example 1:**

```text
Input: nums = [1,1,2]
Output: 2, nums = [1,2,_]
Explanation: Your function should return k = 2, with the first two elements of nums being 1 and 2 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

**Example 2:**

```text
Input: nums = [0,0,1,1,1,2,2,3,3,4]
Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]
Explanation: Your function should return k = 5, with the first five elements of nums being 0, 1, 2, 3, and 4 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

**Constraints:**

- `1 <= nums.length <= 3 * 10^4`

- `-100 <= nums[i] <= 100`

- `nums` is sorted in **non-decreasing** order.

---

### Hints

<details>
<summary>Hint 1</summary>

In this problem, the key point to focus on is the input array being sorted. As far as duplicate elements are concerned, what is their positioning in the array when the given array is sorted? Look at the image below for the answer. If we know the position of one of the elements, do we also know the positioning of all the duplicate elements?

![Problem diagram](https://assets.leetcode.com/uploads/2019/10/20/hint_rem_dup.png)

</details>

<details>
<summary>Hint 2</summary>

We need to modify the array in-place and the size of the final array would potentially be smaller than the size of the input array. So, we ought to use a two-pointer approach here. One, that would keep track of the current element in the original array and another one for just the unique elements.

</details>

<details>
<summary>Hint 3</summary>

Essentially, once an element is encountered, you simply need to **bypass** its duplicates and move on to the next unique element.

</details>

### Similar Problems

- [Remove Element](https://leetcode.com/problems/remove-element/) (Easy)
- [Remove Duplicates from Sorted Array II](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/) (Medium)
- [Apply Operations to an Array](https://leetcode.com/problems/apply-operations-to-an-array/) (Easy)
- [Sum of Distances](https://leetcode.com/problems/sum-of-distances/) (Medium)
