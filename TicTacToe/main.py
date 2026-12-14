print("Welcome to Tic Tac Toe")
tictactoe = [
    ["X"," ","O"],
    [" ","X"," "],
    ["O"," ","X"]
]


count = 0



print("+---+---+---+")
for row in tictactoe:
    print(f"| {" | ".join(row)} |")
    print("+---+---+---+")


tictactoe = [
    [" "," "," "],
    [" "," "," "],
    [" "," "," "]
    ]
def printTicTacToe():
    print("+---+---+---+")
    for row in tictactoe:
        print(f"| {" | ".join(row)} |")
        print("+---+---+---+")

# class TicTacToe(Exception):


def checkWin():

    for index in range(3):
        
        if "".join(tictactoe[index]) == "XXX":
            print("Player 1 Won")
            return
        elif "".join(tictactoe[index]) == "OOO":
            print("Player 2 Won")
            return
        columncheck = ""
        for ind in range(3):
            columncheck += tictactoe[ind][index]
            print(columncheck)
            if columncheck == "XXX":
                print("Player 1 Won")
                return
            elif columncheck == "OOO":
                print("Player 2 Won")
                return
        diagonal1 = tictactoe[0][0] + tictactoe[1][1] + tictactoe[2][2] 
        diagonal2 = tictactoe[2][0] + tictactoe[1][1] + tictactoe[2][0]
        if diagonal1 == "XXX" or diagonal2=="XXX":
            print("Player 1 Won")
        elif diagonal1 == "OOO" or diagonal2=="OOO":
            print("Player 2 Won")
def BoxNumberValidation(val):
    try:
        boxInputRange = "123456789"
        # print(len(val))
        val = val.strip()
        if not val:
            print("No Value Type Again")
            return False
        elif len(val) > 1:
            print("Enter a single number")
            return False
        elif val not in boxInputRange:
            print("Out of Value enter correct number between 1 - 9 ")
            return False
        print("BoxNumber Validation Success")
        return True
    except Exception as e:
        print(f" An error occured: e")


def isBoxFree(box,player):
    global count
    box -= 1
    row = box//3
    column = box%3
    # print(row,column)
    # print(tictactoe[row][column])
    if tictactoe[row][column] == " ":
        print("BoxFree Check Success")
        if player:
            tictactoe[row][column] = "X"
        else:
            tictactoe[row][column] = "O"
        count += 1    
        print("BoxAssigned Success")
        printTicTacToe()
        if count > 4:
            checkWin()
        return True
    print("Given cell is not free")
    return False


print("This is a 2 Player Game")
print("Player 1 uses  X and Player 2 uses O")

while True:
    checkBoxNum = None
    while not checkBoxNum:
        # if checkBoxNum == False:
        #     print("")
        print("Player 1")
        val = input("Enter the Box Number from 1 - 9: ")
        checkBoxNum = BoxNumberValidation(val)
        if checkBoxNum:
            checkBoxNum = isBoxFree(int(val),1)

    checkBoxNum = None
    while not checkBoxNum:
            print("Player 2")
            val = input("Enter the Box Number from 1 - 9: ")
            checkBoxNum = BoxNumberValidation(val)
            if checkBoxNum:
                checkBoxNum = isBoxFree(int(val),0)
