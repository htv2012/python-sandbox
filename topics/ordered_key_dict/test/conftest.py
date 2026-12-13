import pytest

from ordered_key_dict import OrderedKeyDict


@pytest.fixture
def okd() -> OrderedKeyDict:
    return OrderedKeyDict()
