import pytest

import vote as voting


@pytest.mark.parametrize(
    'votes, expected, counts',
    [
        ([1, 1, 2, 3, 1], 1, {1: 3, 2: 1, 3: 1}),
        ([2, 3, 3, 2], 'Нужен второй тур выборов', {2: 2, 3: 2}),
        ([5], 5, {5: 1}),
        ([3, 3, 3], 3, {3: 3}),
        ([1, 2, 3], 'Нужен второй тур выборов', {1: 1, 2: 1, 3: 1}),
        ([3, 2, 3, 2, 1, 1, 1, 3, 1, 1], 1, {3: 3, 2: 2, 1: 5}),
    ],
)
def test_vote(votes, expected, counts):
    assert voting.vote(votes) == expected
    assert voting.votes_count_global == counts
