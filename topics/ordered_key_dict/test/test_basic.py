def test_instantiate(okd):
    assert okd is not None


def test_len(okd):
    assert len(okd) == 0


def test_iter(okd):
    assert list(okd) == []
