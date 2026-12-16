# make a boarb for game
def mboard() :
     #main board of game
     b = []
     #make a two dimensional list
     for i in range(6) :
         r = []
         for  j in range(7) :
             r.append("")
         b.append(r)
     return b

# show the board of game
def shboard(b):
     # show the number of column
     for i in range(7) :
         print( f"{i:^6}" , end=" ")
     print()
     # show the board of game in a tabular format
     for i in b :
          for j in i :
             print(f"{j:^6}" , end="|")
          print()
          print("-" * 49)


#get information of players and save them
def geinofplayers():
     inofplayers = []
     #get information of players
     for i in range(2) :
         name = input("what is your name? ")
         color = input("what is the color of dice game? ")
         #and save them in dictionary
         p = {"name" : name , "color" : color}
         # and add the dictionary at list
         inofplayers.append(p)
     return inofplayers


#do the placment of dice
def dropdice (b , col , dice) :
     # check an emprty house 
     for i in range(5 , -1 , -1) :
          if b[i][col] == "" :
               b[i][col] = dice
               break
     else :
         print("this column that you chose is full")
         return False
     return True


#cheke the one of ways to win (vertical)
def  vertical(b , dice) : 
     for c in range(7) :
          for r in range(3):
               if b[r][c] != "" and b[r][c] == dice and b[r+1][c] == dice and b[r+2][c] == dice and b[r+3][c] == dice :
                 return True
     return False


#cheke the one of ways to win (horizontal)
def  horizontal(b , dice) : 
     for r in range(6) :
          for c in range(4):
               if b[r][c] != "" and b[r][c] == dice and b[r][c+1] == dice and b[r][c+2] == dice and b[r][c+3] == dice :
                 return True
     return False


#cheke the one of ways to win (diagonal up)
def  diagonalu(b , dice) : 
     for r in range(3 , 6) :
          for c in range(4):
               if b[r][c] != "" and b[r][c] == dice and b[r-1][c+1] == dice and b[r-2][c+2] == dice and b[r-3][c+3] == dice :
                 return True
     return False


#cheke the one of ways to win (diagonal down)
def  diagonald(b , dice) : 
     for r in range(3) :
          for c in range(4):
               if b[r][c] != "" and b[r][c] == dice and b[r+1][c+1] == dice and b[r+2][c+2] == dice and b[r+3][c+3] == dice :
                 return True
     return False


#cheke the winner 
def chwin(b , dice) :
     if vertical(b , dice) :
          return True
     elif horizontal(b , dice) :
          return True
     elif diagonalu(b , dice) :
          return True
     elif diagonald(b , dice) :
          return True
     else :
          return False


# chek the equal
def equal(b) :
     for r in range(6) :
               for c in range(7):
                    if b[r][c] == "" :
                      return False
     return True


# contorol abd check the input
def cochin(column) :
     while True :
         column = input("Say the column (0-6): ")
         # in case the user not entered anything
         if column == "" :
              print("please say the column: ")
              continue
         
          # check the column is number
         for i in column :
             if not i.isdigit() :
                  print("please say the number:")
                  break
         else :
              column = int(column)
             #check the whether it is within the target range or not
              if column < 0 or column > 6 :
                   print("say the number between 0 - 6 : ")
                   continue
              return column
         continue




# Main of game
b = mboard()
inofpiayers = geinofplayers()
turn = 0
while True :
          
     if turn == 0 :
         name = inofpiayers[0]["name"]
         color = inofpiayers[0]["color"]
     else :
         name = inofpiayers[1]["name"]
         color = inofpiayers[1]["color"]
     print("Turn: " , name)
     print("Dice: " , color)

     shboard(b)

     #nut insertion
     col = cochin("")
     placed = dropdice(b , col , color)

     if not placed :
         continue

     shboard(b)

     #cheke the winner
     if chwin(b , color) :
         print(name , "is winnerrrrrrrrrrrrr")
         break
     
     #chek the equal 
     if equal(b) :
         print("the game is a draw")
         break
     #change the turn
     turn = 1 - turn 