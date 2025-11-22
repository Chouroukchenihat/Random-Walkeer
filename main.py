import random

class Point:
    def__init__(self, x, y):  # Correct constructor
        self.x = x
        self.y = y

    def move(self, max_x, max_y):
        # Random step in x and y
        dx = random.choice([-1, 0, 1])
        dy = random.choice([-1, 0, 1])

        # New tentative position
        nx = self.x + dx
        ny = self.y + dy

        # Boundaries in x
        if 0 <= nx < max_x:
            self.x = nx
        else:
            self.x = max_x - 1 if nx >= max_x else 0

        # Boundaries in y
        if 0 <= ny < max_y:
            self.y = ny
        else:
            self.y = max_y - 1 if ny >= max_y else 0

    def___str__(self):
        return f"({self.x}, {self.y})"


# Testing
w = 10
h = 10

p1 = Point(4, 6)

for _ in range(12):
    p1.move(w, h)
    print(p1)
