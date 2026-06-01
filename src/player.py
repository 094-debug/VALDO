import os
import pygame

from settings import (
    PLAYER_WIDTH,
    PLAYER_HEIGHT,
    PLAYER_DRAW_WIDTH,
    PLAYER_DRAW_HEIGHT,
    PLAYER_SPEED,
    FOLLOW_DISTANCE,
    MAX_FOLLOW_DISTANCE,
    GRAVITY,
    JUMP_POWER,
    RENO_COLOR,
    PERCY_COLOR,
    MAX_HEALTH,
    INVINCIBLE_TIME,
    LEVEL_WIDTH,
    TAIL_ATTACK_WIDTH,
    TAIL_ATTACK_HEIGHT,
    TAIL_ATTACK_DURATION,
    TAIL_ATTACK_COOLDOWN,
    PROJECTILE_WIDTH,
    PROJECTILE_HEIGHT,
    PROJECTILE_SPEED,
    PROJECTILE_RANGE,
    PROJECTILE_COLOR,
    FIREBALL_COOLDOWN,
    KNOCKBACK_X,
    KNOCKBACK_Y,
)


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAYER_ASSET_DIR = os.path.join(BASE_DIR, "assets", "sprites", "player")

PLAYER_FRAME_WIDTH = 32
PLAYER_FRAME_HEIGHT = 32
ANIMATION_SPEED = 6
PROJECTILE_ANIMATION_SPEED = 5
FIREBALL_CAST_DURATION = 28
FIREBALL_SPAWN_DELAY = 25
DEBUG_ATTACK_HITBOX = False


def load_sprite_sheet(path, frame_width, frame_height, scale_size):
    frames = []

    if not os.path.exists(path):
        print("File sprite tidak ketemu:", path)
        return frames

    sheet = pygame.image.load(path).convert_alpha()
    sheet_width = sheet.get_width()

    for x in range(0, sheet_width, frame_width):
        frame_rect = pygame.Rect(x, 0, frame_width, frame_height)
        frame = sheet.subsurface(frame_rect).copy()
        frame = pygame.transform.scale(frame, scale_size)
        frames.append(frame)

    return frames


def load_projectile_frames(path, scale_size):
    frames = []

    if not os.path.exists(path):
        print("File fireball tidak ketemu:", path)
        return frames

    sheet = pygame.image.load(path).convert_alpha()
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
            frame = pygame.transform.scale(frame, scale_size)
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
            frame = pygame.transform.scale(frame, scale_size)
            frames.append(frame)

    else:
        frame = pygame.transform.scale(sheet, scale_size)
        frames.append(frame)

    return frames


def create_fallback_frame(color):
    image = pygame.Surface(
        (PLAYER_DRAW_WIDTH, PLAYER_DRAW_HEIGHT),
        pygame.SRCALPHA
    )
    image.fill(color)
    return image


