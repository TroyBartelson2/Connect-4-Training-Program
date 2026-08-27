import pygame as pg
import numpy as np


class Board:
    """board setup to handle memory of previous plays and board setup"""
    ROW_COUNT = 6
    COLUMN_COUNT = 7
    playerturn = 1

    def __init__(self):
        self.grid = np.zeros((self.ROW_COUNT, self.COLUMN_COUNT))
        self.playerturn = 1

    def playTile(self, row, column, player):
        self.grid[row, column] = player
        if cf.checkWin(player):
            global game_win
            game_win = player
        gameboard.switchplayerturn()
        return False
    
    def getTilePlayer(self, row, column):
        return self.grid[row, column]

    def is_column_full(self, column):
        return self.grid(0, column) != 0

    def getPlayerTurn(self):
        return self.playerturn

    def switchplayerturn(self):
        self.playerturn = self.playerturn % 2 + 1

    def displayboard(self):
        pg.draw.rect(screen, "blue", ((boardbuffer, boardbuffer),(boardwidth, boardheight)))
        for row in range(self.ROW_COUNT):
            for column in range(self.COLUMN_COUNT):
                colortile(row, column, color(self.getTilePlayer(row,column)))

    def reset_game(self):
        self.grid = np.zeros((self.ROW_COUNT, self.COLUMN_COUNT))
        self.playerturn = 1
        global game_win
        game_win = 0


class cfLogic:
    def checkWin(self, player):
        #horizontal
        for c in range(gameboard.COLUMN_COUNT - 3):
            for r in range(gameboard.ROW_COUNT):
                if gameboard.grid[r,c] == player and gameboard.grid[r,c + 1] == player and gameboard.grid[r,c + 2] == player and gameboard.grid[r,c + 3] == player:
                    return True
        #vertical
        for c in range(gameboard.COLUMN_COUNT):
            for r in range(gameboard.ROW_COUNT - 3):
                if gameboard.grid[r,c] == player and gameboard.grid[r + 1,c] == player and gameboard.grid[r + 2,c] == player and gameboard.grid[r + 3, c]:
                    return True
        #pos diagonal
        for c in range(gameboard.COLUMN_COUNT - 3):
            for r in range(gameboard.ROW_COUNT - 3):
                if gameboard.grid[r,c] == player and gameboard.grid[r + 1,c + 1] == player and gameboard.grid[r + 2,c + 2] == player and gameboard.grid[r + 3, c + 3]:
                    return True
        #neg diagonal
        for c in range(gameboard.COLUMN_COUNT - 3):
            for r in range(3,gameboard.ROW_COUNT):
                if gameboard.grid[r,c] == player and gameboard.grid[r -1,c + 1] == player and gameboard.grid[r - 2,c + 2] == player and gameboard.grid[r - 3, c + 3]:
                    return True
         
class Mouse:
    """mouse setup to track mouse position"""
    def whichColumn(self):
        pos = pg.mouse.get_pos()[0]
        for  i in range(gameboard.COLUMN_COUNT):
            if i == 0:
                if pos < (tiles[0,i,0] + tiles[0,i + 1,0])/ 2 and pos > boardbuffer:
                    return i
            elif i == gameboard.COLUMN_COUNT - 1:
                if pos < GAME_WIDTH + boardbuffer and pos > (tiles[0,i,0] + tiles[0,i - 1,0])/ 2:
                    return i
            else:
                if pos > (tiles[0,i,0] + tiles[0,i - 1,0])/ 2 and pos < (tiles[0,i,0] + tiles[0,i + 1,0])/ 2:
                    return i
            
        return -1

    def checkClick(self):
        return pg.mouse.get_pressed()[0]

    def in_reset(self, hor_offset, vert_offset, width, height):
        pos = pg.mouse.get_pos()
        if pos[0] > hor_offset and pos[0] < hor_offset + width and pos[1] > vert_offset and pos[1] < vert_offset + height:
            return True
        else:
            return False



def circlepositions(row, column, boardwidth, boardheight, boardbuffer, circleradius, rowTotal, columnTotal):
     """function to spread out play holes and returns single (x,y) coordinate"""
     return (column * ((boardwidth - 2 * columnTotal * circleradius)/(columnTotal + 1 )) + (2 * column - 1) * circleradius + boardbuffer, row * ((boardheight - 2 * rowTotal * circleradius)/(rowTotal + 1 )) + (2 * row - 1) * circleradius + boardbuffer)

def setuptiles():
    """function to find coordinates of all play holes"""
    temptiles = np.zeros((gameboard.ROW_COUNT, gameboard.COLUMN_COUNT, 2))
    for row in range(1,gameboard.ROW_COUNT + 1):
            for column in range(1,gameboard.COLUMN_COUNT + 1):
                temptiles[row - 1,column - 1] = circlepositions(row, column, boardwidth, boardheight, boardbuffer, circleradius, gameboard.ROW_COUNT, gameboard.COLUMN_COUNT)
    return temptiles

def colortile(row, column, color):
      pg.draw.circle(screen, color, tiles[row,column], circleradius)

def color(playernumber):
    match playernumber:
        case 0:
            return "black"
        case 1:
            return "red"
        case 2:
            return "yellow"

#start of main function

pg.init()
screen = pg.display.set_mode((1280, 720))
GAME_WIDTH = 700
GAME_HEIGHT = 600
clock = pg.time.Clock()
running = True
dt = 0
PLACE_BUFFER = pg.USEREVENT + 1
place_cooldown = False
game_win = 0

boardbuffer = 60
boardwidth = 700
boardheight = 600
circleradius = 40

font = pg.font.SysFont("Arial", 36)
text_surface = font.render("Winner", True, (255, 255, 255))
text_rect = text_surface.get_rect()
text_rect.center = (820 // 2, 30)

gameboard = Board()
cf = cfLogic()
mouse = Mouse()

tiles = setuptiles()




while running:
    temppiece = (-1,-1)

    for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == PLACE_BUFFER:
                 place_cooldown = False
                 

    #displays current board
    screen.fill("green")
    gameboard.displayboard()



    match game_win:
        case 0:
            #places ghost tile on lowest available slot with cursor hovering
            mousecolumn = mouse.whichColumn()
            if mousecolumn != -1:
                full = False
                index = 5
                for tile in gameboard.grid[::-1,mousecolumn]:
                    if tile == 0:
                        colortile(index, mousecolumn, color(gameboard.getPlayerTurn()))
                        temppiece = (index, mousecolumn)
                        break
                    index -= 1
                    if index == -1: full = True





            #play a piece
            if pg.mouse.get_pressed()[0] and full == False and place_cooldown == False:
                gameboard.playTile(temppiece[0], temppiece[1], gameboard.getPlayerTurn())
                pg.time.set_timer(PLACE_BUFFER, 500, loops=1)
                place_cooldown = True
                



        case 1:
            text_surface = font.render("Red Wins", True, (255, 255, 255))
            screen.blit(text_surface, text_rect)
        case 2:
            text_surface = font.render("Yellow Wins", True, (255, 255, 255))
            screen.blit(text_surface, text_rect)

    #reset button
    pg.draw.rect(screen, "red", ((1090, 25),(100,50)))
    screen.blit(font.render("Reset", True, (255, 255, 255)), (1100, 30))
    if mouse.in_reset(1090, 25, 100, 50) and mouse.checkClick():
        gameboard.reset_game()

    #final display and push time forward
    pg.display.flip()
    dt = clock.tick(60) / 1000

pg.quit()

    


