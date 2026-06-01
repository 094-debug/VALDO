import os
import pygame

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    SKY_BLUE,
    LEVEL_Y_OFFSET,
    BG_BRIGHTNESS,
)

from levels import get_level_data


TILE_SIZE = 50
SOURCE_TILE_SIZE = 16

CAMPFIRE_FILE = "assets/campfire/campfire_sheet.png"
CAMPFIRE_WIDTH = 80
CAMPFIRE_HEIGHT = 80
CAMPFIRE_ANIMATION_DELAY = 8
CAMPFIRE_INTERACTION_RANGE = 50

VENDING_FILE = "assets/tilesets/universal/street_props.png"
VENDING_RECT = (20, 16, 24, 32)
VENDING_WIDTH = 60
VENDING_HEIGHT = 80
VENDING_INTERACTION_RANGE = 50

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def asset_path(relative_path):
    return os.path.join(BASE_DIR, relative_path)


def load_image(relative_path):
    path = asset_path(relative_path)

    if not os.path.exists(path):
        print("Asset tidak ketemu:", path)
        return None

    return pygame.image.load(path).convert_alpha()


def crop(surface, rect):
    return surface.subsurface(pygame.Rect(rect)).copy()


def scale_nearest(surface, width, height):
    return pygame.transform.scale(
        surface,
        (int(width), int(height))
    )


def apply_alpha(surface, alpha):
    new_surface = surface.copy()
    new_surface.set_alpha(alpha)
    return new_surface


def dim_color(color, factor):
    r, g, b = color

    return (
        int(r * factor),
        int(g * factor),
        int(b * factor)
    )


def adjust_brightness(surface, factor):
    new_surface = surface.copy()

    new_surface.fill(
        (
            int(255 * factor),
            int(255 * factor),
            int(255 * factor)
        ),
        special_flags=pygame.BLEND_RGB_MULT
    )

    return new_surface


class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, image):
        super().__init__()

        self.image = image
        self.rect = self.image.get_rect(topleft=(x, y))


class Decoration:
    def __init__(self, image, x, y, anchor="bottomleft"):
        self.image = image
        self.rect = self.image.get_rect()

        if anchor == "bottomleft":
            self.rect.bottomleft = (x, y)
        else:
            self.rect.topleft = (x, y)


class Campfire(pygame.sprite.Sprite):
    def __init__(self, x, ground_y):
        super().__init__()

        self.frames = self.load_frames()
        self.frame_index = 0
        self.frame_timer = 0

        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.bottomleft = (x, ground_y)

    def create_fallback_frames(self):
        image = pygame.Surface(
            (CAMPFIRE_WIDTH, CAMPFIRE_HEIGHT),
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            image,
            (120, 70, 30),
            (20, 50, 40, 12)
        )

        pygame.draw.polygon(
            image,
            (255, 120, 30),
            [(40, 18), (25, 52), (55, 52)]
        )

        pygame.draw.polygon(
            image,
            (255, 220, 50),
            [(40, 28), (32, 52), (48, 52)]
        )

        return [image]

    def load_frames(self):
        sheet = load_image(CAMPFIRE_FILE)

        if sheet is None:
            return self.create_fallback_frames()

        frames = []

        width = sheet.get_width()
        height = sheet.get_height()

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

                frame = sheet.subsurface(rect).copy()
                frame = scale_nearest(
                    frame,
                    CAMPFIRE_WIDTH,
                    CAMPFIRE_HEIGHT
                )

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

                frame = sheet.subsurface(rect).copy()
                frame = scale_nearest(
                    frame,
                    CAMPFIRE_WIDTH,
                    CAMPFIRE_HEIGHT
                )

                frames.append(frame)

        else:
            frame = scale_nearest(
                sheet,
                CAMPFIRE_WIDTH,
                CAMPFIRE_HEIGHT
            )

            frames.append(frame)

        if not frames:
            return self.create_fallback_frames()

        return frames

    def update(self):
        if len(self.frames) <= 1:
            return

        self.frame_timer += 1

        if self.frame_timer >= CAMPFIRE_ANIMATION_DELAY:
            self.frame_timer = 0
            self.frame_index += 1

            if self.frame_index >= len(self.frames):
                self.frame_index = 0

            bottomleft = self.rect.bottomleft
            self.image = self.frames[self.frame_index]
            self.rect = self.image.get_rect()
            self.rect.bottomleft = bottomleft

    def get_interaction_rect(self):
        return self.rect.inflate(
            CAMPFIRE_INTERACTION_RANGE,
            CAMPFIRE_INTERACTION_RANGE
        )