class Character(pygame.sprite.Sprite):
    def __init__(self, name, x, y, color):
        super().__init__()

        self.name = name
        self.color = color

        self.speed = PLAYER_SPEED
        self.velocity_y = 0
        self.on_ground = False
        self.facing = 1

        self.state = "idle"
        self.frame_index = 0
        self.animation_timer = 0
        self.animation_loop = True

        self.animations = self.load_animations()
        self.image = self.get_current_image()
        self.rect = pygame.Rect(x, y, PLAYER_WIDTH, PLAYER_HEIGHT)

    def load_animations(self):
        if self.name == "Reno":
            folder = os.path.join(PLAYER_ASSET_DIR, "Reno")

            animation_files = {
                "idle": ["idle_sheet.png"],
                "walk": ["walk_sheet.png"],
                "run": ["run_sheet.png", "walk_sheet.png"],
                "jump": ["jump_sheet.png"],
                "fall": ["fall_sheet.png"],
                "hurt": ["hurt_sheet.png"],
                "sleep": ["sleep_sheet.png"],
                "victory": ["victory_sheet.png"],
            }

        else:
            folder = os.path.join(PLAYER_ASSET_DIR, "percy")

            animation_files = {
                "idle": ["idle_sheet.png"],
                "run": ["run_sheet.png"],
                "jump": ["jump_sheet.png"],
                "fall": ["fall_sheet.png"],
                "land": ["land_sheet.png"],
                "hurt": ["hurt_sheet.png"],
                "tail_attack": ["tail_attack_sheet.png"],
                "fireball_cast": ["fireball_cast_sheet.png"],
                "aerial_fireball": ["aerial_fireball_sheet.png"],
            }

        animations = {}

        for state, file_names in animation_files.items():
            frames = []

            for file_name in file_names:
                path = os.path.join(folder, file_name)

                frames = load_sprite_sheet(
                    path,
                    PLAYER_FRAME_WIDTH,
                    PLAYER_FRAME_HEIGHT,
                    (PLAYER_DRAW_WIDTH, PLAYER_DRAW_HEIGHT)
                )

                if frames:
                    break

            if not frames:
                frames = [create_fallback_frame(self.color)]

            animations[state] = frames

        return animations

    def set_state(self, new_state, reset=False, loop=True):
        if new_state not in self.animations:
            new_state = "idle"

        if self.state != new_state or reset:
            self.state = new_state
            self.frame_index = 0
            self.animation_timer = 0
            self.animation_loop = loop

    def update_animation(self, dx):
        if not self.on_ground:
            if self.velocity_y < 0:
                self.set_state("jump")
            else:
                self.set_state("fall")

        elif dx != 0:
            self.set_state("run")

        else:
            self.set_state("idle")

        self.update_animation_frame()

    def update_animation_frame(self):
        self.animation_timer += 1

        if self.animation_timer >= ANIMATION_SPEED:
            self.animation_timer = 0
            self.frame_index += 1

            frame_count = len(self.animations[self.state])

            if self.frame_index >= frame_count:
                if self.animation_loop:
                    self.frame_index = 0
                else:
                    self.frame_index = frame_count - 1

        self.image = self.get_current_image()

    def play_special_animation(self, state, loop=True):
        self.set_state(state, reset=True, loop=loop)
        self.velocity_y = 0

    def get_current_image(self, override_state=None):
        state = override_state if override_state else self.state

        if state not in self.animations:
            state = "idle"

        frames = self.animations[state]

        if not frames:
            return create_fallback_frame(self.color)

        index = int(self.frame_index) % len(frames)
        image = frames[index]

        if self.facing == -1:
            image = pygame.transform.flip(image, True, False)

        return image

    def get_draw_rect(self, image):
        return image.get_rect(midbottom=self.rect.midbottom)

    def move_controlled(self):
        keys = pygame.key.get_pressed()
        dx = 0

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx = -self.speed
            self.facing = -1

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx = self.speed
            self.facing = 1

        return dx

    def jump(self):
        if self.on_ground:
            self.velocity_y = JUMP_POWER
            self.on_ground = False

    def move_with_collision(
        self,
        dx,
        platforms,
        boxes=None,
        can_push=False,
        update_animation_state=True
    ):
        if boxes is None:
            boxes = []

        self.rect.x += dx

        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if dx > 0:
                    self.rect.right = platform.rect.left
                elif dx < 0:
                    self.rect.left = platform.rect.right

        for box in boxes:
            if self.rect.colliderect(box.rect):
                if can_push and dx != 0:
                    pushed = box.push(dx, platforms, boxes)

                    if not pushed:
                        if dx > 0:
                            self.rect.right = box.rect.left
                        elif dx < 0:
                            self.rect.left = box.rect.right
                else:
                    if dx > 0:
                        self.rect.right = box.rect.left
                    elif dx < 0:
                        self.rect.left = box.rect.right

        if self.rect.left < 0:
            self.rect.left = 0

        if self.rect.right > LEVEL_WIDTH:
            self.rect.right = LEVEL_WIDTH

        self.velocity_y += GRAVITY
        self.rect.y += self.velocity_y

        self.on_ground = False

        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_y > 0:
                    self.rect.bottom = platform.rect.top
                    self.velocity_y = 0
                    self.on_ground = True

                elif self.velocity_y < 0:
                    self.rect.top = platform.rect.bottom
                    self.velocity_y = 0

        for box in boxes:
            if self.rect.colliderect(box.rect):
                if self.velocity_y > 0:
                    self.rect.bottom = box.rect.top
                    self.velocity_y = 0
                    self.on_ground = True

                elif self.velocity_y < 0:
                    self.rect.top = box.rect.bottom
                    self.velocity_y = 0

        if update_animation_state:
            self.update_animation(dx)

    def get_follow_dx(self, target):
        distance_x = target.rect.x - self.rect.x

        if abs(distance_x) > MAX_FOLLOW_DISTANCE:
            if distance_x > 0:
                self.rect.x = target.rect.x - FOLLOW_DISTANCE
            else:
                self.rect.x = target.rect.x + FOLLOW_DISTANCE

            self.facing = target.facing
            return 0

        if self.rect.x < target.rect.x - FOLLOW_DISTANCE:
            self.facing = 1
            return self.speed

        if self.rect.x > target.rect.x + FOLLOW_DISTANCE:
            self.facing = -1
            return -self.speed

        self.facing = target.facing
        return 0

    def auto_jump_if_needed(self, target):
        if target.rect.y < self.rect.y - 40 and self.on_ground:
            self.velocity_y = JUMP_POWER
            self.on_ground = False


