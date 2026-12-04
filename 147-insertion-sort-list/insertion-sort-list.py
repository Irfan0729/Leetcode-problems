class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:

        dummy = ListNode(-6000)             # smaller than any value, so the front needs no special case

        # insert the first element: it is a sorted list of one node
        dummy.next = head
        head = head.next
        dummy.next.next = None

        while head:                         # head = the next node to insert
            insert = dummy
            while insert:
                if insert.next is None:     # we passed every node: head is the biggest
                    insert.next = head      # append it at the end
                    head = head.next        # move to the next unsorted node
                    insert = insert.next    # insert is now the appended node
                    insert.next = None      # detach it from the unsorted rest
                    break
                elif insert.next.val >= head.val:   # found the spot: right before insert.next
                    temp = head.next        # save the rest of the unsorted list
                    head.next = insert.next # our node points to the bigger node
                    insert.next = head      # the smaller node points to our node
                    head = temp             # move to the next unsorted node
                    break
                insert = insert.next        # keep walking the sorted list

        return dummy.next