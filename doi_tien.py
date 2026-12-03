"""Nghiệp vụ quầy đổi tiền mới dịp Tết của Vietcombank chi nhánh Hoàn Kiếm.

Khách đổi một số tiền (bội của 10.000đ, tối đa 3.000.000đ) sang tiền mới các mệnh giá trong DENOMS.
"Một cách đổi" là một bộ số tờ của từng mệnh giá (không quan tâm thứ tự đưa tờ).
"""
from functools import lru_cache
import timeit

DENOMS = [500000, 200000, 100000, 50000, 20000, 10000]
MAX_AMOUNT = 3000000


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_amount(text):
    text = text.strip()
    if not text.isdigit() or int(text) % 10000 or not 10000 <= int(text) <= MAX_AMOUNT:
        raise ValueError("Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ")
    return int(text)


def count_ways_v1(amount, i=0):
    if amount == 0:
        return 1
    if amount < 0 or i >= len(DENOMS):
        return 0
    return count_ways_v1(amount - DENOMS[i], i) + count_ways_v1(amount, i + 1)


@lru_cache(maxsize=None)
def _count_ways_v2_cached(amount, i):
    if amount == 0:
        return 1
    if amount < 0 or i >= len(DENOMS):
        return 0
    return _count_ways_v2_cached(amount - DENOMS[i], i) + _count_ways_v2_cached(amount, i + 1)


def count_ways_v2(amount, i=0):
    return _count_ways_v2_cached(amount, i)


count_ways_v2.cache_clear = _count_ways_v2_cached.cache_clear


def fewest_notes(amount, i=0):
    if amount <= 0 or i >= len(DENOMS):
        return []
    denom = DENOMS[i]
    count = amount // denom
    rest = fewest_notes(amount - count * denom, i + 1)
    if count > 0:
        return [(denom, count)] + rest
    return rest


def benchmark(amounts, number=1):
    results = []
    for amount in amounts:
        t1 = timeit.timeit(lambda a=amount: count_ways_v1(a), number=number) * 1000
        if hasattr(count_ways_v2, "cache_clear"):
            count_ways_v2.cache_clear()
        t2 = timeit.timeit(lambda a=amount: count_ways_v2(a), number=number) * 1000
        results.append((amount, t1, t2))
    return results
