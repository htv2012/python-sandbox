import pytest
from change_tracker_dict import MISSING, ChangeTrackerDict


@pytest.fixture
def original():
    return {"a": 1, "b": 2}


@pytest.fixture
def tracked(request, original):
    return ChangeTrackerDict(original)


def test_no_change(tracked):
    assert not tracked.dirty


def test_deletion(tracked):
    del tracked["a"]
    assert [{"action": "del", "key": "a", "prev_value": 1}] == tracked.changes


def test_pop_existing_key_with_default(tracked):
    assert tracked.pop("a", "default") == 1
    assert [{"action": "del", "key": "a", "prev_value": 1}] == tracked.changes


def test_pop_existing_key_without_default(tracked):
    tracked.pop("a")
    assert [{"action": "del", "key": "a", "prev_value": 1}] == tracked.changes


def test_pop_non_existing_key_with_default(tracked):
    assert tracked.pop("foo", "bar") == "bar"
    assert [] == tracked.changes


def test_pop_without_default(tracked):
    with pytest.raises(KeyError, match="foo"):
        tracked.pop("foo")


def test_addition(tracked):
    tracked["c"] = "foo"
    assert [
        {"action": "set", "key": "c", "prev_value": MISSING, "value": "foo"}
    ] == tracked.changes


def test_update(tracked):
    tracked["a"] = "bar"
    assert [{"action": "set", "key": "a", "prev_value": 1, "value": "bar"}]


def test_update_many(tracked):
    tracked.update({"a": "bar", "c": "foo"})
    assert [
        {"action": "set", "key": "a", "prev_value": 1, "value": "bar"},
        {"action": "set", "key": "c", "prev_value": MISSING, "value": "foo"},
    ] == tracked.changes


def test_add_then_delete(tracked, original):
    tracked["new"] = "foo"
    del tracked["new"]
    assert dict(tracked) == original


def test_add_then_delete_existing_key(tracked):
    tracked["a"] = "foo"
    del tracked["a"]
    assert dict(tracked) == {"b": 2}


@pytest.mark.parametrize(
    "iterable, value, expected",
    [
        pytest.param(
            ["a", "b", "c"], None, {"a": None, "b": None, "c": None}, id="without value"
        ),
        pytest.param("ab", -9, {"a": -9, "b": -9}, id="with value"),
    ],
)
def test_from_keys(iterable, value, expected):
    if value is None:
        tracked = ChangeTrackerDict.fromkeys(iterable)
    else:
        tracked = ChangeTrackerDict.fromkeys(iterable, value)

    assert tracked.changes == []
    assert dict(tracked) == expected
