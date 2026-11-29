votes_count_global = None


def check_votes_count(votes_count):
    global votes_count_global
    votes_count_global = votes_count
    return votes_count


def vote(votes):
    global votes_count_global
    votes_count_global = None

    votes_count = {}
    for candidate in votes:
        votes_count.setdefault(candidate, 0)
        votes_count[candidate] += 1

    votes_count_global = check_votes_count(votes_count)

    max_votes = max(votes_count.values())
    winners = []
    for candidate in votes_count:
        if votes_count[candidate] == max_votes:
            winners.append(candidate)

    if len(winners) == 1:
        return winners[0]
    return 'Нужен второй тур выборов'


if __name__ == '__main__':
    citizens_votes = [
        [3, 2, 3, 2, 1, 1, 1, 3, 1, 1],
        [1, 1, 2, 1, 2, 1, 3, 3, 3, 3, 2, 1, 2, 1, 1],
        [1, 2, 2, 3, 2, 1, 1, 3, 2, 3, 2, 2, 3, 3, 1, 2, 1, 3, 3, 1],
        [2, 2, 1, 3, 3, 2, 3, 1, 1, 2, 1, 2, 2, 2, 3],
        [3, 3, 2, 2, 1, 3, 1, 2, 3, 1, 2, 2, 1, 3, 3],
    ]
    for votes in citizens_votes:
        print(vote(votes))