class VendingMachine(pygame.sprite.Sprite):
    def __init__(self, x, ground_y):
        super().__init__()

        self.image = self.load_vending_image()
        self.rect = self.image.get_rect()
        self.rect.bottomleft = (x, ground_y)

    def create_fallback_image(self):
        image = pygame.Surface(
            (VENDING_WIDTH, VENDING_HEIGHT),
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            image,
            (90, 90, 115),
            image.get_rect()
        )

        pygame.draw.rect(
            image,
            (25, 25, 45),
            (10, 10, 30, 38)
        )

        pygame.draw.rect(
            image,
            (180, 180, 200),
            (43, 14, 12, 44)
        )

        pygame.draw.rect(
            image,
            (60, 60, 80),
            image.get_rect(),
            3
        )

        return image

    def load_vending_image(self):
        sheet = load_image(VENDING_FILE)

        if sheet is None:
            return self.create_fallback_image()

        image = sheet.subsurface(
            pygame.Rect(VENDING_RECT)
        ).copy()

        image = scale_nearest(
            image,
            VENDING_WIDTH,
            VENDING_HEIGHT
        )

        return image

    def get_interaction_rect(self):
        return self.rect.inflate(
            VENDING_INTERACTION_RANGE,
            VENDING_INTERACTION_RANGE
        )


class LevelAssets:
    def __init__(self, data):
        self.data = data
        self.background_layers = []
        self.terrain_tiles = {}
        self.sprites = {}

        self.load_background_layers()
        self.load_terrain_tiles()
        self.load_sprites()

    def load_background_layers(self):
        for relative_path, speed in self.data.get("background_layers", []):
            image = load_image(relative_path)

            if image is None:
                continue

            image = scale_nearest(
                image,
                SCREEN_WIDTH,
                SCREEN_HEIGHT
            )

            image = adjust_brightness(
                image,
                BG_BRIGHTNESS
            )

            self.background_layers.append((image, speed))

    def load_terrain_tiles(self):
        terrain = load_image(self.data["terrain_file"])

        if terrain is None:
            return

        for name, coords in self.data["terrain_tiles"].items():
            col, row = coords

            tile = crop(
                terrain,
                (
                    col * SOURCE_TILE_SIZE,
                    row * SOURCE_TILE_SIZE,
                    SOURCE_TILE_SIZE,
                    SOURCE_TILE_SIZE,
                )
            )

            tile = scale_nearest(
                tile,
                TILE_SIZE,
                TILE_SIZE
            )

            self.terrain_tiles[name] = tile

    def load_sprites(self):
        for name, sprite_data in self.data.get("sprites", {}).items():
            image = load_image(sprite_data["file"])

            if image is None:
                continue

            if "rect" in sprite_data:
                image = crop(image, sprite_data["rect"])

            if "size" in sprite_data:
                width, height = sprite_data["size"]
                image = scale_nearest(image, width, height)

            if "alpha" in sprite_data:
                image = apply_alpha(image, sprite_data["alpha"])

            self.sprites[name] = image

    def get_terrain(self, name):
        if name in self.terrain_tiles:
            return self.terrain_tiles[name]

        fallback = pygame.Surface(
            (TILE_SIZE, TILE_SIZE),
            pygame.SRCALPHA
        )
        fallback.fill((80, 180, 90))
        return fallback

    def get_sprite(self, name):
        if name in self.sprites:
            return self.sprites[name]

        print("Sprite tidak ketemu:", name)

        fallback = pygame.Surface(
            (TILE_SIZE, TILE_SIZE),
            pygame.SRCALPHA
        )
        fallback.fill((255, 0, 255))
        return fallback


