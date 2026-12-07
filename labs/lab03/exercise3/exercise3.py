# Lab 03 Exercise 3: Cinema Seat Finder
def has_adjacent_seats(seats):
    for i in range(len(seats)):
        if seats[i] == 0 and seats[i + 1] == 0:
            return True
    return False

row = [1, 0, 0, 1, 0, 1, 0, 0]
adjacent_seats = has_adjacent_seats(row)
print(f"Adjacent empty seat: {adjacent_seats}")