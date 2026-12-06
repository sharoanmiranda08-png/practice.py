
balls = input().split()

total = 0
wickets = 0
runs = 0
legal = 0
over = 1

for ball in balls:
    if ball == "Wd" or ball == "Nb":
        runs += 1
        total += 1

    elif ball == "W":
        wickets += 1
        legal += 1

    else:
        runs += int(ball)
        total += int(ball)
        legal += 1

    if legal == 6:
        print("Over", str(over) + ":", runs, "runs, Score", str(total) + "/" + str(wickets))
        over += 1
        runs = 0
        legal = 0

if legal > 0:
    print("Over", str(over), "(" + str(legal), "balls):", runs, "runs, Score", str(total) + "/" + str(wickets))
