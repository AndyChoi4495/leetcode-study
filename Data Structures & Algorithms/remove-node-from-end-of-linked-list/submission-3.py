# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
       


        '''  1, 2, 3, 4, 5, 6
             s  f
    n= 1        s      f
    n= 2          
    n= 3                     
        '''

        dummy = ListNode()
        dummy.next = head
        slow = dummy 
        fast = head
        i = 0
        while n > 0:
            fast = fast.next
            n -= 1

        while fast:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next
        return dummy.next
        