class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, direction):
        super().__init__()

        self.frames = self.load_projectile_frames()
        self.frame_index = 0
        self.animation_timer = 0

        if self.frames:
            self.image = self.frames[self.frame_index]
        else:
            self.image = pygame.Surface(
                (PROJECTILE_WIDTH, PROJECTILE_HEIGHT),
                pygame.SRCALPHA
            )
            self.image.fill(PROJECTILE_COLOR)

        self.rect = self.image.get_rect(center=(x, y))
        self.direction = direction
        self.start_x = x

    def load_projectile_frames(self):
        path = os.path.join(
            PLAYER_ASSET_DIR,
            "percy",
            "fireball_projectile.png"
        )

        return load_projectile_frames(
            path,
            (PROJECTILE_WIDTH, PROJECTILE_HEIGHT)
        )

    def update_animation(self):
        if len(self.frames) <= 1:
            return

        self.animation_timer += 1

        if self.animation_timer >= PROJECTILE_ANIMATION_SPEED:
            self.animation_timer = 0
            self.frame_index += 1

            if self.frame_index >= len(self.frames):
                self.frame_index = 0

            self.image = self.frames[self.frame_index]

    def update(self, boxes=None):
        if boxes is None:
            boxes = []

        self.update_animation()

        self.rect.x += PROJECTILE_SPEED * self.direction
        distance = abs(self.rect.centerx - self.start_x)

        if distance >= PROJECTILE_RANGE:
            self.kill()
            return

        for box in boxes:
            if self.rect.colliderect(box.rect):
                self.kill()
                return


