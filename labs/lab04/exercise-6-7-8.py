# Exercise 6: Overdraft Days
def find_overdraft_days(balance, transactions):
    overdraft_days = []

    for i in range(len(transactions)):
        balance += transactions[i]

        if balance < 0:
            overdraft_days.append(i)

    return overdraft_days

print(find_overdraft_days(100, [-50, -80, -10, 200, -300]))
print(find_overdraft_days(50, [20, -10]))
print(find_overdraft_days(0, [-1, 1, -1]))

# Exercise 7: Longest Dry Spell
def get_dry_spells(rainfall):
    dry_spells = []
    count = 0

    for i in range(len(rainfall)):
        if rainfall[i] == 0:
            count += 1
        else:
            if count > 0:
                dry_spells.append(count)
                count = 0

    if count > 0:
        dry_spells.append(count)

    return dry_spells

def find_longest_dry_spell(rainfall):
    dry_spells = get_dry_spells(rainfall)

    if len(dry_spells) == 0:
        return 0

    longest = max(dry_spells)

    return longest

print(find_longest_dry_spell([0, 0, 5, 0, 0, 0, 2, 0]))
print(find_longest_dry_spell([0, 4, 0, 0]))
print(find_longest_dry_spell([0, 0, 0]))
print(find_longest_dry_spell([1, 2]))

# Exercise 8: Personal Bests
def find_personal_bests(race_times):
    personal_bests = []

    if len(race_times) == 0:
        return personal_bests

    best_time = race_times[0]
    personal_bests.append(0)

    for i in range(1, len(race_times)):
        if race_times[i] < best_time:
            personal_bests.append(i)
            best_time = race_times[i]

    return personal_bests

print(find_personal_bests([60, 50, 55, 52]))
print(find_personal_bests([60, 58, 59, 55, 55, 57]))
print(find_personal_bests([50, 52, 54]))
print(find_personal_bests([]))