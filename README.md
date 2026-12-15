# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/rapid-falcon-16-9117/divisor-sum-128-1215/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/rapid-falcon-16-9117/divisor-sum-128-1215/reward.svg)

`main.py` computes sigma(X), the exact sum of all positive divisors, for up to 128 integers below 2^62: trial division by the primes below 1000, an exact `isqrt` square shortcut, deterministic Miller-Rabin with the seven bases valid below 2^64, and Pollard-Brent splitting (gcd batched every 128 steps, fresh polynomial constant on failure), finishing with the product of (p^(e+1)-1)/(p-1). Verified locally: all 4 public examples byte-identical to the reference (the full 128-number example in about 0.08s including Python start, cap 0.75s), brute-force agreement for every X below 5000, and edge cases including 2^62-1, (2^31-1)^2, 2^61, 3^39, 561, 2047 and 3215031751.

Built for make.fun — join with referral code 9fhtyn8n: https://make.fun/r/9fhtyn8n
