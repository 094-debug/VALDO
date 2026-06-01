import os
import pygame

from settings import (
    YELLOW,
    HEART_COLOR,
    MAX_HEALTH,
    LEVEL_Y_OFFSET,
)


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TILE_SIZE = 50

COIN_FILE = "assets/items/coin/coin.png"
MEDKIT_FILE = "assets/items/heart/medkit.png"

FOOD_FILES = [
    "assets/items/food/burger.png",
    "assets/items/food/cake.png",
    "assets/items/food/candy.png",
    "assets/items/food/choco.png",
    "assets/items/food/drink.png",
    "assets/items/food/fruit.png",
    "assets/items/food/icecream.png",
    "assets/items/food/milk.png",
    "assets/items/food/pancake.png",
    "assets/items/food/panini.png",
    "assets/items/food/salad.png",
    "assets/items/food/sushi.png",
]

ITEM_ANIMATION_DELAY = 8
COIN_DRAW_SIZE = (30, 30)
MEDKIT_DRAW_SIZE = (36, 36)
FOOD_DRAW_SIZE = (40, 40)

COIN_POSITIONS = {
    1: [
        {"col": 25, "ground_row": 10},
        {"col": 13, "ground_row": 10},
        {"col": 18, "ground_row": 10},
        {"col": 32, "ground_row": 8},
        {"col": 37, "ground_row": 8},
        {"col": 46, "ground_row": 8},
        {"col": 59, "ground_row": 10},
    ],
    2: [
        {"col": 9, "ground_row": 10},
        {"col": 20, "ground_row": 10},
        {"col": 32, "ground_row": 9},
        {"col": 37, "ground_row": 9},
        {"col": 54, "ground_row": 10},
        {"col": 62, "ground_row": 9},
    ],
    3: [
        {"col": 8, "ground_row": 10},
        {"col": 20, "ground_row": 8},
        {"col": 25, "ground_row": 8},
        {"col": 36, "ground_row": 10},
        {"col": 54, "ground_row": 9},
        {"col": 59, "ground_row": 10},
    ],
    4: [
        {"col": 8, "ground_row": 10},
        {"col": 17, "ground_row": 10},
        {"col": 29, "ground_row": 9},
        {"col": 36, "ground_row": 10},
        {"col": 44, "ground_row": 8},
        {"col": 54, "ground_row": 10},
    ],
}


MEDKIT_POSITIONS = {
    1: [
        {"col": 40, "ground_row": 8},
    ],
    2: [
        {"col": 48, "ground_row": 10},
    ],
    3: [
        {"col": 49, "ground_row": 9},
    ],
    4: [
        {"col": 55, "ground_row": 10},
    ],
}



def tile_x(col):
    return col * TILE_SIZE



def ground_y_from_row(ground_row):
    return ground_row * TILE_SIZE + LEVEL_Y_OFFSET



def asset_path(relative_path):
    return os.path.join(BASE_DIR, relative_path)



def load_image(relative_path):
    path = asset_path(relative_path)

    if not os.path.exists(path):
        print("Asset item tidak ketemu:", path)
        return None

    return pygame.image.load(path).convert_alpha()



def split_sheet_frames(relative_path, draw_size):
    image = load_image(relative_path)

    if image is None:
        return []

    width = image.get_width()
    height = image.get_height()
    frames = []

    if width > height:
        frame_size = height
        frame_count = width // frame_size

        for i in range(frame_count):
            rect = pygame.Rect(
                i * frame_size,
                0,
                frame_size,
                frame_size
            )

            frame = image.subsurface(rect).copy()
            frame = pygame.transform.scale(frame, draw_size)
            frames.append(frame)

    elif height > width:
        frame_size = width
        frame_count = height // frame_size

        for i in range(frame_count):
            rect = pygame.Rect(
                0,
                i * frame_size,
                frame_size,
                frame_size
            )

            frame = image.subsurface(rect).copy()
            frame = pygame.transform.scale(frame, draw_size)
            frames.append(frame)

    else:
        frame = pygame.transform.scale(image, draw_size)
        frames.append(frame)

    return frames



def create_fallback_surface(size, color):
    image = pygame.Surface(size, pygame.SRCALPHA)
    pygame.draw.ellipse(image, color, image.get_rect())
    return image


