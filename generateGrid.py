"""
Ce ficher est là pour générer les grille. une NumWorks n'en n'est pas capables
"""
from random import randint, shuffle
from tqdm import tqdm
poss = set()
for x in range(9) :
    for y in range(9) :
        poss.add((x, y))
nbrs = set(range(1, 10))

def valide(grid : list[list], ligne : int, col : int, n : int) -> bool:
    if grid[ligne][col] != 0 :
        return False

    if n in grid[ligne] :
        return False
        
    for i in range(9) :
        if grid[i][col] == n :
            return False
        
        
    blocL, blocC = 3 * (ligne // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if grid[blocL+i][blocC+j] == n:
                return False
        
    return True

def remplir(grid : list[list], UpdateOrigin : bool = True):

    if not UpdateOrigin:
        grid = [row[:] for row in grid]

    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                candidats = list(range(1, 10))
                shuffle(candidats)
                for n in candidats:
                    if valide(grid, i, j, n):
                        grid[i][j] = n
                        if remplir(grid):
                            return True
                        grid[i][j] = 0  # backtrack
                return False  # aucun nombre valide
    return True  # grille complète

def compter_solutions(grid):
    global solutions
    solutions = 0
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                for n in range(1, 10):
                    if valide(grid, i, j, n):
                        grid[i][j] = n
                        compter_solutions(grid)
                        grid[i][j] = 0
                return solutions
    solutions += 1
            

def genererSudoku() -> list[list]:
    grid = [[0]*9 for _ in range(9)]

    for blocL, blocC in [(0, 0), (3, 3), (6, 6)] :
        posibilitis = list(nbrs.copy())
        shuffle(posibilitis)

        for i in range(3):
            for j in range(3):
                grid[blocL+i][blocC+j] = posibilitis.pop()

    remplir(grid)

    while True :
        gridPlaying = [row[:] for row in grid]
        adrealyRemoved = []
        for _ in range(40) :
            pos = (randint(0, 8), randint(0, 8))
            if not pos in adrealyRemoved :
                adrealyRemoved.append(pos)
                gridPlaying[pos[0]][pos[1]] = 0
        if compter_solutions(gridPlaying) == 1 :
            return gridPlaying
        else :
            continue

result = []
for _ in tqdm(range(int(input('Range\n> ')))) :
      result.append(genererSudoku())

open('output.txt', 'w').write(str(result))