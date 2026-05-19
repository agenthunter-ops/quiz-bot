from services.sm2 import schedule_next_review


def test_sm2_again_resets_interval():
    result = schedule_next_review(rating="Again", review_count=3, interval_days=12, ease_factor=2.3)
    assert result.quality_score == 1
    assert result.next_interval_days == 1
    assert result.next_ease_factor >= 1.3


def test_sm2_good_sets_second_interval_to_six_days():
    result = schedule_next_review(rating="Good", review_count=1, interval_days=1, ease_factor=2.5)
    assert result.quality_score == 4
    assert result.next_interval_days == 6


def test_sm2_easy_grows_interval_after_second_review():
    result = schedule_next_review(rating="Easy", review_count=4, interval_days=10, ease_factor=2.6)
    assert result.next_interval_days >= 20
    assert result.next_ease_factor >= 2.6
