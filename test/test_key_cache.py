# SPDX-License-Identifier: MPL-2.0

import orjson

# Two different keys with the same 64-bit xxh3 hash. The key cache is indexed by that
# hash, so loads() must compare the key bytes before reusing a cached key.
KEY_A = "oAGU?{vIl4"
KEY_B = "`nj|abFCx$"


def test_colliding_keys_are_not_swapped():
    assert orjson.loads('{"%s":1}' % KEY_A) == {KEY_A: 1}
    assert orjson.loads('{"%s":2}' % KEY_B) == {KEY_B: 2}


def test_colliding_keys_in_one_document():
    assert orjson.loads('{"%s":1,"%s":2}' % (KEY_A, KEY_B)) == {KEY_A: 1, KEY_B: 2}
    assert orjson.loads('{"%s":3,"%s":4}' % (KEY_B, KEY_A)) == {KEY_B: 3, KEY_A: 4}