class PlayerParty:
    def __init__(self):
        self.start_x = 100
        self.start_y = 545

        self.reno = Character("Reno", self.start_x, self.start_y, RENO_COLOR)
        self.percy = Character("Percy", self.start_x - 70, self.start_y, PERCY_COLOR)

        self.active_character = self.reno
        self.partner_character = self.percy

        self.respawn_x = self.start_x
        self.respawn_y = self.start_y
        self.checkpoint_active = False

        self.health = MAX_HEALTH
        self.invincible_timer = 0

        self.is_tail_attacking = False
        self.tail_attack_timer = 0
        self.tail_attack_cooldown = 0
        self.tail_hit_targets = set()

        self.is_fireball_casting = False
        self.fireball_cast_timer = 0
        self.pending_fireball = False
        self.fireball_spawn_timer = 0

        self.projectiles = pygame.sprite.Group()
        self.fireball_cooldown = 0

        self.special_mode = None
        self.intro_target_x = self.start_x
        self.intro_speed = 2

    def start_intro(self):
        self.special_mode = "intro"

        self.active_character = self.reno
        self.partner_character = self.percy

        self.reno.rect.topleft = (-120, self.start_y)
        self.percy.rect.topleft = (-190, self.start_y)

        self.reno.facing = 1
        self.percy.facing = 1

        self.reno.velocity_y = 0
        self.percy.velocity_y = 0

        self.reno.on_ground = True
        self.percy.on_ground = True

        self.reno.set_state("run", reset=True, loop=True)
        self.percy.set_state("run", reset=True, loop=True)

    def update_intro(self):
        if self.special_mode != "intro":
            return True

        self.reno.rect.x += self.intro_speed
        self.percy.rect.x += self.intro_speed

        self.reno.set_state("run", loop=True)
        self.percy.set_state("run", loop=True)

        self.reno.update_animation_frame()
        self.percy.update_animation_frame()

        if self.reno.rect.x >= self.intro_target_x:
            self.reno.rect.x = self.intro_target_x
            self.percy.rect.x = self.intro_target_x - 70

            self.reno.set_state("idle", reset=True, loop=True)
            self.percy.set_state("idle", reset=True, loop=True)

            self.special_mode = None
            return True

        return False

    def switch_character(self):
        if self.special_mode:
            return

        if self.active_character == self.reno:
            self.active_character = self.percy
            self.partner_character = self.reno
        else:
            self.active_character = self.reno
            self.partner_character = self.percy

    def jump(self):
        if self.special_mode:
            return

        self.active_character.jump()

    def action(self):
        if self.special_mode:
            return

        if self.active_character.name == "Percy":
            self.tail_attack()
        else:
            self.reno_action()

    def reno_action(self):
        return

    def tail_attack(self):
        if self.active_character.name == "Percy" and self.tail_attack_cooldown == 0:
            self.is_tail_attacking = True
            self.tail_attack_timer = max(TAIL_ATTACK_DURATION, 28)
            self.tail_attack_cooldown = TAIL_ATTACK_COOLDOWN
            self.tail_hit_targets = set()
            self.active_character.set_state("tail_attack", reset=True, loop=False)

    def spawn_fireball(self):
        character = self.active_character

        if character.facing == 1:
            x = character.rect.centerx + 30
        else:
            x = character.rect.centerx - 30

        y = character.rect.centery + 4

        fireball = Projectile(x, y, character.facing)
        self.projectiles.add(fireball)

    def shoot_fireball(self):
        if self.special_mode:
            return

        if self.active_character.name == "Percy" and self.fireball_cooldown == 0:
            character = self.active_character

            self.is_fireball_casting = True
            self.fireball_cast_timer = FIREBALL_CAST_DURATION

            self.pending_fireball = True
            self.fireball_spawn_timer = FIREBALL_SPAWN_DELAY

            character.velocity_y = 0
            character.set_state("fireball_cast", reset=True, loop=False)

            self.fireball_cooldown = FIREBALL_COOLDOWN

    def get_tail_attack_rect(self):
        if not self.is_tail_attacking:
            return None

        character = self.active_character

        if character.facing == 1:
            attack_x = character.rect.right
        else:
            attack_x = character.rect.left - TAIL_ATTACK_WIDTH

        attack_y = character.rect.centery - TAIL_ATTACK_HEIGHT // 2

        return pygame.Rect(
            attack_x,
            attack_y,
            TAIL_ATTACK_WIDTH,
            TAIL_ATTACK_HEIGHT
        )

    def take_damage(self):
        if self.invincible_timer == 0:
            self.health -= 1
            self.invincible_timer = INVINCIBLE_TIME

            if self.health > 0:
                self.active_character.set_state("hurt", reset=True, loop=False)

            return True

        return False

    def knockback(self, enemy):
        character = self.active_character

        if character.rect.centerx > enemy.rect.centerx:
            character.rect.x += KNOCKBACK_X
        else:
            character.rect.x -= KNOCKBACK_X

        character.velocity_y = KNOCKBACK_Y
        character.on_ground = False

    def set_respawn_position(self, x, y, checkpoint_active=True):
        self.respawn_x = x
        self.respawn_y = y
        self.checkpoint_active = checkpoint_active

    def reset_position(self):
        self.reno.rect.topleft = (self.respawn_x, self.respawn_y)
        self.percy.rect.topleft = (self.respawn_x - 70, self.respawn_y)

        self.reno.velocity_y = 0
        self.percy.velocity_y = 0

    def respawn_after_death(self):
        if self.checkpoint_active:
            self.health = MAX_HEALTH
            self.invincible_timer = INVINCIBLE_TIME
            self.projectiles.empty()
            self.reset_position()
            return True

        return False

    def reset_game_state(self):
        self.health = MAX_HEALTH
        self.invincible_timer = 0
        self.projectiles.empty()

        self.is_tail_attacking = False
        self.tail_attack_timer = 0
        self.tail_attack_cooldown = 0
        self.tail_hit_targets = set()

        self.is_fireball_casting = False
        self.fireball_cast_timer = 0
        self.pending_fireball = False
        self.fireball_spawn_timer = 0
        self.fireball_cooldown = 0

        self.special_mode = None

        self.set_respawn_position(self.start_x, self.start_y, False)
        self.reset_position()

    def play_sleep(self):
        self.special_mode = "sleep"

        self.active_character = self.reno
        self.partner_character = self.percy

        self.reno.velocity_y = 0
        self.percy.velocity_y = 0

        self.reno.play_special_animation("sleep", loop=False)
        self.percy.set_state("idle", reset=True, loop=True)

        self.projectiles.empty()

    def play_victory(self):
        self.special_mode = "victory"

        self.active_character = self.reno
        self.partner_character = self.percy

        self.reno.velocity_y = 0
        self.percy.velocity_y = 0

        self.reno.play_special_animation("victory", loop=True)
        self.percy.set_state("idle", reset=True, loop=True)

        self.projectiles.empty()

    def update_special_animation(self):
        if self.special_mode == "sleep":
            self.reno.update_animation_frame()
            self.percy.update_animation_frame()

        elif self.special_mode == "victory":
            self.reno.update_animation_frame()
            self.percy.update_animation_frame()

    def update(self, platforms, boxes=None):
        if boxes is None:
            boxes = []

        if self.special_mode:
            self.update_special_animation()
            return

        if self.invincible_timer > 0:
            self.invincible_timer -= 1

        if self.tail_attack_cooldown > 0:
            self.tail_attack_cooldown -= 1

        if self.fireball_cooldown > 0:
            self.fireball_cooldown -= 1

        if self.is_tail_attacking:
            self.tail_attack_timer -= 1

            if self.tail_attack_timer <= 0:
                self.is_tail_attacking = False
                self.tail_hit_targets = set()

        if self.is_fireball_casting:
            self.fireball_cast_timer -= 1

            if self.pending_fireball:
                self.fireball_spawn_timer -= 1

                if self.fireball_spawn_timer <= 0:
                    self.spawn_fireball()
                    self.pending_fireball = False

            if self.fireball_cast_timer <= 0:
                self.is_fireball_casting = False
                self.pending_fireball = False

        active_dx = self.active_character.move_controlled()

        is_percy_action = (
            self.active_character.name == "Percy"
            and (
                self.is_tail_attacking
                or self.is_fireball_casting
            )
        )

        self.active_character.move_with_collision(
            active_dx,
            platforms,
            boxes,
            False,
            not is_percy_action
        )

        if self.is_tail_attacking and self.active_character.name == "Percy":
            self.active_character.set_state("tail_attack", loop=False)
            self.active_character.update_animation_frame()

        if self.is_fireball_casting and self.active_character.name == "Percy":
            self.active_character.velocity_y = 0
            self.active_character.set_state("fireball_cast", loop=False)
            self.active_character.update_animation_frame()

        partner_dx = self.partner_character.get_follow_dx(self.active_character)
        self.partner_character.auto_jump_if_needed(self.active_character)

        self.partner_character.move_with_collision(
            partner_dx,
            platforms,
            boxes,
            False
        )

        self.projectiles.update(boxes)

    def draw(self, screen, camera):
        partner_image = self.partner_character.get_current_image()
        partner_draw_rect = self.partner_character.get_draw_rect(partner_image)

        screen.blit(
            partner_image,
            camera.apply(partner_draw_rect)
        )

        active_image = self.active_character.get_current_image()
        active_draw_rect = self.active_character.get_draw_rect(active_image)

        screen.blit(
            active_image,
            camera.apply(active_draw_rect)
        )

        if DEBUG_ATTACK_HITBOX:
            tail_rect = self.get_tail_attack_rect()

            if tail_rect:
                pygame.draw.rect(
                    screen,
                    (255, 255, 0),
                    camera.apply(tail_rect),
                    2
                )

        for projectile in self.projectiles:
            screen.blit(
                projectile.image,
                camera.apply(projectile.rect)
            )