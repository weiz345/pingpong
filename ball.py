class Ball:
    """
    Ball class representing the moving ball in the game.

    Attributes:
        x, y: Current position (center).
        radius: Ball radius.
        vx, vy: Velocity components.
        boundaries: ((left, right), (top, bottom)).
    """

    def __init__(self, x, y, radius=8, vx=5, vy=4,
                 boundaries=((0, 640), (0, 480))):
        self.x = x
        self.y = y
        self.radius = radius
        self.vx = vx
        self.vy = vy
        self.boundaries = boundaries

    def move(self):
        """Move the ball and bounce off top/bottom walls."""
        left, right = self.boundaries[0]
        top, bottom = self.boundaries[1]

        self.x += self.vx
        self.y += self.vy

        # Bounce vertically off top/bottom
        if self.y - self.radius <= top or self.y + self.radius >= bottom:
            self.vy *= -1

    def bounce_x(self):
        """Reverse horizontal velocity (used on paddle hit)."""
        self.vx *= -1

    def bounce_y(self):
        """Reverse vertical velocity (used on wall hit)."""
        self.vy *= -1

    def get_rect(self):
        """Return (x, y, diameter, diameter) for rendering convenience."""
        return (self.x - self.radius, self.y - self.radius,
                self.radius * 2, self.radius * 2)

    def __repr__(self):
        return f"Ball(x={self.x:.1f}, y={self.y:.1f}, vx={self.vx}, vy={self.vy})"
