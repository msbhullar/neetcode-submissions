# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if head.next ==None or head.next.next == None:
            return 


        def fun(head):
            while head.next.next:
                head= head.next

            return head

        temp = head
        while(temp.next and temp.next.next):
            post = temp.next
            second_last = fun(temp)
            last = second_last.next
            second_last.next = None
            temp.next = last
            last.next = post
            temp = post

        return 


            
