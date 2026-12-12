# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        size = 0

        temp_head = head
        while temp_head:
            size+=1
            temp_head = temp_head.next

        print (size)
        n = size-n
        if n==0: return head.next

        dummy = ListNode(0, head)

        pre = dummy
        for i in range(n):
            pre = pre.next

        pre.next = pre.next.next

        return dummy.next




        