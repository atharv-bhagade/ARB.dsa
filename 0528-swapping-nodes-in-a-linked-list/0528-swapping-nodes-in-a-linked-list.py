# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        slow = head
        fast = head
        x = k
        n = 1
        s1,s2 = 0,0
        while (fast != None):
            if n == k:
                s1 = fast.val
            fast = fast.next
            n += 1
        x = 1
        while (slow != None):
            if x == n - k:
                s2 = slow.val 
                slow.val = s1
                break
            slow = slow.next
            x += 1
        x = 1 
        fast = head
        while (x != k):
            fast = fast.next
            x += 1
        fast.val = s2
        return head
            

            

        