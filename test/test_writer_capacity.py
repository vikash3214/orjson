# SPDX-License-Identifier: MPL-2.0

import pytest

import orjson

from .util import numpy

# The longest float text orjson writes is 24 characters.
FLOAT = -2.2250738585072014e-308


def test_strings_then_floats():
    """
    numbers written after strings get reserved buffer space before each separator,
    so a layout that leaves little free space does not overflow the output buffer
    """
    lengths = [298, 7, 190, 32, 61, 8, 11, 19, 26, 3, 3, 3, 2]
    obj = ["\x01" * n for n in lengths] + [""] + [FLOAT, FLOAT, FLOAT]
    assert orjson.loads(orjson.dumps(obj)) == obj


def test_nested_arrays_after_strings():
    """
    closing brackets of deeply nested arrays get reserved buffer space, so a layout
    that leaves little free space does not overflow the output buffer
    """
    lengths = [238, 127, 40, 120, 48, 31]
    nested = [""]
    for _ in range(202 - 1):
        nested = [nested]
    obj = ["\x01" * n for n in lengths] + [nested]
    assert orjson.loads(orjson.dumps(obj)) == obj


@pytest.mark.skipif(numpy is None, reason="numpy is not installed")
def test_numpy_float64_max_length_values():
    """
    NumPy float64 arrays reserved 24 bytes per element, but a 24-character value
    plus its separator needs 25, so longer arrays overflowed the output buffer
    """
    for n in range(1, 400):
        arr = numpy.array([FLOAT] * n, dtype=numpy.float64)
        assert (
            orjson.loads(orjson.dumps(arr, option=orjson.OPT_SERIALIZE_NUMPY))
            == arr.tolist()
        )
