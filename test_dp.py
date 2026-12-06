from dp import (climb_stairs, house_robber, coin_change, longest_increasing_subsequence,
                longest_common_subsequence, unique_paths, knapsack)

assert [climb_stairs(n) for n in range(1, 7)] == [1, 2, 3, 5, 8, 13]
assert house_robber([1, 2, 3, 1]) == 4
assert house_robber([2, 7, 9, 3, 1]) == 12
assert house_robber([]) == 0
assert coin_change([1, 2, 5], 11) == 3
assert coin_change([2], 3) == -1
assert coin_change([1], 0) == 0
assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4
assert longest_increasing_subsequence([7, 7, 7]) == 1
assert longest_common_subsequence("abcde", "ace") == 3
assert longest_common_subsequence("abc", "def") == 0
assert unique_paths(3, 7) == 28
assert unique_paths(3, 2) == 3
assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
assert knapsack([5], [10], 4) == 0
print("all checks passed")
