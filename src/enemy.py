import os
import pygame

from settings import (
    RED,
    LEVEL_Y_OFFSET,
)


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TILE_SIZE = 50
ENEMY_ANIMATION_DELAY = 8
ENEMY_ATTACK_ANIMATION_DELAY = 7
ENEMY_HURT_COOLDOWN = 12
DEFAULT_DROP_GROUND_ROW = 10
MIN_VISIBLE_PIXELS = 12


def tile_x(col):
    return col * TILE_SIZE


def tile_patrol(tile_count):
    return tile_count * TILE_SIZE


def ground_y_from_row(row):
    return row * TILE_SIZE + LEVEL_Y_OFFSET


def asset_path(relative_path):
    return os.path.join(BASE_DIR, relative_path)


def load_image(relative_path):
    path = asset_path(relative_path)

    if not os.path.exists(path):
        print("Asset enemy tidak ketemu:", path)
        return None

    return pygame.image.load(path).convert_alpha()


def is_frame_visible(frame):
    mask = pygame.mask.from_surface(frame)
    return mask.count() >= MIN_VISIBLE_PIXELS


def split_sheet_frames(relative_path, draw_size, frame_size=None):
    image = load_image(relative_path)

    if image is None:
        return []

    width = image.get_width()
    height = image.get_height()
    frames = []

    if frame_size is not None:
        frame_width = frame_size[0]
        frame_height = frame_size[1]

        if frame_width <= 0 or frame_height <= 0:
            return []

        cols = width // frame_width
        rows = height // frame_height

        for row in range(rows):
            for col in range(cols):
                rect = pygame.Rect(
                    col * frame_width,
                    row * frame_height,
                    frame_width,
                    frame_height
                )

                frame = image.subsurface(rect).copy()

                if not is_frame_visible(frame):
                    continue

                frame = pygame.transform.scale(frame, draw_size)
                frames.append(frame)

        return frames

    if width > height:
        frame_size_auto = height
        frame_count = width // frame_size_auto

        for i in range(frame_count):
            rect = pygame.Rect(
                i * frame_size_auto,
                0,
                frame_size_auto,
                frame_size_auto
            )

            frame = image.subsurface(rect).copy()

            if not is_frame_visible(frame):
                continue

            frame = pygame.transform.scale(frame, draw_size)
            frames.append(frame)

    elif height > width:
        frame_size_auto = width
        frame_count = height // frame_size_auto

        for i in range(frame_count):
            rect = pygame.Rect(
                0,
                i * frame_size_auto,
                frame_size_auto,
                frame_size_auto
            )

            frame = image.subsurface(rect).copy()

            if not is_frame_visible(frame):
                continue

            frame = pygame.transform.scale(frame, draw_size)
            frames.append(frame)

    else:
        if is_frame_visible(image):
            frame = pygame.transform.scale(image, draw_size)
            frames.append(frame)

    return frames


def load_frames_from_files(files, draw_size, frame_size=None):
    if isinstance(files, str):
        files = [files]

    for file_path in files:
        frames = split_sheet_frames(
            file_path,
            draw_size,
            frame_size
        )

        if frames:
            return frames

    return []


def create_fallback_enemy(size):
    image = pygame.Surface(size, pygame.SRCALPHA)
    image.fill(RED)
    return image


