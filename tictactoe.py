player1 = []
player2 = []
board = ["","1","2","3","4","5","6","7","8","9"]

def printBoard():
    print(f"\n       {board[1]} | {board[2]} | {board[3]} ")
    print("      -----------")
    print(f"       {board[4]} | {board[5]} | {board[6]} ")
    print("      -----------")
    print(f"       {board[7]} | {board[8]} | {board[9]} \n")

def startGame():
    turnNumber = 0
    gameStatus = checkWinner()

    while(gameStatus == -1):

        print(f"\n    {player1} : X       {player2} : O")
        printBoard()

        if(turnNumber % 2 == 0):
            marker = "X"
            box = int(input((f"{player1}, choose a box: ")))
        else:
            marker = "O"
            box = int(input((f"{player2}, choose a box: ")))

        if(box == 1 and board[1] == "1"):
            board[1] = marker

        elif(box == 2 and board[2] == "2"):
            board[2] = marker

        elif(box == 3 and board[3] == "3"):
            board[3] = marker

        elif(box == 4 and board[4] == "4"):
            board[4] = marker

        elif(box == 5 and board[5] == "5"):
            board[5] = marker

        elif(box == 6 and  board[6] == "6"):
            board[6] = marker

        elif(box == 7 and board[7] == "7"):
            board[7] = marker

        elif(box == 8 and board[8] == "8"):
            board[8] = marker

        elif(box == 9 and board[9] == "9"):
            board[9] = marker

        else:
            print("Invalid Move!")
            turnNumber -= 1

        gameStatus = checkWinner()
        turnNumber += 1

    printBoard()

    if(gameStatus == 1 and (turnNumber-1) % 2 == 0):
        print(f"{player1} wins!")
    elif(gameStatus == 1 and (turnNumber-1) % 2 != 0):
        print(f"{player2} wins!")
    elif(gameStatus == 0):
        print("The game is a draw.")

def checkWinner():
    if(board[1] == board[2] and board[2] == board[3]):
        return 1

    elif(board[4] == board[5] and board[5] == board[6]):
        return 1

    elif(board[7] == board[8] and board[8] == board[9]):
        return 1

    elif(board[1] == board[4] and board[4] == board[7]):
        return 1

    elif(board[2] == board[5] and board[5] == board[8]):
        return 1

    elif(board[3] == board[6] and board[6] == board[9]):
        return 1

    elif(board[1] == board[5] and board[5] == board[9]):
        return 1

    elif(board[3] == board[5] and board[5] == board[7]):
        return 1

    #elif(board[1] != "1" and board[2] != "2" and board[3] != "3" and board[4] != "4" and board[5] != "5" and board[6] != "6" and board[7] != "7" and board[8] != "8" and board[9] != "9"):
    elif all(board[i] != str(i) for i in range(1,10)):
        return 0
    
    else:
        return -1
    
def resetBoard():
    global board
    board = ["","1","2","3","4","5","6","7","8","9"]
    

player1 = input("Enter Player 1 name: ")
player2 = input("Enter Player 2 name: ")

print("\n---WELCOME TO TIC TAC TOE---")

startGame()

while True:

    choice = input("Do you want to pla again? (Y/N):")
    if(choice.lower() == "n"):
        print("Goodbye!")
        break

    elif(choice.lower() == "y"):
        resetBoard()
        startGame()

    else:
        print("Invalid choice.")