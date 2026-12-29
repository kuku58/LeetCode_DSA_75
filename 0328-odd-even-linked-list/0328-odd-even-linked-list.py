# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
       
        if not head: # if none
            return head
    
        tail = head # the idea is to append the values at even indices at the end 
        n = 1
        #find the tail, to add at the end 
        while(tail.next !=None):
            tail = tail.next
            n = n + 1

        curr = head  
        
        # only has to loop half of the time, because the order is odd then even
        for _ in range(n//2):
            if(curr.next !=None):
                tail.next = curr.next # append the element at the end
                tail = tail.next
                curr.next = curr.next.next # delete the refrence in the current position
                curr = curr.next

        tail.next = None # to stop from creating circular loop


        return head