ENEMY_TYPES = {
    "onion_lad": {
        "file": "assets/sprites/enemy/onion_lad/run_jump.png",
        "attack_file": "assets/sprites/enemy/onion_lad/jump_punch.png",
        "size": (48, 48),
        "hp": 1,
        "speed": 1.5,
        "coins": 2,
        "face": "right",
        "attack_range": 45,
        "attack_vertical_range": 65,
        "attack_duration": 28,
        "attack_cooldown": 75,
    },
    "spikey_bub": {
        "file": "assets/sprites/enemy/spikey_bub/running.png",
        "attack_file": "assets/sprites/enemy/spikey_bub/protection.png",
        "size": (48, 48),
        "hp": 1,
        "speed": 1.7,
        "coins": 2,
        "face": "left",
        "attack_range": 40,
        "attack_vertical_range": 65,
        "attack_duration": 26,
        "attack_cooldown": 80,
    },
    "roach": {
        "file": "assets/sprites/enemy/roach/roach_running.png",
        "size": (48, 48),
        "hp": 1,
        "speed": 2.0,
        "coins": 2,
        "face": "right",
        "attack_range": 0,
    },
    "orange": {
        "file": "assets/sprites/enemy/orange/walking.png",
        "attack_file": "assets/sprites/enemy/orange/kick_attack.png",
        "size": (54, 54),
        "hp": 2,
        "speed": 1.8,
        "coins": 3,
        "face": "right",
        "attack_range": 50,
        "attack_vertical_range": 70,
        "attack_duration": 32,
        "attack_cooldown": 85,
    },
    "robo_pumpkin": {
        "file": "assets/sprites/enemy/robo_pumpkin/walking.png",
        "size": (50, 50),
        "hp": 2,
        "speed": 1.6,
        "coins": 3,
        "face": "left",
        "attack_range": 0,
    },
    "snip_snap_crab": {
        "file": "assets/sprites/enemy/snip_snap_crab/movement.png",
        "attack_file": "assets/sprites/enemy/snip_snap_crab/reach_pinch.png",
        "size": (52, 52),
        "hp": 2,
        "speed": 1.6,
        "coins": 3,
        "face": "right",
        "attack_range": 50,
        "attack_vertical_range": 65,
        "attack_duration": 32,
        "attack_cooldown": 85,
    },
    "fairy": {
        "file": "assets/sprites/enemy/fairy/idle_flying.png",
        "attack_file": "assets/sprites/enemy/fairy/magic_release.png",
        "size": (54, 54),
        "hp": 1,
        "speed": 1.2,
        "coins": 3,
        "flying": True,
        "face": "right",
        "attack_range": 65,
        "attack_vertical_range": 105,
        "attack_duration": 34,
        "attack_cooldown": 95,
    },
    "moe_scotty": {
        "file": "assets/sprites/enemy/moe_scotty/flying.png",
        "attack_file": "assets/sprites/enemy/moe_scotty/sting_attack.png",
        "size": (54, 54),
        "hp": 1,
        "speed": 1.4,
        "coins": 3,
        "flying": True,
        "face": "right",
        "attack_range": 60,
        "attack_vertical_range": 100,
        "attack_duration": 30,
        "attack_cooldown": 90,
    },
    "chi_chi_bird": {
        "file": "assets/sprites/enemy/chi_chi_the_bird/flap_wings.png",
        "attack_file": "assets/sprites/enemy/chi_chi_the_bird/aerial_attack.png",
        "size": (46, 46),
        "hp": 1,
        "speed": 1.6,
        "coins": 3,
        "flying": True,
        "face": "left",
        "attack_range": 60,
        "attack_vertical_range": 100,
        "attack_duration": 30,
        "attack_cooldown": 90,
    },

    "grizzly": {
        "file": "assets/sprites/enemy/grizzly/walking.png",
        "attack_file": "assets/sprites/enemy/grizzly/attack.png",
        "frame_size": (48, 32),
        "attack_frame_size": (48, 32),
        "size": (90, 60),
        "attack_size": (96, 64),
        "hp": 3,
        "speed": 1.15,
        "coins": 5,
        "face": "left",
        "attack_range": 55,
        "attack_vertical_range": 80,
        "attack_duration": 36,
        "attack_cooldown": 90,
    },

    "big_red_boss": {
        "file": "assets/sprites/enemy/big_red/running.png",
        "attack_file": [
            "assets/sprites/enemy/big_red/super_punch.png",
            "assets/sprites/enemy/big_red/punching.png",
        ],
        "attack_frame_size": (64, 32),
        "size": (130, 130),
        "attack_size": (190, 95),
        "hp": 10,
        "speed": 1.20,
        "coins": 12,
        "boss": True,
        "face": "right",
        "attack_range": 85,
        "attack_vertical_range": 105,
        "attack_duration": 42,
        "attack_cooldown": 105,
    },
}


