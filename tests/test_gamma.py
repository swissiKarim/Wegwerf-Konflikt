from app.hub import FEATURES


def test_gamma_in_features():
    assert "gamma" in FEATURES


def test_gamma_directly_after_core():
    idx_core = FEATURES.index("core")
    assert FEATURES[idx_core + 1] == "gamma"
