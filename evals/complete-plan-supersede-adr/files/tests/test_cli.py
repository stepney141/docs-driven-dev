from logsum.cli import summarize


def test_single_value_path():
    assert list(summarize([("/a", 10.0)]))[0][:2] == ("/a", 1)