ENEMY_POSITIONS = {
    1: [
        {"type": "onion_lad", "col": 20, "ground_row": 10, "patrol_tiles": 4},
        {"type": "roach", "col": 40, "ground_row": 8, "patrol_tiles": 3},
        {"type": "spikey_bub", "col": 32, "ground_row": 8, "patrol_tiles": 4, "heal": True},
        {"type": "onion_lad", "col": 55, "ground_row": 10, "patrol_tiles": 4},
        {"type": "orange", "col": 60, "ground_row": 10, "patrol_tiles": 4},
    ],

    2: [
        {"type": "snip_snap_crab", "col": 7, "ground_row": 10, "patrol_tiles": 3},
        {"type": "roach", "col": 23, "ground_row": 10, "patrol_tiles": 3},
        {"type": "fairy", "col": 32, "y": 400, "patrol_tiles": 4, "drop_ground_row": 9},
        {"type": "snip_snap_crab", "col": 39, "ground_row": 9, "patrol_tiles": 4, "heal": True},
        {"type": "orange", "col": 51, "ground_row": 10, "patrol_tiles": 4},
        {"type": "moe_scotty", "col": 63, "y": 400, "patrol_tiles": 4, "drop_ground_row": 9},
    ],

    3: [
        {"type": "robo_pumpkin", "col": 21, "ground_row": 8, "patrol_tiles": 3},
        {"type": "spikey_bub", "col":38, "ground_row": 10, "patrol_tiles": 3},
        {"type": "fairy", "col": 25, "y": 350, "patrol_tiles": 3, "drop_ground_row": 8},
        {"type": "orange", "col": 48, "ground_row": 9, "patrol_tiles": 4, "heal": True},
        {"type": "grizzly", "col": 62, "ground_row": 10, "patrol_tiles": 4},
        {"type": "robo_pumpkin", "col": 9, "ground_row": 10, "patrol_tiles": 3},
    ],

    4: [
        {"type": "spikey_bub", "col": 11, "ground_row": 10, "patrol_tiles": 4},
        {"type": "orange", "col": 25, "ground_row": 9, "patrol_tiles": 3},
        {"type": "chi_chi_bird", "col": 29, "y": 400, "patrol_tiles": 3, "drop_ground_row": 9},
        {"type": "grizzly", "col": 37, "ground_row": 10, "patrol_tiles": 3, "heal": True},
        {"type": "robo_pumpkin", "col": 46, "ground_row": 8, "patrol_tiles": 3},
        {"type": "big_red_boss", "col": 60, "ground_row": 10, "patrol_tiles": 5},
    ],
}


