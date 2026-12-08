from app.hub import FEATURES


def test_gamma_in_features():
    assert "gamma" in FEATURES


def test_gamma_after_delta():
    idx_delta = FEATURES.index("delta")
    idx_gamma = FEATURES.index("gamma")
    assert idx_gamma == idx_delta + 1, "'gamma' must appear directly after 'delta'"
