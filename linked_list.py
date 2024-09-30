class Node:
    def __init__(self, value=0):
        self.val = value
        self.next = None


class Linked:
    def __init__(self) -> None:
        self.head = None
        self.count = 0

    def append(self, val):
        self.append_node(Node(value=val))

    def append_node(self, node):
        if self.head is None:
            self.head = node
        else:
            ptr = self.head
            while ptr.next is not None:
                ptr = ptr.next
            ptr.next = node

        self.count += 1

    def print(self):
        ptr = self.head
        if ptr is None:
            print("Empty")
            return
        else:
            for i in range(self.count):
                print("node: ", i, "value: ", ptr.val)
                ptr = ptr.next

    def __add__(self, other):
        ll = Linked()
        ll.append_node(self.head)
        ll.append_node(other.head)
        ll.count = self.count + other.count
        return ll

    def reverse(self):
        if self.count == 0 or self.count == 1:
            return

        prev = self.head
        curr = self.head.next
        next = self.head.next

        while next is not None:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next

        self.head = prev


ll = Linked()
ll2 = Linked()
ll.print()
print("---------------------------------------")

ll.append(33)
ll.append_node(Node(1234))
ll.append(44)
ll.print()
print("---------------------------------------")

for i in range(1, 6):
    ll2.append(i)

ll2.print()
print("---------------------------------------")

ll3 = ll + ll2
ll3.print()
print("---------------------------------------")

ll3.reverse()
ll3.print()
print("---------------------------------------")