class Enemy(pygame.sprite.Sprite):
    def __init__(self, data):
        super().__init__()

        enemy_type = data.get("type", "onion_lad")
        config = ENEMY_TYPES.get(enemy_type, ENEMY_TYPES["onion_lad"])

        self.enemy_type = enemy_type
        self.is_boss = config.get("boss", False)
        self.is_flying = config.get("flying", False)
        self.face = config.get("face", "right")

        walk_size = config.get("size", (48, 48))
        attack_size = config.get("attack_size", walk_size)

        walk_frame_size = config.get("frame_size")
        attack_frame_size = config.get("attack_frame_size", walk_frame_size)

        self.walk_frames = load_frames_from_files(
            config["file"],
            walk_size,
            walk_frame_size
        )

        self.attack_frames = []
        attack_file = config.get("attack_file")

        if attack_file:
            self.attack_frames = load_frames_from_files(
                attack_file,
                attack_size,
                attack_frame_size
            )

        if not self.walk_frames:
            self.walk_frames = [
                create_fallback_enemy(walk_size)
            ]

        self.frames = self.walk_frames
        self.frame_index = 0
        self.frame_timer = 0
        self.image = self.frames[self.frame_index]

        if "col" in data:
            x = tile_x(data["col"])
        else:
            x = data.get("x", 0)

        if "y" in data:
            y = data["y"] + LEVEL_Y_OFFSET
            self.rect = self.image.get_rect(topleft=(x, y))
        else:
            ground_row = data.get("ground_row", 10)
            ground_y = ground_y_from_row(ground_row)
            self.rect = self.image.get_rect(midbottom=(x, ground_y))

        self.start_x = self.rect.x
        self.start_y = self.rect.y

        self.speed = data.get("speed", config.get("speed", 1.5))
        self.direction = data.get("direction", 1)

        if "patrol_tiles" in data:
            self.patrol_distance = tile_patrol(data["patrol_tiles"])
        else:
            self.patrol_distance = data.get("patrol", 160)

        self.health = data.get("hp", config.get("hp", 1))
        self.max_health = self.health

        self.coin_reward = data.get("coins", config.get("coins", 2))
        self.drop_heal = data.get("heal", False)

        self.attack_range = config.get("attack_range", 0)
        self.attack_vertical_range = config.get("attack_vertical_range", 70)
        self.attack_cooldown = 0
        self.attack_cooldown_time = config.get("attack_cooldown", 80)
        self.attack_duration = config.get("attack_duration", 28)
        self.attack_timer = 0
        self.state = "walk"

        drop_ground_row = data.get("drop_ground_row")

        if drop_ground_row is not None:
            self.drop_ground_y = ground_y_from_row(drop_ground_row)
        elif "ground_row" in data:
            self.drop_ground_y = ground_y_from_row(
                data.get("ground_row", DEFAULT_DROP_GROUND_ROW)
            )
        else:
            self.drop_ground_y = ground_y_from_row(DEFAULT_DROP_GROUND_ROW)

        self.hurt_cooldown = 0
        self.float_timer = 0

    def get_current_image(self):
        image = self.frames[self.frame_index]
        should_flip = False

        if self.face == "right":
            if self.direction < 0:
                should_flip = True

        elif self.face == "left":
            if self.direction > 0:
                should_flip = True

        elif self.face == "front":
            should_flip = False

        if should_flip:
            image = pygame.transform.flip(image, True, False)

        return image

    def set_frames(self, new_frames, state_name):
        if not new_frames:
            new_frames = self.walk_frames
            state_name = "walk"

        if self.frames is not new_frames or self.state != state_name:
            old_midbottom = self.rect.midbottom
            old_center = self.rect.center

            self.frames = new_frames
            self.state = state_name
            self.frame_index = 0
            self.frame_timer = 0
            self.image = self.get_current_image()

            if self.is_flying:
                self.rect = self.image.get_rect(center=old_center)
            else:
                self.rect = self.image.get_rect(midbottom=old_midbottom)

    def start_attack(self):
        if not self.attack_frames:
            return

        self.set_frames(self.attack_frames, "attack")
        self.attack_cooldown = self.attack_cooldown_time
        self.attack_timer = self.attack_duration

    def finish_attack(self):
        self.attack_timer = 0
        self.set_frames(self.walk_frames, "walk")

    def update_attack_trigger(self, player):
        if player is None:
            return

        if not self.attack_frames:
            return

        if self.attack_range <= 0:
            return

        if self.attack_cooldown > 0:
            return

        distance_x = abs(player.rect.centerx - self.rect.centerx)
        distance_y = abs(player.rect.centery - self.rect.centery)

        if distance_x <= self.attack_range and distance_y <= self.attack_vertical_range:
            if player.rect.centerx < self.rect.centerx:
                self.direction = -1
            else:
                self.direction = 1

            self.start_attack()

    def update_animation(self):
        if len(self.frames) <= 1:
            self.image = self.get_current_image()
            return

        self.frame_timer += 1

        delay = ENEMY_ANIMATION_DELAY

        if self.state == "attack":
            delay = ENEMY_ATTACK_ANIMATION_DELAY

        if self.frame_timer >= delay:
            self.frame_timer = 0
            self.frame_index += 1

            if self.frame_index >= len(self.frames):
                self.frame_index = 0

        old_midbottom = self.rect.midbottom
        old_center = self.rect.center

        self.image = self.get_current_image()

        if self.is_flying:
            self.rect = self.image.get_rect(center=old_center)
        else:
            self.rect = self.image.get_rect(midbottom=old_midbottom)

    def update_flying_float(self):
        self.float_timer += 1

        if self.float_timer >= 120:
            self.float_timer = 0

        offset = 0

        if 15 <= self.float_timer < 30:
            offset = -1
        elif 30 <= self.float_timer < 45:
            offset = -2
        elif 45 <= self.float_timer < 60:
            offset = -1

        self.rect.y = self.start_y + offset

    def update_movement(self, boxes):
        old_x = self.rect.x
        self.rect.x += int(self.speed * self.direction)

        if self.rect.x >= self.start_x + self.patrol_distance:
            self.rect.x = self.start_x + self.patrol_distance
            self.direction = -1

        if self.rect.x <= self.start_x:
            self.rect.x = self.start_x
            self.direction = 1

        for box in boxes:
            if self.rect.colliderect(box.rect):
                self.rect.x = old_x
                self.direction *= -1
                break

    def update(self, player=None, boxes=None):
        if boxes is None:
            boxes = []

        if self.hurt_cooldown > 0:
            self.hurt_cooldown -= 1

        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1

        if self.state == "attack":
            self.attack_timer -= 1

            if self.attack_timer <= 0:
                self.finish_attack()

        if self.state != "attack":
            self.update_attack_trigger(player)

        if self.state != "attack":
            self.update_movement(boxes)

        if self.is_flying:
            self.update_flying_float()

        self.update_animation()

    def take_damage(self, damage):
        if self.hurt_cooldown > 0:
            return False

        self.health -= damage
        self.hurt_cooldown = ENEMY_HURT_COOLDOWN

        if self.health <= 0:
            return True

        return False

    def get_drop_data(self):
        return {
            "x": self.rect.centerx,
            "y": self.rect.centery,
            "ground_y": self.drop_ground_y,
            "coins": self.coin_reward,
            "heal": self.drop_heal,
            "boss": self.is_boss,
        }


