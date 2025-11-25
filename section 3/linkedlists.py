class Node:
  def __init__(self, value):
    self.value = value
    self.next: None | Node = None
    self.prev: None | Node = None

class LinkedList:
  def __init__(self):
    self.head: None | Node = None
    self.tail: None | Node = None
    self.length = 0

  def __iter__(self):
    node = self.head
    while node:
      yield node.value
      node = node.next

  def __str__(self):
    return " <-> ".join(str(item) for item in self)
      
  def __len__(self):
    return self.length

  def get_node(self, index):
    node = self.head
    count = 0
    
    while node and count < index:
      node = node.next
      count += 1

    assert node is not None
    
    return node

  def __getitem__(self, index):
    return self.get_node(index).value
  
  def insert(self, index, value):
    # beginning
    if index == 0:
      return self.push_front(value)
     # end
    if index == len(self):
      return self.push_back(value)
    
    node = Node(value)

    # middle
    before = self.get_node(index-1)
    after = before.next
    
    assert after is not None

    after.prev = node
    before.next = node

    node.prev = before
    node.next = after

    self.length += 1
   


  def push_front(self, value):
    node = Node(value)
    node.next = self.head

    if self.head:
      self.head.prev = node
    else:
      self.tail = node

    self.head = node
    self.length += 1

  def push_back(self, value):
    node = Node(value)
    node.prev = self.tail

    if self.tail:
      self.tail.next = node
    else:
      self.head = node

    self.tail = node
    self.length += 1

  def pop_front(self):
    node = self.head

    if node is None:
      raise IndexError("Pop from empty list")
    
    self.head = node.next
    if self.head is None:
      self.tail = None
    else:
      self.head.prev = None

    self.length -= 1
    return node.value

  def pop_back(self):
    node = self.tail

    if node is None:
      raise IndexError("Pop from empty list")
    
    self.tail = node.prev

    if self.tail is None:
      self.head = None
    else:
      self.tail.next = None

    self.length -= 1
    return node.value





linked_list = LinkedList()
linked_list.push_front(5)
linked_list.push_back(10)
linked_list.push_back(15)
linked_list.push_back(20)
linked_list.push_front(2)
print(linked_list)
print("length:", len(linked_list))

print(linked_list.pop_front())
print(linked_list.pop_back())

print(linked_list)
print("length:", len(linked_list))

print("indexes 0 1 2", linked_list[0], linked_list[1], linked_list[2])

linked_list.insert(0, 4)
#4, 5, 10, 15

linked_list.insert(2, 7)
#4, 5, 7, 10, 15

linked_list.insert(len(linked_list)-1, 12)
#4, 5, 7, 10, 15, 20

linked_list.insert(len(linked_list), 20)
#4, 5, 7, 10, 15, 20

print(linked_list, len(linked_list))
#6

for item in linked_list:
  print(item, end=" ")
print() 