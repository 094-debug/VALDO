import os
import pygame

from settings import PLAYER_HEIGHT, LEVEL_Y_OFFSET
from levels import get_level_data


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TILE_SIZE = 50

EMOTE_FILE = "assets/ui/emotes.png"
EMOTE_FRAME_INDEX = 3
EMOTE_SIZE = (45, 45)
CHECKPOINT_INTERACTION_RANGE = 35


def asset_path(relative_path):
    return os.path.join(BASE_DIR, relative_path)


def load_checkpoint_image(level_number):
    data = get_level_data(level_number)
    sprite_data = data["checkpoint_sprite"]

    image = pygame.image.load(
        asset_path(sprite_data["file"])
    ).convert_alpha()

    if "rect" in sprite_data:
        image = image.subsurface(
            pygame.Rect(sprite_data["rect"])
        ).copy()

    if "size" in sprite_data:
        image = pygame.transform.scale(
            image,
            sprite_data["size"]
        )

    return image


def load_emote_image():
    path = asset_path(EMOTE_FILE)

    if not os.path.exists(path):
        print("Asset emote tidak ketemu:", path)
        return create_fallback_emote()

    sheet = pygame.image.load(path).convert_alpha()

    width = sheet.get_width()
    height = sheet.get_height()

    if width > height:
        frame_size = height
        frame_count = width // frame_size

        index = EMOTE_FRAME_INDEX

        if index >= frame_count:
            index = 0

        rect = pygame.Rect(
            index * frame_size,
            0,
            frame_size,
            frame_size
        )

    elif height > width:
        frame_size = width
        frame_count = height // frame_size

        index = EMOTE_FRAME_INDEX

        if index >= frame_count:
            index = 0

        rect = pygame.Rect(
            0,
            index * frame_size,
            frame_size,
            frame_size
        )

    else:
        rect = pygame.Rect(
            0,
            0,
            width,
            height
        )

    image = sheet.subsurface(rect).copy()
    image = pygame.transform.scale(image, EMOTE_SIZE)

    return image


def create_fallback_emote():
    image = pygame.Surface(EMOTE_SIZE, pygame.SRCALPHA)

    pygame.draw.rect(
        image,
        (255, 255, 255),
        image.get_rect(),
        border_radius=6
    )

    pygame.draw.rect(
        image,
        (0, 0, 0),
        image.get_rect(),
        2,
        border_radius=6
    )

    pygame.draw.circle(image, (0, 0, 0), (10, 11), 2)
    pygame.draw.circle(image, (0, 0, 0), (18, 11), 2)

    pygame.draw.arc(
        image,
        (0, 0, 0),
        (8, 10, 12, 12),
        0,
        3.14,
        2
    )

    return image


class Checkpoint(pygame.sprite.Sprite):
    def __init__(self, x, ground_y, image, emote_image):
        super().__init__()

        self.image = image
        self.normal_image = image

        self.emote_image = emote_image
        self.rect = self.image.get_rect()
        self.rect.bottomleft = (x, ground_y)

        self.is_active = False

    def activate(self):
        self.is_active = True
        self.image = self.normal_image

    def deactivate(self):
        self.is_active = False
        self.image = self.normal_image

    def get_interaction_rect(self):
        return self.rect.inflate(
            CHECKPOINT_INTERACTION_RANGE,
            CHECKPOINT_INTERACTION_RANGE
        )

    def get_emote_rect(self):
        emote_rect = self.emote_image.get_rect()

        emote_rect.midbottom = (
            self.rect.centerx,
            self.rect.top + -5
        )

        return emote_rect


class CheckpointManager:
    def __init__(self, level_number=1):
        self.level_number = level_number
        self.checkpoints = pygame.sprite.Group()
        self.create_checkpoints()

    def get_checkpoint_position(self, checkpoint_data):
        if isinstance(checkpoint_data, dict):
            if "x" in checkpoint_data and "ground_y" in checkpoint_data:
                x = checkpoint_data["x"]
                ground_y = checkpoint_data["ground_y"] + LEVEL_Y_OFFSET
                return x, ground_y

            col = checkpoint_data.get("col", 0)
            ground_row = checkpoint_data.get("ground_row", 10)

            x = col * TILE_SIZE
            ground_y = ground_row * TILE_SIZE + LEVEL_Y_OFFSET

            return x, ground_y

        x, ground_y = checkpoint_data
        return x, ground_y + LEVEL_Y_OFFSET

    def create_checkpoints(self):
        data = get_level_data(self.level_number)
        checkpoint_positions = data.get("checkpoints", [])
        checkpoint_image = load_checkpoint_image(self.level_number)
        emote_image = load_emote_image()

        for checkpoint_data in checkpoint_positions:
            x, ground_y = self.get_checkpoint_position(checkpoint_data)

            checkpoint = Checkpoint(
                x,
                ground_y,
                checkpoint_image,
                emote_image
            )

            self.checkpoints.add(checkpoint)

    def is_near_checkpoint(self, player):
        for checkpoint in self.checkpoints:
            if player.rect.colliderect(checkpoint.get_interaction_rect()):
                return True

        return False

    def try_activate_checkpoint(self, player, party):
        for checkpoint in self.checkpoints:
            if player.rect.colliderect(checkpoint.get_interaction_rect()):
                for cp in self.checkpoints:
                    cp.deactivate()

                checkpoint.activate()

                respawn_x = checkpoint.rect.x
                respawn_y = checkpoint.rect.bottom - PLAYER_HEIGHT

                party.set_respawn_position(respawn_x, respawn_y)

                return True

        return False

    def draw(self, screen, camera):
        for checkpoint in self.checkpoints:
            screen.blit(
                checkpoint.image,
                camera.apply(checkpoint.rect)
            )

            if checkpoint.is_active and checkpoint.emote_image:
                screen.blit(
                    checkpoint.emote_image,
                    camera.apply(checkpoint.get_emote_rect())
                )