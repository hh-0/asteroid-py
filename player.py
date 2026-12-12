import circleshape
from constants import PLAYER_RADIUS


class Player(circleshape.CircleShape):
    def __init__(self, x: int, y: int) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
