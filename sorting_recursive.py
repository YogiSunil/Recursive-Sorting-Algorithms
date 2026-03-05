#!python


def merge(items1, items2):
    """Merge given lists of items, each assumed to already be in sorted order,
    and return a new list containing all items in sorted order.
    Running time: O(n + m), where n=len(items1), m=len(items2).
    Memory usage: O(n + m) for the output list."""
    merged = []
    i = 0
    j = 0

    while i < len(items1) and j < len(items2):
        if items1[i] <= items2[j]:
            merged.append(items1[i])
            i += 1
        else:
            merged.append(items2[j])
            j += 1

    merged.extend(items1[i:])
    merged.extend(items2[j:])
    return merged


def merge_sort(items):
    """Sort given items by splitting list into two approximately equal halves,
    sorting each recursively, and merging results into a list in sorted order.
    Running time: O(n log n) in all cases (balanced splitting each level).
    Memory usage: O(n) extra for merged lists (+ recursion stack)."""
    if len(items) <= 1:
        return items

    mid = len(items) // 2
    left_sorted = merge_sort(items[:mid])
    right_sorted = merge_sort(items[mid:])
    return merge(left_sorted, right_sorted)


def partition(items, low, high):
    """Return index `p` after in-place partitioning given items in range
    `[low...high]` using Lomuto partition with pivot chosen as `items[high]`.
    After partition: pivot is at index `p`, items in `[low...p-1]` are < pivot,
    and items in `[p+1...high]` are >= pivot.
    Running time: O(high - low + 1).
    Memory usage: O(1) extra space."""
    pivot = items[high]
    p = low

    for i in range(low, high):
        if items[i] < pivot:
            items[i], items[p] = items[p], items[i]
            p += 1

    items[p], items[high] = items[high], items[p]
    return p


def quick_sort(items, low=None, high=None):
    """Sort given items in place by partitioning items in range `[low...high]`
    around a pivot item and recursively sorting each remaining sublist range.
    Best case running time: O(n log n) with balanced partitions.
    Worst case running time: O(n^2) with highly unbalanced partitions.
    Memory usage: O(log n) average recursion depth, O(n) worst-case."""
    if low is None or high is None:
        low = 0
        high = len(items) - 1

    if low >= high:
        return

    p = partition(items, low, high)
    quick_sort(items, low, p - 1)
    quick_sort(items, p + 1, high)