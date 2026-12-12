#!/usr/bin/env python3
"""Illustrative byte model, not an encoder or a conforming implementation."""
import json

MAX = (1 << 63) - 1

def uleb_size(n):
    if not 0 <= n <= MAX:
        raise ValueError('unsigned value outside v0.1c range')
    return max(1, (n.bit_length() + 6) // 7)

def same_board(distance, time=None):
    if distance < 1:
        raise ValueError('citation distance must be positive')
    return 2 + uleb_size(distance) + (0 if time is None else uleb_size(time))

def cross_board(path_bytes, target_position, time=None):
    if path_bytes < 0 or target_position < 1:
        raise ValueError('invalid path size or target position')
    # One transport selector, length-prefixed opaque board path, then the
    # target-board absolute position. Lead+move are counted separately.
    return 2 + 1 + uleb_size(path_bytes) + path_bytes + uleb_size(target_position) + (0 if time is None else uleb_size(time))

def beta_two_example():
    # Illustrative explicit fields: one-byte operation, 3 digest+index IDs,
    # stratum, two parent digests, 32-byte key, one-byte time, lifecycle,
    # three argument IDs and two-byte quantity. Not a beta-two wire codec.
    return 1 + 3 * 33 + 1 + 1 + 2 * 32 + 32 + 1 + 1 + 3 * 33 + 2

def verify():
    assert [uleb_size(n) for n in (0, 127, 128, 16383, 16384, MAX)] == [1, 1, 2, 2, 3, 9]
    assert beta_two_example() == 301
    assert same_board(1, 30) == 4
    assert same_board(1) == 3
    assert cross_board(3, 4, 30) == 9
    assert cross_board(127, 4) == 132
    assert cross_board(128, 4) == 134
    print(json.dumps({'beta_two_illustrative': beta_two_example(), 'w02_same_with_time': same_board(1, 30), 'same_no_time': same_board(1), 'cross_example': cross_board(3, 4, 30), 'distance_curve': {str(n): same_board(n, 30) for n in (1, 127, 128, 16383, 16384)}, 'path_curve_no_time': {str(n): cross_board(n, 4) for n in (0, 1, 3, 127, 128)}}, indent=2))

if __name__ == '__main__':
    verify()