class Level:
    def __init__(self, level_number):
        self.level_number = level_number
        self.data = get_level_data(level_number)
        self.assets = LevelAssets(self.data)

        self.platforms = pygame.sprite.Group()
        self.terrain_platforms = pygame.sprite.Group()

        self.solid_objects = pygame.sprite.Group()
        self.bridge_objects = pygame.sprite.Group()

        self.decorations_back = []
        self.decorations_water = []
        self.decorations_front = []

        self.campfire = None
        self.vending_machine = None

        self.create_level()

    def create_level(self):
        solid_map = set()

        for start_col, end_col, top_row in self.data.get("ground_segments", []):
            for col in range(start_col, end_col):
                for row in range(top_row, 14):
                    solid_map.add((col, row))

        for col, row in sorted(solid_map, key=lambda item: (item[1], item[0])):
            image = self.choose_ground_tile(col, row, solid_map)

            x = col * TILE_SIZE
            y = row * TILE_SIZE + LEVEL_Y_OFFSET

            platform = Platform(x, y, image)

            self.platforms.add(platform)
            self.terrain_platforms.add(platform)

        self.create_solid_objects()
        self.create_decorations()
        self.create_vending_machine()
        self.create_campfire()

    def update(self):
        if self.campfire:
            self.campfire.update()

    def is_near_campfire(self, player):
        if not self.campfire:
            return False

        return player.rect.colliderect(
            self.campfire.get_interaction_rect()
        )

    def is_near_vending_machine(self, player):
        if not self.vending_machine:
            return False

        return player.rect.colliderect(
            self.vending_machine.get_interaction_rect()
        )

    def add_decoration_by_layer(self, decoration, layer):
        if layer == "back":
            self.decorations_back.append(decoration)
        elif layer == "water":
            self.decorations_water.append(decoration)
        else:
            self.decorations_front.append(decoration)

    def prepare_item_image(self, item):
        image = self.assets.get_sprite(item["sprite"])

        if "alpha" in item:
            image = apply_alpha(image, item["alpha"])

        return image

    def create_solid_objects(self):
        for item in self.data.get("solid_objects", []):
            image = self.prepare_item_image(item)
            x, y = self.get_item_position(item, image)

            if item.get("solid", True):
                platform = Platform(x, y, image)
                self.platforms.add(platform)

                layer = item.get("layer", "front")

                if layer == "bridge":
                    self.bridge_objects.add(platform)
                else:
                    self.solid_objects.add(platform)
            else:
                decoration = Decoration(image, x, y, "topleft")
                layer = item.get("layer", "front")
                self.add_decoration_by_layer(decoration, layer)

    def create_decorations(self):
        for item in self.data.get("decorations", []):
            image = self.prepare_item_image(item)

            if "x" in item and "y" in item:
                x = item["x"]
                y = item["y"] + LEVEL_Y_OFFSET
                decoration = Decoration(image, x, y, "topleft")
            else:
                col = item.get("col", 0)
                x = col * TILE_SIZE

                if "ground_row" in item:
                    ground_row = item["ground_row"]
                    ground_y = ground_row * TILE_SIZE + LEVEL_Y_OFFSET
                    decoration = Decoration(image, x, ground_y, "bottomleft")
                elif "row" in item:
                    row = item["row"]
                    y = row * TILE_SIZE + LEVEL_Y_OFFSET
                    decoration = Decoration(image, x, y, "topleft")
                else:
                    print("Decoration kurang ground_row / row:", item)
                    continue

            layer = item.get("layer", "front")
            self.add_decoration_by_layer(decoration, layer)

    def create_vending_machine(self):
        vending_data = self.data.get("vending_machine")

        if vending_data is None:
            return

        if "x" in vending_data and "ground_y" in vending_data:
            vending_x = vending_data["x"]
            vending_ground_y = vending_data["ground_y"] + LEVEL_Y_OFFSET

        else:
            col = vending_data.get("col", 0)
            ground_row = vending_data.get("ground_row", 10)

            vending_x = col * TILE_SIZE
            vending_ground_y = ground_row * TILE_SIZE + LEVEL_Y_OFFSET

        self.vending_machine = VendingMachine(
            vending_x,
            vending_ground_y
        )

    def create_campfire(self):
        campfire_position = self.data.get("campfire")

        if campfire_position is None:
            print("Data campfire belum ada di level:", self.level_number)
            return

        campfire_x, campfire_y = campfire_position

        campfire_top_y = campfire_y + LEVEL_Y_OFFSET
        campfire_ground_y = campfire_top_y + TILE_SIZE

        self.campfire = Campfire(campfire_x, campfire_ground_y)

    def get_item_position(self, item, image=None):
        if "x" in item and "y" in item:
            return item["x"], item["y"] + LEVEL_Y_OFFSET

        col = item.get("col", 0)
        x = col * TILE_SIZE

        if "ground_row" in item:
            ground_row = item["ground_row"]
            ground_y = ground_row * TILE_SIZE + LEVEL_Y_OFFSET

            if image is not None:
                y = ground_y - image.get_height()
            else:
                y = ground_y

            return x, y

        row = item.get("row", 0)
        y = row * TILE_SIZE + LEVEL_Y_OFFSET

        return x, y

    def choose_ground_tile(self, col, row, solid_map):
        up = (col, row - 1) in solid_map
        left = (col - 1, row) in solid_map
        right = (col + 1, row) in solid_map

        if not up:
            if not left:
                return self.assets.get_terrain("top_left")

            if not right:
                return self.assets.get_terrain("top_right")

            return self.assets.get_terrain("top_center")

        if not left:
            return self.assets.get_terrain("left_wall")

        if not right:
            return self.assets.get_terrain("right_wall")

        if row >= 13:
            return self.assets.get_terrain("dirt")

        return self.assets.get_terrain("middle")

    def draw_parallax_layer(self, screen, image, camera, speed):
        width = image.get_width()
        offset = int(camera.offset_x * speed) % width

        x = -offset

        while x > -width:
            x -= width

        while x < SCREEN_WIDTH:
            screen.blit(image, (x, 0))
            x += width

    def draw_background(self, screen, camera):
        screen.fill(
            dim_color(
                SKY_BLUE,
                BG_BRIGHTNESS
            )
        )

        for image, speed in self.assets.background_layers:
            self.draw_parallax_layer(
                screen,
                image,
                camera,
                speed
            )

    def draw(self, screen, camera):
        self.draw_background(screen, camera)

        for decoration in self.decorations_back:
            screen.blit(
                decoration.image,
                camera.apply(decoration.rect)
            )

        for bridge in self.bridge_objects:
            screen.blit(
                bridge.image,
                camera.apply(bridge.rect)
            )

        for decoration in self.decorations_water:
            screen.blit(
                decoration.image,
                camera.apply(decoration.rect)
            )

        for platform in self.terrain_platforms:
            screen.blit(
                platform.image,
                camera.apply(platform.rect)
            )

        for solid in self.solid_objects:
            screen.blit(
                solid.image,
                camera.apply(solid.rect)
            )

        for decoration in self.decorations_front:
            screen.blit(
                decoration.image,
                camera.apply(decoration.rect)
            )

        if self.vending_machine:
            screen.blit(
                self.vending_machine.image,
                camera.apply(self.vending_machine.rect)
            )

        if self.campfire:
            screen.blit(
                self.campfire.image,
                camera.apply(self.campfire.rect)
            )