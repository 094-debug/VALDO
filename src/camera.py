from settings import SCREEN_WIDTH, LEVEL_WIDTH


class Camera:
    def __init__(self):
        self.offset_x = 0

    def update(self, target):
        self.offset_x = target.rect.centerx - SCREEN_WIDTH // 2

        if self.offset_x < 0:
            self.offset_x = 0

        max_offset = LEVEL_WIDTH - SCREEN_WIDTH

        if self.offset_x > max_offset:
            self.offset_x = max_offset

    def apply(self, rect):
        return rect.move(-self.offset_x, 0)