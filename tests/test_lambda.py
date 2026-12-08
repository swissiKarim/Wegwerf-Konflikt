from app.hub import FEATURES


def test_lambda_in_features():
    assert "lambda" in FEATURES
