"""Verify both computations in Erdos708_Research_Note.pdf.

Run with Python 3.10 or later, using only the standard library.
Checks the finite inequalities in the general upper proof, then scans the
100-original example's interval in full and checks a 177-element cover.
"""

from collections import Counter
from itertools import combinations_with_replacement, product
from math import comb, isqrt, prod


LOW = (167, 173, 179, 181, 191, 193, 197, 199)
HIGH = (233, 239, 241, 251, 257, 263, 269, 271)


def is_prime(number):
    return number >= 2 and all(number % d for d in range(2, isqrt(number) + 1))


def chinese_remainder(congruences):
    value, period = 0, 1
    for remainder, modulus in congruences:
        step = ((remainder - value) * pow(period, -1, modulus)) % modulus
        value += period * step
        period *= modulus
    return value


def valuation(number, prime):
    exponent = 0
    while number % prime == 0:
        number //= prime
        exponent += 1
    return exponent


def capacity(savings):
    return (2 * savings + 3) ** 2 // 24


def component_candidates(savings):
    """Generate the three-bound estimate for each parameter tuple on page 5."""
    for good in range((savings + 1) // 2 + 1):
        incidence_saving = savings - good
        max_vertices = incidence_saving + 1
        for high in range(max_vertices - good + 1):
            for bad in range(max_vertices - good - high + 1):
                vertices = good + high + bad
                if vertices < 2:
                    continue
                by_pairs = good + comb(vertices, 2) - comb(high, 2)
                for anchors in range(1, incidence_saving + 1):
                    degree_sum = min(
                        incidence_saving + anchors - good - high + bad,
                        (anchors + 1) * bad,
                        bad * (vertices - 1),
                    )
                    crossing = min(degree_sum, bad * (good + high))
                    bad_edges = (degree_sum + crossing) // 2
                    by_degrees = comb(good + 1, 2) + good * high + bad_edges
                    by_fibers = good + comb(incidence_saving - anchors + 2, 2) + anchors - 1
                    bound = min(by_degrees, by_pairs, by_fibers)
                    yield bound, (good, bad, high, anchors)


def check_masks(savings, target, good, bad, high, anchors):
    """Inspect every connected incidence pattern that could reach target."""
    vertices = good + bad + high
    incidence_saving = savings - good
    excess_memberships = incidence_saving + anchors - vertices
    assert incidence_saving == vertices - 1
    patterns = 0
    group_starts = {0, good, good + bad}

    def visit(masks, budget):
        nonlocal patterns
        index = len(masks)
        if index < vertices:
            least_mask = 1 if index in group_starts else masks[-1]
            for mask in range(least_mask, 1 << anchors):
                cost = mask.bit_count() - 1
                if cost <= budget:
                    visit(masks + [mask], budget - cost)
            return
        if budget:
            return
        for bit in range(anchors):
            if sum(bool(mask & (1 << bit)) for mask in masks) < 2:
                return
        reached = masks[0]
        while True:
            previous = reached
            for mask in masks:
                if mask & reached:
                    reached |= mask
            if previous == reached:
                break
        if reached.bit_count() != anchors:
            return

        degree = [0] * vertices
        possible_edges = 0
        for left in range(good + bad):
            for right in range(left + 1, vertices):
                if masks[left] & masks[right]:
                    possible_edges += 1
                    degree[left] += 1
                    degree[right] += 1
        if possible_edges + good < target:
            return
        patterns += 1
        excess = [max(0, degree[i] - masks[i].bit_count() - 1)
                  for i in range(good, good + bad)]
        omitted = max(max(excess, default=0), (sum(excess) + 1) // 2)
        assert possible_edges + good - omitted < target

    visit([], excess_memberships)
    return patterns


def check_component_bounds():
    bounds = [max([int(s == 1)] + [b for b, _ in component_candidates(s)])
              for s in range(1, 16)]
    assert bounds == [1, 3, 4, 6, 8, 11, 13, 15, 18, 22, 26, 30, 35, 40, 45]
    assert all(7 * bounds[s - 1] <= 13 * s for s in range(1, 8))
    assert all(bounds[s - 1] <= capacity(s) for s in range(8, 16))
    print("Component bounds checked for savings 1 through 15:", bounds)
    counts = {}
    for savings, target in [(6, 11), (7, 13)]:
        for bound, params in component_candidates(savings):
            if bound >= target:
                counts[(savings, *params)] = check_masks(savings, target, *params)
        bounds[savings - 1] = min(bounds[savings - 1], target - 1)
    assert counts == {
        (6, 0, 5, 2, 3): 96, (7, 0, 6, 2, 3): 378,
        (7, 0, 5, 3, 4): 272, (7, 0, 6, 2, 4): 756,
        (7, 1, 4, 2, 3): 123, (7, 1, 5, 1, 3): 180,
    }
    combined = [0]
    for savings in range(1, 16):
        combined.append(max(bounds[t - 1] + combined[savings - t]
                            for t in range(1, savings + 1)))
    small_upper = []
    for n in range(1, 14):
        min_saving = next(s for s, cap in enumerate(combined) if cap >= n)
        small_upper.append(2 * n - min_saving)
    assert small_upper == [1, 2, 4, 5, 6, 8, 9, 11, 12, 14, 15, 17, 18]
    print("Six incidence-pattern checks passed. Upper bounds for n=1..13:", small_upper)


def main():
    check_component_bounds()
    primes = LOW + HIGH
    assert len(set(primes)) == 16 and all(is_prime(p) for p in primes)
    pairs = list(combinations_with_replacement(LOW, 2)) + list(product(LOW, HIGH))
    originals = {p * q for p, q in pairs}
    demand = Counter(p for pair in pairs for p in pair)
    length = max(originals)
    assert len(originals) == 100 and length == 53929
    congruences = [(p * p, p**3) for p in LOW]
    congruences += [(q * (q - 1) // 2, q * q) for q in HIGH]
    center = chinese_remainder(congruences)
    for remainder, modulus in congruences:
        assert center % modulus == remainder
    first, last = center - length // 2, center + length // 2
    assert first > 0 and last - first + 1 == length

    # Compute the exact relevant exponent sum at all 53,929 positions.
    # Store a matching cover independently by taking the first available
    # noncentral multiples for each prime's outstanding demand.
    counts = [0] * length
    selected = {center}
    for p in primes:
        residual = demand[p] - valuation(center, p)
        assert residual >= 0
        for number in range(first + (-first % p), last + 1, p):
            counts[number - first] += valuation(number, p)
            if number != center and residual:
                selected.add(number)
                residual -= 1
        assert residual == 0

    middle = center - first
    center_units = counts[middle]
    counts[middle] = 0
    assert center_units == 24 and max(counts) == 1
    total_demand = sum(demand.values())
    lower_bound = min(total_demand, 1 + total_demand - center_units)
    assert len(selected) == lower_bound == 177
    assert min(selected) >= first and max(selected) <= last
    assert prod(selected) % prod(originals) == 0

    print(f"Originals: {len(originals)}; interval length: {length}")
    print(f"Center: {center}")
    print(f"Interval: [{first}, {last}]")
    print(f"Required prime units: {total_demand}; center units: {center_units}")
    print(f"Maximum units at any other position: {max(counts)}")
    print(f"Exact minimum: {lower_bound}; verified cover size: {len(selected)}")


if __name__ == "__main__":
    main()
