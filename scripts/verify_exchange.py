#!/usr/bin/env python3
"""Check the algebra and finite examples. Run with Python 3 and NumPy."""

from itertools import product
from math import comb, isclose, log2, prod, sqrt

import numpy as np


TOLERANCE = 2e-12


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=TOLERANCE, rtol=TOLERANCE)


def binary_entropy(p):
    return -sum(x * log2(x) for x in (p, 1 - p) if x > 0)


def entropy(vector):
    weights = np.linalg.svd(vector, compute_uv=False) ** 2
    close(weights.sum(), 1)
    return -sum(p * log2(p) for p in weights if p > 0)


def subsets(count):
    return list(product((0, 1), repeat=count))


def good_count(blocks, capacity):
    return sum(comb(blocks, j) for j in range(min(blocks, capacity) + 1))


def character(flag, subset):
    return (-1) ** sum(y * s for y, s in zip(flag, subset))


def check_control(blocks, capacity):
    good = [s for s in subsets(blocks) if sum(s) <= capacity]
    for subset in good:
        probability = 1.0
        remaining = capacity
        for i, bit in enumerate(subset):
            length = blocks - i
            probability *= good_count(length - 1, remaining - bit) / good_count(length, remaining)
            remaining -= bit
        close(probability, 1 / len(good))


def exchange_tensor(data, subset):
    blocks = len(subset)
    for j, bit in enumerate(subset):
        if bit:
            data = data.swapaxes(j, j + blocks)
    return data


def routed_tensor(data, subset, capacity, dimension):
    """Apply pack, bank exchange and unpack with the spare bank slots explicit."""
    blocks = len(subset)
    reference = data.shape[-1]
    full = np.zeros((dimension,) * (2 * blocks + 2 * capacity) + (reference,), dtype=complex)
    # Axis order: Alice data, Bob data, Alice bank, Bob bank, external reference.
    vacuum = (slice(None),) * (2 * blocks) + (0,) * (2 * capacity) + (slice(None),)
    full[vacuum] = data
    moves = []
    slot = 0
    for j, bit in enumerate(subset):
        if bit:
            moves.extend(((j, 2 * blocks + slot), (blocks + j, 2 * blocks + capacity + slot)))
            slot += 1
    for a, b in moves:
        full = full.swapaxes(a, b)
    for slot in range(capacity):
        full = full.swapaxes(2 * blocks + slot, 2 * blocks + capacity + slot)
    for a, b in reversed(moves):
        full = full.swapaxes(a, b)
    output = full[vacuum]
    close(np.linalg.norm(output), np.linalg.norm(full))
    return output


def check_instruments(blocks, dimension):
    rng = np.random.default_rng(3917)
    shape = (dimension,) * (2 * blocks) + (2,)
    data = rng.normal(size=shape) + 1j * rng.normal(size=shape)
    data /= np.linalg.norm(data)
    strings = subsets(blocks)
    for capacity in range(blocks + 1):
        check_control(blocks, capacity)
        good = [s for s in strings if sum(s) <= capacity]
        routed = {}
        for s in good:
            routed[s] = routed_tensor(data, s, capacity, dimension)
            close(routed[s], exchange_tensor(data, s))
        total_probability = 0.0
        for y in strings:
            output = sum(character(y, s) * routed[s] for s in good) / sqrt(2**blocks * len(good))
            total_probability += np.vdot(output, output).real
            if capacity == blocks:
                direct = data.copy()
                for j, bit in enumerate(y):
                    direct = (direct + (-1) ** bit * direct.swapaxes(j, j + blocks)) / 2
                close(output, direct)
            # For the orthogonal input, each exchanged string labels one basis vector.
            ideal = np.array([character(y, s) / len(strings) for s in strings])
            approx = np.array([character(y, s) / sqrt(len(strings) * len(good)) if s in good else 0 for s in strings])
            close(np.vdot(ideal, ideal), 1 / len(strings))
            close(np.vdot(approx, approx), 1 / len(strings))
            output_difference = np.outer(ideal, ideal) - np.outer(approx, approx)
            trace_distance = np.abs(np.linalg.eigvalsh(output_difference)).sum() / 2
            close(trace_distance * len(strings), sqrt(1 - len(good) / len(strings)))
        close(total_probability, 1)


