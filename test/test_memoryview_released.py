# SPDX-License-Identifier: MPL-2.0

import pytest

import orjson


def test_loads_memoryview_control():
    """
    loads() of a memoryview that is not released still works
    """
    assert orjson.loads(memoryview(b'{"a":1}')) == {"a": 1}


def test_loads_released_memoryview():
    """
    loads() of a released memoryview raises JSONDecodeError instead of reading the
    freed buffer
    """
    view = memoryview(bytearray(b'{"a":1}'))
    view.release()
    with pytest.raises(orjson.JSONDecodeError):
        orjson.loads(view)


def test_loads_released_memoryview_after_exporter_resized():
    """
    the exporter's buffer is reallocated after release, which previously made loads()
    read freed memory and crash
    """
    buf = bytearray(b'{"a":1}' + b" " * 4096)
    view = memoryview(buf)
    view.release()
    buf[:] = b"x" * (len(buf) * 64)
    with pytest.raises(orjson.JSONDecodeError):
        orjson.loads(view)
