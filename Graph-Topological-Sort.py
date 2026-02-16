# Topological Sort using DFS

adjMatrix = [[0,1,1,0] , [0,0,1,1] , [0,0,0,0] , [0,0,0,0]]

def topSort(adjMatrix):
    vis = dict()
    ansStack = []
    for i in range(len(adjMatrix)):
        if vis.get(i+1) != 1:
            vis[i+1] = 1
            dfs(adjMatrix, i+1, vis, ansStack) 

    ans = []
    while len(ansStack) > 0:
        ans.append(ansStack.pop())

    return ans
def dfs(adjMatrix, currNode, vis, ansStack):

    for i in range(len(adjMatrix)):
        if adjMatrix[currNode-1][i] == 1 and vis.get(i+1) != 1:
            vis[i+1] = 1
            dfs(adjMatrix, i+1, vis, ansStack)

    ansStack.append(currNode)
print(topSort(adjMatrix))