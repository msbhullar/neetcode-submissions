# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if head==None or head.next==None:
            return 

        middle = None
        fast = head
        slow = head

        while(fast and fast.next and fast.next.next):
            fast = fast.next.next
            slow = slow.next

        middle = slow.next
        slow.next =None

        pre = None
        curr = middle
        post = middle
        
        while curr:
            post = post.next
            curr.next = pre
            pre= curr
            curr=post

        list2 = pre
        print(list2.val)
        print(head.val)

        ans = ListNode(0)

        while(head and list2):
            ans.next = head
            head = head.next
            ans = ans.next

            ans.next = list2
            list2 = list2.next
            ans = ans.next

        if head:
            ans.next = head
        if list2:
            ans.next = list2
        


        