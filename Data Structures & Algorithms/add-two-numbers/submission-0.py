# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:


        def printt(head):

            while head:
                print(head.val)
                head= head.next

            print("")

        def reverse(head):

            pre = None
            curr =head
            post = head

            while(curr):
                post = post.next

                curr.next = pre
                pre = curr
                curr=post

            return pre


        
        head1 = l1
        head2 = l2

        #printt(head1)
        #printt(head2)
        head3 = ListNode(0)
        head = head3
        carry = 0
        summ = 0

        while(head1 and head2):

            summ = head1.val + head2.val + carry
            carry = summ//10
            summ = summ%10
            head3.next = ListNode(summ)
            head3 = head3.next
            head1 = head1.next
            head2= head2.next


        while(head1):
            summ = head1.val + carry
            carry = summ//10
            summ = summ%10
            head3.next = ListNode(summ)
            head3 = head3.next
            head1 = head1.next

        while(head2):
            summ = head2.val + carry
            carry = summ//10
            summ = summ%10
            head3.next = ListNode(summ)
            head3 = head3.next
            head2 = head2.next


        if carry != 0:
            head3.next = ListNode(carry)


        #printt(head)
        
        return head.next



        