def probe_vectors(dimension):
    bell = np.eye(dimension) / sqrt(dimension)
    product_input = np.einsum('ij,kl->ijkl', bell, bell)
    swapped = product_input.swapaxes(0, 2)
    u = product_input.reshape(dimension**2, dimension**2)
    v = swapped.reshape(u.shape)
    a = 1 / dimension
    w = (v - a * u) / sqrt(1 - a**2)
    return u, w


def check_entanglement_gain(dimension, t):
    u, w = probe_vectors(dimension)
    psi = sqrt(1 - t) * u - sqrt(t) * w
    swapped = psi.reshape((dimension,) * 4).swapaxes(0, 2).reshape(psi.shape)
    gain = -entropy(psi)
    probability = 0.0
    for sign in (1, -1):
        branch = (psi + sign * swapped) / 2
        p = np.vdot(branch, branch).real
        probability += p
        gain += p * entropy(branch / sqrt(p))
    close(probability, 1)
    a = 1 / dimension
    b = sqrt(1 - a**2)
    q_gain = b**2 * (0.5 - t) + a * b * sqrt(t * (1 - t))
    expected = binary_entropy((1 + a) / 2) + q_gain * log2(dimension**2 - 1) - binary_entropy(t)
    close(gain, expected)
    return gain


def kronecker(matrices):
    joint = np.ones((1, 1))
    for matrix in matrices:
        joint = np.kron(joint, matrix)
    return joint


def finite_converse(blocks, dimension, capacity, rank, check_matrices=False):
    strings = subsets(blocks)
    high = [s for s in strings if sum(s) > capacity]
    a = 1 / dimension
    m = dimension**2 - 1
    average_high = average_coherence = largest_schmidt_weight = 0.0
    if check_matrices:
        u, w = probe_vectors(dimension)
        terms = {s: kronecker(w if bit else u for bit in s) for s in high}
    for y in strings:
        plus = [(1 + (-1)**bit * a) / 2 for bit in y]
        flag_probability = prod(plus)
        weights = {s: prod((1 - p) if bit else p for p, bit in zip(plus, s)) for s in high}
        h = sum(weights.values())
        average_high += flag_probability * h
        average_coherence += flag_probability * sqrt(h * (1 - h))
        lam = max(weight / (h * m**sum(s)) for s, weight in weights.items())
        largest_schmidt_weight = max(largest_schmidt_weight, lam)
        if check_matrices:
            high_vector = sum(character(y, s) * sqrt(weight / h) * terms[s] for s, weight in weights.items())
            largest = np.linalg.svd(high_vector, compute_uv=False)[0]**2
            close(largest, lam)
    q = (1 - a*a) / 2
    close(average_high, sum(comb(blocks, j) * q**j * (1 - q)**(blocks - j) for j in range(capacity + 1, blocks + 1)))
    ideal_distance = np.hypot(average_high, average_coherence)
    simulation_distance = sqrt(min(1, rank * largest_schmidt_weight))
    return max(0.0, ideal_distance - simulation_distance)


def main():
    for blocks, dimension in ((2, 2), (2, 3), (3, 2)):
        check_instruments(blocks, dimension)
        for capacity in range(blocks):
            finite_converse(blocks, dimension, capacity, dimension**(2 * capacity), check_matrices=True)
    print('Reference-entangled routing, instrument probabilities, sharp truncation and shell Schmidt weights passed.')
    for dimension in (2, 3, 4, 8):
        gain = check_entanglement_gain(dimension, 0)
        print(f'D={dimension}, local-probe lower bound {gain:.10f} ebits/block')
    paid_gain = check_entanglement_gain(4, 1 / 1024)
    close(paid_gain, 2.800577215543589)
    print(f'D=4, paid-probe lower bound {paid_gain:.12f} after subtracting input entanglement')
    blocks, capacity, dimension = 3, 1, 4096
    lower = finite_converse(blocks, dimension, capacity, dimension**(2 * capacity))
    frontier = sqrt(1 - good_count(blocks, capacity) / 2**blocks)
    assert 0 <= frontier - lower < 0.001
    print(f'B={blocks}, k={capacity}, D={dimension}, rank D^(2k): lower {lower:.7f}, frontier {frontier:.7f}')
    global_rate = 2 * log2(4)
    middle_rate = log2(4)
    fine_upper_rate = 1 + log2(4)
    assert middle_rate < paid_gain <= fine_upper_rate < global_rate
    assert isclose(binary_entropy(0.5), 1)
    print(f'Rates per original pair: global {global_rate:g}, middle {middle_rate:g}, fine [{paid_gain:.7f}, {fine_upper_rate:g}].')


if __name__ == '__main__':
    main()
