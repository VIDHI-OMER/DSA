class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        n=len(image)
        m=len(image[0])
        vis=[[0]*m for _ in range(n)]
        def dfs(row,col,val):
            if row<0 or row>=n or col<0 or col>=m or image[row][col]!=val or vis[row][col]:
                return 
            vis[row][col]=1
            image[row][col]=color
            dfs(row+1,col,val)
            dfs(row-1,col,val)
            dfs(row,col-1,val)
            dfs(row,col+1,val)
        val=image[sr][sc]
        dfs(sr,sc,val)
        return image