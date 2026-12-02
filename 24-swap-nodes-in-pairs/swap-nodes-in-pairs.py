# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
    
        if not head or not head.next:
            return head
        
        dum = ListNode(0,head)
        prev = dum
        curr = head

        while curr and curr.next:
            A = curr
            B = curr.next

            prev.next = B
            A.next = B.next
            B.next = A


            prev = A           
            curr = A.next
        
        return dum.next
        
        




            

