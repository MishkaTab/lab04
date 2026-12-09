from typing import Any

class Stack():
    """ Методы pop_item() и next_item() над пустым стеком вызывают IndexError """

    def __init__(self) -> None:
        self.items = []

    def add_item(self, item:Any) -> None:
        self.items.append(item)

    def pop_item(self) -> Any:
        try:
            return self.items.pop()
        except IndexError:
            raise IndexError("Попытка извлечения элемента из пустого стека!")

    def next_item(self) -> Any:
        try:
            return self.items[-1]
        except IndexError:
            raise IndexError("Попытка просмотра элемента при пустом стеке!")

    def __len__(self) -> int:
        return len(self.items)

    #интересный момент: если нет отдельного __bool__, то питон использует __len__.
    #True if len() > 0 else 0






# stack1 = Stack()

# stack1.add_item(1)
# stack1.add_item(1014)
# stack1.add_item("ffe")

# print(stack1.next_item())
# print(stack1.__len__())
# print(bool(stack1))

# print(stack1.pop_item())
# print(stack1.items)
