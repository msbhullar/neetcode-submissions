class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        rows = [1,0,-1,0]
        cols = [0,1,0,-1]
        def bfs(q):

            ans = set()
            while(q):
                n = len(q)
                for _ in range(n):

                    i,j = q.popleft()
                    ans.add((i,j))
                    for x in range(4):
                        new_i = i+ rows[x]
                        new_j = j+ cols[x]
                        if 0<=new_i<len(heights) and 0<=new_j<len(heights[0]) and heights[new_i][new_j] >= heights[i][j] and (new_i,new_j) not in ans:
                            q.append([new_i,new_j])

            return ans 


        q1 = deque()
        q2 = deque()

        for i in range(len(heights)):
            q1.append([i,len(heights[0])-1])
            q2.append([i,0])

        for j in range(len(heights[0])):
            q1.append([len(heights)-1,j])
            q2.append([0,j])

        ans1 = bfs(q1)
        ans2 = bfs(q2)
        ans= []

        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if (i,j) in ans1 and (i,j) in ans2:
                    ans.append([i,j])

        return ans 

        




        