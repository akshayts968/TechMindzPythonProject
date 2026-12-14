print("Welcome to Tic Tac Toe")
player1 = player2 = 0

tictactoe = [
    ["X"," ","O"],
    [" ","X"," "],
    ["O"," ","X"]
]


count = 0

def reset():
    global count
    count = 0
    return [
    [" "," "," "],
    [" "," "," "],
    [" "," "," "]
    ]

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

status = False
def checkWin():
    global status,player1,player2
    for index in range(3):
        
        if "".join(tictactoe[index]) == "XXX":
            print("Player 1 Won")
            player1+=1
            status = True
            return
        elif "".join(tictactoe[index]) == "OOO":
            print("Player 2 Won")
            player2+=1
            status = True
            return
        columncheck = ""
        for ind in range(3):
            columncheck += tictactoe[ind][index]
            
            if columncheck == "XXX":
                print("Player 1 Won")
                player1+=1
                status = True

                return
            elif columncheck == "OOO":
                print("Player 2 Won")
                player2+=1
                status = True
                return

            
    diagonal1 = tictactoe[0][0] + tictactoe[1][1] + tictactoe[2][2] 
    diagonal2 = tictactoe[0][2] + tictactoe[1][1] + tictactoe[2][0]
    if diagonal1 == "XXX" or diagonal2=="XXX":
        print("Player 1 Won")
        player1+=1
        status = True
    elif diagonal1 == "OOO" or diagonal2=="OOO":
        print("Player 2 Won")
        player2+=1
        status = True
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





def Player(id):
    checkBoxNum = None
    while not checkBoxNum:
        print(f"Player {2 if id == 0 else 1}")
        val = input("Enter the Box Number from 1 - 9: ")
        checkBoxNum = BoxNumberValidation(val)
        if checkBoxNum:
            checkBoxNum = isBoxFree(int(val),id)
            return 
while True:
    if player1  or player2:
        print(f"Score Board\nPlayer 1 : {player1}\nPlayer 2 :{player2}")
    print("This is a 2 Player Game")
    print("Player 1 uses  X and Player 2 uses O")
    while True:
        Player(1)
        if status:
            break
        if count == 9:
                print("Its a Draw")
                break
        Player(0)
        # checkBoxNum = None
        # while not checkBoxNum:
        #     # if checkBoxNum == False:
        #     #     print("")
        #     print("Player 1")
        #     val = input("Enter the Box Number from 1 - 9: ")
        #     checkBoxNum = BoxNumberValidation(val)
        #     if checkBoxNum:
        #         checkBoxNum = isBoxFree(int(val),1)
        #     if status == True:
        #         break
        # checkBoxNum = None
        # if status:
        #     break
        # while not checkBoxNum:
        #     print("Player 2")
        #     val = input("Enter the Box Number from 1 - 9: ")
        #     checkBoxNum = BoxNumberValidation(val)
        #     if checkBoxNum:
        #         checkBoxNum = isBoxFree(int(val),0)
        #     if status == True:
        #         break
        if status:
                break
        print(count)
        if count == 9:
                print("Its a Draw")
                break
    choice = "0"
    while True:
        choice = input("1.Restart\n2.Exit\n")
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