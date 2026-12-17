"""Unit tests for repository automation, untouched Python submissions, and optimized solutions."""

from __future__ import annotations

import bisect
import collections
import functools
import heapq
import importlib.util
import itertools
import math
import operator
import shutil
import string
import subprocess
import sys
import tempfile
import typing
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import generate_readme  # noqa: E402
import validate_repository  # noqa: E402

LEETCODE_PRELUDE = {
    "List": getattr(typing, "List"),
    "Optional": typing.Optional,
    "Dict": getattr(typing, "Dict"),
    "Set": getattr(typing, "Set"),
    "Tuple": getattr(typing, "Tuple"),
    "defaultdict": collections.defaultdict,
    "deque": collections.deque,
    "Counter": collections.Counter,
    "cache": functools.cache,
    "lru_cache": functools.lru_cache,
    "reduce": functools.reduce,
    "batched": itertools.batched,
    "pairwise": itertools.pairwise,
    "repeat": itertools.repeat,
    "accumulate": itertools.accumulate,
    "heapify": heapq.heapify,
    "heappush": heapq.heappush,
    "heappop": heapq.heappop,
    "nlargest": heapq.nlargest,
    "nsmallest": heapq.nsmallest,
    "bisect_left": bisect.bisect_left,
    "bisect_right": bisect.bisect_right,
    "gcd": math.gcd,
    "lcm": math.lcm,
    "inf": math.inf,
    "nan": math.nan,
    "ceil": math.ceil,
    "concat": operator.concat,
    "ascii_lowercase": string.ascii_lowercase,
    "math": math,
    "heapq": heapq,
    "xrange": range,
}


def load_solution_class(rel_path: str, inject_prelude: bool = True):
    """Dynamically load a Python solution file (with LeetCode prelude for untouched originals)."""
    path = ROOT / rel_path
    spec = importlib.util.spec_from_file_location(f"sol_{path.stem.replace('-', '_')}", path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    if inject_prelude:
        mod.__dict__.update(LEETCODE_PRELUDE)
    spec.loader.exec_module(mod)
    return mod.Solution()


class TestRepositoryAutomation(unittest.TestCase):
    def test_generate_readme_is_idempotent(self) -> None:
        self.assertEqual(generate_readme.generate(check_only=True), 0)

    def test_validate_repository_passes(self) -> None:
        errors: list[str] = []
        validate_repository.validate_structure(errors)
        orig_files, opt_files = validate_repository.validate_solutions_and_metadata(errors)
        validate_repository.validate_code_hygiene(orig_files, opt_files, errors)
        validate_repository.validate_readme_links(errors)
        self.assertEqual(errors, [])


class TestOriginalPythonSolutions(unittest.TestCase):
    def test_all_python_files_import_cleanly(self) -> None:
        for diff in ("EASY", "MEDIUM", "HARD"):
            for path in sorted((ROOT / diff).glob("*.py")):
                rel = path.relative_to(ROOT).as_posix()
                with self.subTest(file=rel):
                    sol = load_solution_class(rel, inject_prelude=True)
                    self.assertTrue(hasattr(sol, "__class__"))

    def test_representative_easy_solutions(self) -> None:
        self.assertTrue(load_solution_class("EASY/0009-palindrome-number.py").isPalindrome(121))
        self.assertFalse(load_solution_class("EASY/0009-palindrome-number.py").isPalindrome(-121))
        self.assertEqual(load_solution_class("EASY/0013-roman-to-integer.py").romanToInt("MCMXCIV"), 1994)
        self.assertEqual(
            load_solution_class("EASY/0014-longest-common-prefix.py").longestCommonPrefix(["flower", "flow", "flight"]),
            "fl",
        )
        self.assertEqual(
            load_solution_class("EASY/0118-pascals-triangle.py").generate(4),
            [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]],
        )
        self.assertFalse(load_solution_class("EASY/0292-nim-game.py").canWinNim(4))
        self.assertTrue(load_solution_class("EASY/0292-nim-game.py").canWinNim(5))
        self.assertEqual(
            sorted(load_solution_class("EASY/0349-intersection-of-two-arrays.py").intersection([1, 2, 2, 1], [2, 2])),
            [2],
        )
        self.assertEqual(
            load_solution_class("EASY/0888-fair-candy-swap.py").fairCandySwap([1, 1], [2, 2]),
            [1, 2],
        )
        self.assertEqual(
            load_solution_class("EASY/2089-find-target-indices-after-sorting-array.py").targetIndices([1, 2, 5, 2, 3], 2),
            [1, 2],
        )

    def test_representative_medium_and_hard_solutions(self) -> None:
        self.assertEqual(
            load_solution_class("MEDIUM/0006-zigzag-conversion.py").convert("PAYPALISHIRING", 3),
            "PAHNAPLSIIGYIR",
        )
        self.assertEqual(
            load_solution_class("MEDIUM/0011-container-with-most-water.py").maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]),
            49,
        )
        self.assertEqual(load_solution_class("MEDIUM/0043-multiply-strings.py").multiply("123", "456"), "56088")
        self.assertEqual(
            sorted(load_solution_class("MEDIUM/0047-permutations-ii.py").permuteUnique([1, 1, 2])),
            [[1, 1, 2], [1, 2, 1], [2, 1, 1]],
        )
        self.assertEqual(
            load_solution_class("MEDIUM/1190-reverse-substrings-between-each-pair-of-parentheses.py").reverseParentheses(
                "(u(love)i)"
            ),
            "iloveu",
        )
        self.assertEqual(load_solution_class("MEDIUM/1201-ugly-number-iii.py").nthUglyNumber(3, 2, 3, 5), 4)
        self.assertEqual(
            load_solution_class("MEDIUM/1202-smallest-string-with-swaps.py").smallestStringWithSwaps("dcab", [[0, 3], [1, 2]]),
            "bacd",
        )
        self.assertEqual(
            load_solution_class("MEDIUM/1689-partitioning-into-minimum-number-of-deci-binary-numbers.py").minPartitions("32"),
            3,
        )
        self.assertEqual(
            load_solution_class("MEDIUM/2044-count-number-of-maximum-bitwise-or-subsets.py").countMaxOrSubsets([3, 2, 1, 5]),
            6,
        )
        self.assertEqual(
            load_solution_class(
                "MEDIUM/3738-longest-non-decreasing-subarray-after-replacing-at-most-one-element.py"
            ).longestSubarray([1, 2, 3, 1, 2]),
            4,
        )
        self.assertEqual(
            load_solution_class(
                "MEDIUM/3872-longest-arithmetic-sequence-after-changing-at-most-one-element.py"
            ).longestArithmetic([9, 7, 5, 10, 1]),
            5,
        )
        self.assertEqual(
            load_solution_class("HARD/0761-special-binary-string.py").makeLargestSpecial("11011000"),
            "11100100",
        )
        self.assertEqual(
            load_solution_class("HARD/4128-weighted-range-sum-queries.py").rangeWeightedSum(
                [1, 2, 3, 4], [[2, 1, 3], [1, 2, 5], [2, 0, 3]]
            ),
            [20, 36],
        )


