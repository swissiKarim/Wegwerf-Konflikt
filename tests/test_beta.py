from app.hub import FEATURES


def test_beta_in_features():
    assert "beta" in FEATURES, "'beta' must be in FEATURES"


def test_beta_after_core():
    core_idx = FEATURES.index("core")
    beta_idx = FEATURES.index("beta")
    assert beta_idx == core_idx + 1, "'beta' must appear directly after 'core'"
