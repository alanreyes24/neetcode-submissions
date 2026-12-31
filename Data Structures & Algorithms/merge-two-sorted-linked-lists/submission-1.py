# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        if not list1:
            return list2
        elif not list2:
            return list1


        if list1.val <= list2.val:
            result = ListNode(val=list1.val, next=None)
            list1 = list1.next
        else:
            result = ListNode(val=list2.val, next=None)
            list2 = list2.next

        
        head = result

        while list1 or list2:

            if not list1:
                result.next = list2
                return head
            elif not list2:
                result.next = list1
                return head

            if list1.val < list2.val:
                result.next = list1
                result = result.next
                list1 = list1.next
            else:
                result.next = list2
                result = result.next
                list2 = list2.next

            
        return head
            



