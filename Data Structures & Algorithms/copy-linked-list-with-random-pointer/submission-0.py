"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        my_map = {}
        dummy = Node(0)
        my_head = dummy

        temp = head

        while(temp ):

            dummy.next = Node(temp.val, None, None)
            my_map[temp] = dummy.next
            temp= temp.next
            dummy = dummy.next

        temp = head
        dummy = my_head.next
        while(temp and dummy ):
            if temp.random ==None:
                dummy.random = None
            else:
                dummy.random = my_map[temp.random]
            temp = temp.next
            dummy = dummy.next

        return my_head.next









        