from cipherpilot import utils


def test_random_passphrase_is_repeatable_with_seed() -> None:
    phrase_one = utils.random_passphrase(length=6, alphabet="abcd", seed=42)
    phrase_two = utils.random_passphrase(length=6, alphabet="abcd", seed=42)
    assert phrase_one == phrase_two
    assert set(phrase_one) <= set("abcd")


def test_merge_tags_skips_duplicates() -> None:
    combined = utils.merge_tags(["alpha", "beta"], ["beta", "gamma"])
    assert combined == ["alpha", "beta", "gamma"]


def test_difficulty_score_defaults_to_medium() -> None:
    assert utils.difficulty_score(None) == 2
    assert utils.difficulty_score("unknown") == 2
