from app.hub import FEATURES


def test_beta_in_features():
    assert "beta" in FEATURES, "'beta' must be in FEATURES"
