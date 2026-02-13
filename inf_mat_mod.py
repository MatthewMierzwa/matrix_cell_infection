# given an MxN matrix - simulate infection spread - show mat after N rounds

# 0 --> Empty
# 1 --> Infected
# 2 --> Healthy

# Infections spread to directionally adj indicies

def inf(mat, N):
    print(mat)
    print(N)

    inf = [] # --> [(x,y),(x,y),(x,y)] all infected nodes to then pop around them & thru -- CURR_FRONTIER

    for i in range(0, len(mat)):
        for j in range(0, len(mat[i])):
            if(mat[i][j] == 1):
                inf.append((i, j))


    for i in range(0, N): # controller
        r = [] # NEXT_FRONTIER
        for w in range(0, len(inf)):
            row = inf[w][0]
            col = inf[w][1]

            # check directionality
            if(col - 1 >= 0):
                if(mat[row][col - 1] == 2):
                    mat[row][col - 1] = 1
                    r.append((row, col - 1))

            if(col + 1 < len(mat[row])):
                if(mat[row][col + 1] == 2):
                    mat[row][col + 1] = 1
                    r.append((row, col + 1))

            if(row - 1 >= 0):
                if(col < len(mat[row - 1]) and mat[row - 1][col] == 2):
                    mat[row - 1][col] = 1
                    r.append((row - 1, col))

            if(row + 1 < len(mat)):
                if(col < len(mat[row + 1]) and mat[row + 1][col] == 2):
                    mat[row + 1][col] = 1
                    r.append((row + 1, col))
        
        if(len(r) == 0):
            break
        else:
            inf = r

m = [[0,2,0],[2,1,2],[0,2,2]]

inf(m, 3)

print(m)
