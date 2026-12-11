# Benchmarks

Timed locally on this machine (Python 3.12.3; the grader runs Python
3.13.17, same algorithm, same order of magnitude). Wall time includes
the interpreter start (~0.03 s). Caps: 1 s per public example, 1.5 s
for the practice test, 1.05-1.28 s per hidden test. The kit's reference
program took 0.23-0.32 s of wall time on a hidden test.

## Kit examples (all correct)

| case | time |
|---|---|
| ex1-brief | 0.031 s |
| ex2-brief | 0.038 s |
| ex3-brief | 0.029 s |
| ex4-one-vertex | 0.027 s |
| ex5-edges | 0.033 s |
| ex6-no-edges | 0.030 s |
| p1-practice (17,600 vertices, 50,600 edges) | 0.124 s |

## Generated stress tests at hidden-test scale

Built to mirror the hidden tests' shapes (seed 42):

| test | shape | median of 3 | answer |
|---|---|---|---|
| dense | 390 vertices, 77,865 edges, weights to 2^62 | 0.171 s | 5469840452540670612 |
| chain | 49,800-vertex path + 9,201 extra edges | 0.154 s | 98190794786436923731199 |
| star | 39,600 vertices, 58,080 edges | 0.135 s | 72589268632571847765758 |
| disconn | 21,120 vertices, one isolated vertex | 0.154 s | -1 |
| zeros | 21,120 vertices, tree mostly weight 0, some near 2^62 | 0.129 s | 2041286048516812592259 |
| repw | 27,720 vertices, 87,120 edges, weights only 1/2/3 | 0.171 s | 32073 |

## Variant tried and rejected

Building edges with `list(zip(nums[4::3], nums[2::3], nums[3::3]))`
instead of the comprehension: dense 0.142 s vs 0.158 s, practice 0.123 s
vs 0.128 s, but repw 0.186 s vs 0.178 s. No clear win, within run noise,
so the comprehension version stands.
