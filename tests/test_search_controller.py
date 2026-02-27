from hamcrest import assert_that, has_length, greater_than

from bluesky_tools.domain.controller import SearchController


def test_ask_returns_results() -> None:
    controller = SearchController()
    results = controller.ask("anything")
    assert_that(results, has_length(greater_than(0)))
