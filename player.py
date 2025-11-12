class Player:
    """
    Player (paddle) class.

    Attributes:
        width, height: Paddle size.
        x, y: Position (top-left).
        speed: Movement per frame.
        boundaries: ((left, right), (top, bottom)).
        next_input: "up", "down", "left", "right".
    """

    def __init__(self, x, y, width=12, height=80, speed=6,
                 boundaries=((0, 640), (0, 480))):
        self.width = width
        self.height = height
        self.x = x
        self.y = y
        self.speed = speed
        self.boundaries = boundaries
        self.next_input = None

    def move(self):
        left, right = self.boundaries[0]
        top, bottom = self.boundaries[1]

        if self.next_input == "up":
            self.y = max(top, self.y - self.speed)
        elif self.next_input == "down":
            self.y = min(bottom - self.height, self.y + self.speed)
        elif self.next_input == "left":
            self.x = max(left, self.x - self.speed)
        elif self.next_input == "right":
            self.x = min(right - self.width, self.x + self.speed)

        self.next_input = None

    def set_input(self, command):
        if command in ("up", "down", "left", "right"):
            self.next_input = command

    def get_rect(self):
        return (self.x, self.y, self.width, self.height)

    def __repr__(self):
        return f"Player(x={self.x:.1f}, y={self.y:.1f})"
