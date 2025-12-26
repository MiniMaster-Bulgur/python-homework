P = [
    ['x', 'x', 'o'],
    ['o', 'x', 'x'],
    ['#', 'x', '#']
]

win = False

for row in P:
    if row[0] == 'x' and row[1] == 'x' and row[2] == 'x':
        win = True

for i in range(3):
    if P[0][i] == 'x' and P[1][i] == 'x' and P[2][i] == 'x':
        win = True

if P[0][0] == 'x' and P[1][1] == 'x' and P[2][2] == 'x':
    win = True

if P[0][2] == 'x' and P[1][1] == 'x' and P[2][0] == 'x':
    win = True

if win:
    print("ДА")
else:
    print("НЕТ")