class TestOptimizedSolutions(unittest.TestCase):
    def test_optimized_python_solutions(self) -> None:
        orig_1385 = load_solution_class("EASY/1385-find-the-distance-value-between-two-arrays.py")
        opt_1385 = load_solution_class(
            "optimized-solutions/EASY/1385-find-the-distance-value-between-two-arrays.py",
            inject_prelude=False,
        )
        for arr1, arr2, d in [
            ([4, 5, 8], [10, 9, 1, 8], 2),
            ([1, 4, 2, 3], [-4, -3, 6, 10, 20, 30], 3),
            ([], [1, 2], 0),
            ([5], [], 2),
        ]:
            self.assertEqual(opt_1385.findTheDistanceValue(arr1, arr2, d), orig_1385.findTheDistanceValue(arr1, arr2, d))

        orig_4125 = load_solution_class("EASY/4125-find-the-mirror-exception.py")
        opt_4125 = load_solution_class(
            "optimized-solutions/EASY/4125-find-the-mirror-exception.py",
            inject_prelude=False,
        )
        for nums in ([12, 21, 34, 56, 43], [11, 22, 33], [10, 1, 100]):
            self.assertEqual(opt_4125.findMirrorException(nums), orig_4125.findMirrorException(nums))

    def test_optimized_cpp_solutions_compile_and_pass_edge_cases(self) -> None:
        gpp = shutil.which("g++")
        if not gpp:
            self.skipTest("g++ not available")

        driver_code = r"""
#include <algorithm>
#include <cassert>
#include <climits>
#include <iostream>

#define Solution Sol0001
#include "EASY/0001-two-sum.cpp"
#undef Solution

#define Solution Sol0035
#include "EASY/0035-search-insert-position.cpp"
#undef Solution

#define Solution Sol0771
#include "EASY/0771-jewels-and-stones.cpp"
#undef Solution

#define Solution Sol0977
#include "EASY/0977-squares-of-a-sorted-array.cpp"
#undef Solution

#define Solution Sol1207
#include "EASY/1207-unique-number-of-occurrences.cpp"
#undef Solution

#define Solution Sol1512
#include "EASY/1512-number-of-good-pairs.cpp"
#undef Solution

#define Solution Sol2418
#include "EASY/2418-sort-the-people.cpp"
#undef Solution

#define Solution Sol4083
#include "EASY/4083-minimum-deletions-to-make-array-sharp.cpp"
#undef Solution

#define Solution Sol0260
#include "MEDIUM/0260-single-number-iii.cpp"
#undef Solution

#define Solution Sol1561
#include "MEDIUM/1561-maximum-number-of-coins-you-can-get.cpp"
#undef Solution

#define Solution Sol0458
#include "HARD/0458-poor-pigs.cpp"
#undef Solution

int main() {
    {
        Sol0001 s;
        assert((s.twoSum({2, 7, 11, 15}, 9) == std::vector<int>{0, 1}));
        assert((s.twoSum({3, 3}, 6) == std::vector<int>{0, 1}));
        assert((s.twoSum({INT_MAX, -1, 1}, 0) == std::vector<int>{1, 2}));
    }
    {
        Sol0035 s;
        assert(s.searchInsert({1, 3, 5, 6}, 5) == 2);
        assert(s.searchInsert({1, 3, 5, 6}, 2) == 1);
        assert(s.searchInsert({1, 3, 5, 6}, 7) == 4);
        assert(s.searchInsert({1, 3, 5, 6}, 0) == 0);
        assert(s.searchInsert({}, 5) == 0);
    }
    {
        Sol0771 s;
        assert(s.numJewelsInStones("aA", "aAAbbbb") == 3);
        assert(s.numJewelsInStones("z", "ZZ") == 0);
    }
    {
        Sol0977 s;
        assert((s.sortedSquares({-4, -1, 0, 3, 10}) == std::vector<int>{0, 1, 9, 16, 100}));
        assert((s.sortedSquares({-7, -3, 2, 3, 11}) == std::vector<int>{4, 9, 9, 49, 121}));
    }
    {
        Sol1207 s;
        assert(s.uniqueOccurrences({1, 2, 2, 1, 1, 3}) == true);
        assert(s.uniqueOccurrences({1, 2}) == false);
    }
    {
        Sol1512 s;
        assert(s.numIdenticalPairs({1, 2, 3, 1, 1, 3}) == 4);
        assert(s.numIdenticalPairs({1, 1, 1, 1}) == 6);
        assert(s.numIdenticalPairs({1, 2, 3}) == 0);
    }
    {
        Sol2418 s;
        assert((s.sortPeople({"Mary", "John", "Emma"}, {180, 165, 170}) ==
                std::vector<std::string>{"Mary", "Emma", "John"}));
        assert((s.sortPeople({"Alice", "Bob"}, {155, 155}) ==
                std::vector<std::string>{"Alice", "Bob"}));
    }
    {
        Sol4083 s;
        assert(s.minDeletions({1, 1, 2, 2, 2, 3}) == 3);
        assert(s.minDeletions({5}) == 0);
        assert(s.minDeletions({}) == 0);
    }
    {
        Sol0260 s;
        auto res1 = s.singleNumber({1, 2, 1, 3, 2, 5});
        std::sort(res1.begin(), res1.end());
        assert((res1 == std::vector<int>{3, 5}));
        auto res2 = s.singleNumber({INT_MIN, 0, 1, 1});
        std::sort(res2.begin(), res2.end());
        assert((res2 == std::vector<int>{INT_MIN, 0}));
    }
    {
        Sol1561 s;
        std::vector<int> p1{2, 4, 1, 2, 7, 8};
        assert(s.maxCoins(p1) == 9);
        std::vector<int> p2{9, 8, 7, 6, 5, 1, 2, 3, 4};
        assert(s.maxCoins(p2) == 18);
    }
    {
        Sol0458 s;
        assert(s.poorPigs(1000, 15, 60) == 5);
        assert(s.poorPigs(4, 15, 15) == 2);
        assert(s.poorPigs(1, 15, 15) == 0);
        assert(s.poorPigs(125, 1, 4) == 3);
    }
    std::cout << "ALL_OPTIMIZED_CPP_PASSED\n";
    return 0;
}
"""
        opt_dir = ROOT / "optimized-solutions"
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            src = td_path / "driver.cpp"
            exe = td_path / "driver.exe"
            src.write_text(driver_code, encoding="utf-8")
            comp = subprocess.run(
                [
                    gpp,
                    "-std=c++17",
                    "-Wall",
                    "-Wextra",
                    "-Werror",
                    "-I",
                    str(opt_dir),
                    str(src),
                    "-o",
                    str(exe),
                ],
                capture_output=True,
                text=True,
                timeout=30,
            )
            self.assertEqual(comp.returncode, 0, comp.stderr)
            try:
                run = subprocess.run([str(exe)], capture_output=True, text=True, timeout=15)
            except OSError as exc:
                if getattr(exc, "winerror", None) == 4551:
                    self.skipTest(
                        "C++17 compilation/linking succeeded; Windows Application Control blocked executing temporary binary"
                    )
                raise
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertIn("ALL_OPTIMIZED_CPP_PASSED", run.stdout)


if __name__ == "__main__":
    unittest.main()
