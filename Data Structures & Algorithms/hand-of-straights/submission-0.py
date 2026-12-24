class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:

        if len(hand)%groupSize != 0:
            return False

        hand.sort()

        my_map = defaultdict(int)
        for i in hand:
            my_map[i] +=1


        def fun(i):
            for start in range(i, i+groupSize):
                if start not in my_map:
                    return False

                my_map[start]-=1
                if my_map[start] == 0:
                    my_map.pop(start)

            return True



        for i in range(len(hand)):

            if hand[i] not in my_map:
                continue

            if not fun(hand[i]):
                return False

        return True