import random

class Obstacle:

    def __init__(self, x, y, side_length=50, speed=6,
                 boundaries=((0, 640), (0, 480))):
        self.width = side_length
        self.height = side_length
        self.x = random.randint(boundaries[0][0], boundaries[0][1] - side_length)
        self.y = random.randint(boundaries[1][0], boundaries[1][1] - side_length)
        self.boundaries = boundaries

    def get_rect(self):
        return (self.x, self.y, self.width, self.height)

    def __repr__(self):
        return f"Obstacle(x={self.x:.1f}, y={self.y:.1f})"