class AnimatedItem(pygame.sprite.Sprite):
    def __init__(self, x, ground_y, frames, fallback_color, value=0, heal_amount=0):
        super().__init__()

        if frames:
            self.frames = frames
        else:
            self.frames = [
                create_fallback_surface(
                    (28, 28),
                    fallback_color
                )
            ]

        self.frame_index = 0
        self.frame_timer = 0
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.midbottom = (x, ground_y)

        self.value = value
        self.heal_amount = heal_amount

        self.base_bottom = self.rect.bottom
        self.bob_timer = 0

    def update_animation(self):
        if len(self.frames) <= 1:
            return

        self.frame_timer += 1

        if self.frame_timer >= ITEM_ANIMATION_DELAY:
            self.frame_timer = 0
            self.frame_index += 1

            if self.frame_index >= len(self.frames):
                self.frame_index = 0

            midbottom = self.rect.midbottom
            self.image = self.frames[self.frame_index]
            self.rect = self.image.get_rect(midbottom=midbottom)

    def update_bob(self):
        self.bob_timer += 1

        if self.bob_timer >= 120:
            self.bob_timer = 0

        offset = 0

        if 15 <= self.bob_timer < 30:
            offset = -1
        elif 30 <= self.bob_timer < 45:
            offset = -2
        elif 45 <= self.bob_timer < 60:
            offset = -1

        self.rect.bottom = self.base_bottom + offset

    def update(self):
        self.update_animation()
        self.update_bob()


class Coin(AnimatedItem):
    def __init__(self, x, ground_y, value=1):
        frames = split_sheet_frames(COIN_FILE, COIN_DRAW_SIZE)
        super().__init__(
            x,
            ground_y,
            frames,
            YELLOW,
            value=value,
            heal_amount=0
        )


class Medkit(AnimatedItem):
    def __init__(self, x, ground_y):
        frames = split_sheet_frames(MEDKIT_FILE, MEDKIT_DRAW_SIZE)
        super().__init__(
            x,
            ground_y,
            frames,
            HEART_COLOR,
            value=0,
            heal_amount=1
        )


class Food(AnimatedItem):
    def __init__(self, x, ground_y, food_file):
        frames = split_sheet_frames(food_file, FOOD_DRAW_SIZE)
        super().__init__(
            x,
            ground_y,
            frames,
            HEART_COLOR,
            value=0,
            heal_amount=1
        )


class ItemManager:
    def __init__(self, level_number=1):
        self.level_number = level_number

        self.coins = pygame.sprite.Group()
        self.heal_items = pygame.sprite.Group()

        self.food_index = 0

        self.create_coins()
        self.create_medkits()

    def create_coins(self):
        coin_positions = COIN_POSITIONS.get(
            self.level_number,
            []
        )

        for data in coin_positions:
            x = tile_x(data.get("col", 0))
            ground_y = ground_y_from_row(data.get("ground_row", 10))
            self.coins.add(Coin(x, ground_y, value=1))

    def create_medkits(self):
        medkit_positions = MEDKIT_POSITIONS.get(
            self.level_number,
            []
        )

        for data in medkit_positions:
            x = tile_x(data.get("col", 0))
            ground_y = ground_y_from_row(data.get("ground_row", 10))
            self.heal_items.add(Medkit(x, ground_y))

    def spawn_coin_drop(self, x, ground_y, amount=1):
        amount = max(1, int(amount))

        spacing = 24
        start_x = x - ((amount - 1) * spacing // 2)

        for i in range(amount):
            coin_x = start_x + i * spacing
            self.coins.add(Coin(coin_x, ground_y, value=1))

    def spawn_medkit_drop(self, x, ground_y):
        self.heal_items.add(Medkit(x, ground_y))

    def spawn_food_from_vending(self, x, ground_y):
        if not FOOD_FILES:
            return

        food_file = FOOD_FILES[self.food_index % len(FOOD_FILES)]
        self.food_index += 1

        self.heal_items.add(Food(x, ground_y, food_file))

    def spawn_drops(self, drops):
        for drop in drops:
            x = drop.get("x", 0)
            ground_y = drop.get("ground_y", 0)
            coins = drop.get("coins", 1)
            heal = drop.get("heal", False)

            self.spawn_coin_drop(x, ground_y, coins)

            if heal:
                self.spawn_medkit_drop(x, ground_y)

    def update(self):
        self.coins.update()
        self.heal_items.update()

    def check_coin_collision(self, player):
        collected_coins = pygame.sprite.spritecollide(
            player,
            self.coins,
            True
        )

        total_value = 0

        for coin in collected_coins:
            total_value += coin.value

        return total_value

    def check_heart_collision(self, player, current_health):
        if current_health >= MAX_HEALTH:
            return 0

        collected_items = pygame.sprite.spritecollide(
            player,
            self.heal_items,
            True
        )

        total_heal = 0

        for item in collected_items:
            total_heal += item.heal_amount

        return total_heal

    def draw(self, screen, camera):
        for coin in self.coins:
            screen.blit(
                coin.image,
                camera.apply(coin.rect)
            )

        for item in self.heal_items:
            screen.blit(
                item.image,
                camera.apply(item.rect)
            )
