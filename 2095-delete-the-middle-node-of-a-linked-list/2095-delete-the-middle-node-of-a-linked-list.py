# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        mid = self.middleNode(head)
        count = 0
        curr = head
        
        
        if mid ==0:# only one elemtn deelete that
            return None

        while(count < mid-1):# find the next addres of the mid
            curr = curr.next
            count+=1
        

        curr.next = curr.next.next #delete the node
        
        return head



    def middleNode(self, head:ListNode | None):#find mid
        curr = head
        length = 1

        while(curr.next !=None):#find length
            length +=1
            curr = curr.next

        return length//2 #divide by two
