"""
LeetCode Problem: Merge Two Sorted Lists
Difficulty: Easy

You are given the heads of two sorted linked lists list1 and list2.
Merge the two lists into one sorted list by splicing together the nodes
of the first two lists.

Return the head of the merged linked list.
"""

from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class MergeTwoSortedLists:
    def solution(
        self, list1: Optional[ListNode], list2: Optional[ListNode]
    ) -> Optional[ListNode]:
        """
        Merge two sorted linked lists into one sorted list.

        Args:
            list1: Head of the first sorted linked list
            list2: Head of the second sorted linked list

        Returns:
            Head of the merged sorted linked list

        Note:
            The function should merge the lists by splicing together the nodes,
            not by creating new nodes with the same values.
        """

        head = None
        if not list1:
            return list2
        if not list2:
            return list1

        if list1.val < list2.val:
            head = list1
            list1 = list1.next
        else:
            head = list2
            list2 = list2.next

        current = head
        while list1 and list2:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next
            if current.next:
                current = current.next
        if list1:
            current.next = list1
        if list2:
            current.next = list2
        return head