class EnemyManager:
    def __init__(self, level_number=1):
        self.level_number = level_number
        self.enemies = pygame.sprite.Group()
        self.pending_drops = []
        self.boss_defeated = False
        self.create_enemies()

    def create_enemies(self):
        enemy_positions = ENEMY_POSITIONS.get(
            self.level_number,
            []
        )

        for enemy_data in enemy_positions:
            enemy = Enemy(enemy_data)
            self.enemies.add(enemy)

    def update(self, player=None, boxes=None):
        for enemy in self.enemies:
            enemy.update(player, boxes)

    def check_collision(self, player):
        return pygame.sprite.spritecollide(
            player,
            self.enemies,
            False
        )

    def register_defeated_enemy(self, enemy):
        drop = enemy.get_drop_data()
        self.pending_drops.append(drop)

        if drop.get("boss", False):
            self.boss_defeated = True

        enemy.kill()

    def check_tail_attack_collision(self, attack_rect, hit_targets=None):
        if attack_rect is None:
            return 0

        defeated_enemy = 0

        for enemy in list(self.enemies):
            enemy_id = id(enemy)

            if hit_targets is not None and enemy_id in hit_targets:
                continue

            if attack_rect.colliderect(enemy.rect):
                if hit_targets is not None:
                    hit_targets.add(enemy_id)

                defeated = enemy.take_damage(1)

                if defeated:
                    self.register_defeated_enemy(enemy)
                    defeated_enemy += 1

        return defeated_enemy

    def check_projectile_collision(self, projectiles):
        defeated_enemy = 0

        for projectile in list(projectiles):
            for enemy in list(self.enemies):
                if projectile.rect.colliderect(enemy.rect):
                    projectile.kill()

                    defeated = enemy.take_damage(2)

                    if defeated:
                        self.register_defeated_enemy(enemy)
                        defeated_enemy += 1

                    break

        return defeated_enemy

    def pop_drops(self):
        drops = self.pending_drops[:]
        self.pending_drops = []
        return drops

    def is_boss_alive(self):
        for enemy in self.enemies:
            if enemy.is_boss:
                return True

        return False

    def was_boss_defeated(self):
        return self.boss_defeated

    def draw_boss_health_bar(self, screen, camera, boss):
        bar_width = 160
        bar_height = 12

        bar_x = boss.rect.centerx - bar_width // 2
        bar_y = boss.rect.top - 24

        health_ratio = boss.health / boss.max_health
        current_width = int(bar_width * health_ratio)

        bg_rect = pygame.Rect(
            bar_x,
            bar_y,
            bar_width,
            bar_height
        )

        hp_rect = pygame.Rect(
            bar_x,
            bar_y,
            current_width,
            bar_height
        )

        pygame.draw.rect(
            screen,
            (40, 40, 50),
            camera.apply(bg_rect)
        )

        pygame.draw.rect(
            screen,
            (230, 60, 60),
            camera.apply(hp_rect)
        )

        pygame.draw.rect(
            screen,
            (255, 255, 255),
            camera.apply(bg_rect),
            2
        )

    def draw(self, screen, camera):
        for enemy in self.enemies:
            screen.blit(
                enemy.image,
                camera.apply(enemy.rect)
            )

            if enemy.is_boss:
                self.draw_boss_health_bar(screen, camera, enemy)