
#!/usr/bin/env python3

class Coffee:
    # Initialize coffee with its size and price.
    def __init__(self, size, price):
        self.size = size
        self.price = price

    # Return the coffee's size.
    @property
    def size(self):
        return self._size

    # Validate the coffee size before assigning it.
    @size.setter
    def size(self, value):
        if value in ["Small", "Medium", "Large"]:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    # Print a thank-you message and add 1 to the coffee price.
    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price += 1
