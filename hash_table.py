
class Contact:
    def __init__(self, name: str, number: str):
        self.name = str(name)
        self.number = str(number)

    def __str__(self) -> str:
        return f"{self.name}: {self.number}"


class Node:
    def __init__(self, key: str, value: Contact, next_node=None):
        self.key = key
        self.value = value
        self.next = next_node  

    def __str__(self):
        return str(self.value)


class HashTable:
    def __init__(self, size: int = 10):
        if size <= 0:
            raise ValueError("HashTable size must be a positive integer.")
        self.size = size
        self.data = [None] * size 

    def hash_function(self, key: str) -> int:
        return sum(ord(c) for c in key) % self.size

    def insert(self, name: str, number: str) -> None:
        idx = self.hash_function(name)
        head = self.data[idx]

        
        current = head
        while current:
            if current.key == name:
                current.value.number = number  
                return
            current = current.next
        contact = Contact(name, number)
        new_node = Node(name, contact, head)
        self.data[idx] = new_node

    def search(self, name: str):
        """
        Find and return the Contact with matching name, or None if not found.
        """
        idx = self.hash_function(name)
        current = self.data[idx]
        while current:
            if current.key == name:
                return current.value
            current = current.next
        return None

    def print_table(self) -> None:
        """
        Print the table in the requested format.
        """
        for i in range(self.size):
            print(f"Index {i}:", end=" ")
            if self.data[i] is None:
                print("Empty")
            else:
          
                current = self.data[i]
                line_parts = []
                while current:
                    line_parts.append(f"- {current.value}")
                    current = current.next
                print(" ".join(line_parts))



if __name__ == "__main__":
    contact_1 = Contact("Riley", "123-456-7890")
    print(contact_1)  

   
    node_1 = Node(contact_1.name, contact_1)
    print(node_1.key)   
    print(node_1.value)  
    print(node_1.next)   

    print("\n-- New Table --")
    table = HashTable(10)
    table.print_table()

    print("\n-- After Inserts (John, Rebecca) --")
    table.insert("John", "909-876-1234")
    table.insert("Rebecca", "111-555-0002")
    table.print_table()

    contact = table.search("John")
    print("\nSearch result:", contact) 

  
    print("\n-- Collision Test (Amy, May) --")
    table.insert("Amy", "111-222-3333")
    table.insert("May", "222-333-1111")  
    table.print_table()

 
    print("\n-- Update Existing (Rebecca) --")
    table.insert("Rebecca", "999-444-9999") 
    table.print_table()

    print("\nMissing search:", table.search("Chris"))  




