from app.hub import FEATURES


def test_alpha_in_features():
    assert "alpha" in FEATURES, "Expected 'alpha' to be in FEATURES"
