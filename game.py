from player import Player
from ball import Ball
from obstacle import Obstacle


class Game:
    """
    Logic-only ping pong game controller.
    Manages two paddles and one ball.
    """

    def __init__(self, width=640, height=480):
        self.width = width
        self.height = height
        mid_x = width // 2

        left_bounds = ((0, mid_x), (0, height))
        right_bounds = ((mid_x, width), (0, height))

        self.player1 = Player(
            40,
            height // 2 - 40,
            width=12,
            height=80,
            speed=25,
            boundaries=left_bounds
        )
        self.player2 = Player(
            width - 52,
            height // 2 - 40,
            width=12,
            height=80,
            speed=25,
            boundaries=right_bounds
        )

        # One ball in center
        self.ball = Ball(
            width // 2,
            height // 2,
            radius=8,
            vx=4,
            vy=4,
            boundaries=((0, width), (0, height))
        )

        self.obstacle1 = Obstacle(
            40,
            height // 2 - 40,
            side_length=50,
            boundaries=left_bounds
        )
        self.obstacle2 = Obstacle(
            40,
            height // 2 - 40,
            side_length=50,
            boundaries=right_bounds
        )

    # -------------------------
    # Game logic
    # -------------------------

    def update(self):
        """Advance game state one frame."""
        self.player1.move()
        self.player2.move()
        self.ball.move()
        self._check_collisions()

    def _check_collisions(self):
        """Detect ball/paddle collisions and respond."""
        bx, by, br = self.ball.x, self.ball.y, self.ball.radius

        # Get paddle rectangles
        p1x, p1y, p1w, p1h = self.player1.get_rect()
        p2x, p2y, p2w, p2h = self.player2.get_rect()

        o1x, o1y, o1w, o1h = self.obstacle1.get_rect()
        o2x, o2y, o2w, o2h = self.obstacle2.get_rect()

        # Ball hits left paddle
        if (p1x <= bx - br <= p1x + p1w) and (p1y <= by <= p1y + p1h):
            self.ball.x = p1x + p1w + br  # move outside paddle
            self.ball.bounce_x()

        # Ball hits right paddle
        elif (p2x <= bx + br <= p2x + p2w) and (p2y <= by <= p2y + p2h):
            self.ball.x = p2x - br
            self.ball.bounce_x()

        # For both obstacles same bounce logic
        # If cross vertical line, bounce horizontally
        # If cross horizontal line, bounce vertically
        # Easy to detect when a ball has "entered" the obstacle area
        # Then just check which side it came from
        # If we undo the last ball movement, it should be outside the obstacle area
        # If it's above or below the obstacle area, it must have crossed top/bottom
        # Else it crossed left/right, assume no corner hits for simplicity

        # Ball in left obstacle
        elif (o1x <= bx - br <= o1x + o1w) and (o1y <= by <= o1y + o1h):
            # Undo last movement
            prev_bx = bx - self.ball.vx
            prev_by = by - self.ball.vy
            # Determine which side it came from
            if prev_by < o1y or prev_by > o1y + o1h:
                self.ball.bounce_y()
            else:
                self.ball.bounce_x()

        # Ball in right obstacle
        elif (o2x <= bx - br <= o2x + o2w) and (o2y <= by <= o2y + o2h):
            # Undo last movement
            prev_bx = bx - self.ball.vx
            prev_by = by - self.ball.vy
            # Determine which side it came from
            if prev_by < o2y or prev_by > o2y + o2h:
                self.ball.bounce_y()
            else:
                self.ball.bounce_x()

        # Optional: detect ball out of bounds (score reset)
        left, right = self.ball.boundaries[0]
        if bx - br < left or bx + br > right:
            self._reset_ball()

    def _reset_ball(self):
        """Reset ball to center with reversed direction."""
        self.ball.x = self.width // 2
        self.ball.y = self.height // 2
        self.ball.vx *= -1

    # -------------------------
    # Input + State
    # -------------------------

    def set_player_input(self, player_id, direction):
        if player_id == 1:
            self.player1.set_input(direction)
        elif player_id == 2:
            self.player2.set_input(direction)

    def get_state(self):
        """Return state for rendering/testing."""
        return {
            "player1": self.player1.get_rect(),
            "player2": self.player2.get_rect(),
            "ball": self.ball.get_rect(),
            "width": self.width,
            "height": self.height,
            "obstacle1": self.obstacle1.get_rect(),
            "obstacle2": self.obstacle2.get_rect(),
        }
