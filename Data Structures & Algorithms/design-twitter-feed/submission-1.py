class Twitter:

    def __init__(self):

        self.follows = defaultdict(set)
        self.posts = []
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts.append([userId,tweetId])
        

    def getNewsFeed(self, userId: int) -> List[int]:
        ans = []
        for i in range(len(self.posts)-1, -1, -1):
            if self.posts[i][0] == userId or self.posts[i][0] in self.follows[userId]:
                ans.append(self.posts[i][1])
                if len(ans) >= 10:
                    return ans 

        return ans 

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        print(self.follows)
        self.follows[followerId].discard(followeeId)
        
