
print("Welcome to Tic Tac Toe")

# Score trackers for both players
player1 = player2 = 0

# Sample board shown at the start as a preview
sample_board = [
    ["X", " ", "O"],
    [" ", "X", " "],
    ["O", " ", "X"]
]

print("+---+---+---+")
for row in sample_board:
    print(f"| {' | '.join(row)} |")
    print("+---+---+---+")

# Game state variables
count = 0       # Tracks total moves made in the current round
status = False  # Becomes True when a player wins

# Actual empty game board
tictactoe = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]


def reset():
    #Resets the board, move counter, and win status for a new round
    global count, status
    status = False
    count = 0
    return [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]


def printTicTacToe():
    #Prints the current state of the Tic Tac Toe board
    print("+---+---+---+")
    for row in tictactoe:
        print(f"| {' | '.join(row)} |")
        print("+---+---+---+")


def checkWin():
    #Checks rows, columns, and diagonals for a winning combination
    global status, player1, player2

    for index in range(3):
        # Check horizontal rows
        if "".join(tictactoe[index]) == "XXX":
            print("Player 1 Won")
            player1 += 1
            status = True
            return
        elif "".join(tictactoe[index]) == "OOO":
            print("Player 2 Won")
            player2 += 1
            status = True
            return

        # Check vertical columns
        columncheck = ""
        for ind in range(3):
            columncheck += tictactoe[ind][index]

        if columncheck == "XXX":
            print("Player 1 Won")
            player1 += 1
            status = True
            return
        elif columncheck == "OOO":
            print("Player 2 Won")
            player2 += 1
            status = True
            return

    # Check both diagonals
    diagonal1 = tictactoe[0][0] + tictactoe[1][1] + tictactoe[2][2]
    diagonal2 = tictactoe[0][2] + tictactoe[1][1] + tictactoe[2][0]

    if diagonal1 == "XXX" or diagonal2 == "XXX":
        print("Player 1 Won")
        player1 += 1
        status = True
    elif diagonal1 == "OOO" or diagonal2 == "OOO":
        print("Player 2 Won")
        player2 += 1
        status = True


def BoxNumberValidation(val):
    #Validates that the user input is a single digit between 1 and 9
    try:
        boxInputRange = "123456789"
        val = val.strip()

        if not val:
            print("No Value, Type Again")
            return False
        elif len(val) > 1:
            print("Enter a single number")
            return False
        elif val not in boxInputRange:
            print("Out of Value, enter correct number between 1 - 9")
            return False

        print("BoxNumber Validation Success")
        return True
    except Exception as e:
        print(f"An error occurred: {e}")
        return False


def isBoxFree(box, player):
    #Check if the chosen box is empty; if so, places the player's mark
    global count
    box -= 1
    row = box // 3
    column = box % 3

    if tictactoe[row][column] == " ":
        print("BoxFree Check Success")
        if player:
            tictactoe[row][column] = "X"
        else:
            tictactoe[row][column] = "O"

        count += 1
        print("BoxAssigned Success")
        printTicTacToe()

        # A win is only possible after at least 5 moves have been played
        if count > 4:
            checkWin()
        return True

    print("Given cell is not free")
    return False


def Player(id):
    #Handles a single player's turn until a valid, empty box is chosen
    checkBoxNum = False
    while not checkBoxNum:
        print(f"Player {2 if id == 0 else 1}")
        val = input("Enter the Box Number from 1 - 9: ")
        if BoxNumberValidation(val):
            checkBoxNum = isBoxFree(int(val), id)


def mainGame():
    #Runs one complete round of Tic Tac Toe.
    global player1, player2, count, status

    if player1 or player2:
        print(f"Score Board\nPlayer 1 : {player1}\nPlayer 2 : {player2}")

    print("This is a 2 Player Game")
    print("Player 1 uses X and Player 2 uses O")

    while True:
        # Player 1's turn (X)
        Player(1)
        if status:
            break
        if count == 9:
            print("It's a Draw")
            break

        # Player 2's turn (O)
        Player(0)
        if status:
            break
        if count == 9:
            print("It's a Draw")
            break


# Main game loop with Restart/Exit menu
while True:
    mainGame()
    choice = "0"

    while True:
        choice = input("1. Restart\n2. Exit\n")
        if choice == "2":
            break
        elif choice == "1":
            tictactoe = reset()
            break
        else:
            print("Enter correct Choice")

    if choice == "2":
        break

print(f"Final Score Board\nPlayer 1 : {player1}\nPlayer 2 : {player2}")