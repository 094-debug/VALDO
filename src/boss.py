# src/boss.py

import pygame

from settings import (
    BOSS_COLOR,
    BOSS_WIDTH,
    BOSS_HEIGHT,
    BOSS_HEALTH,
    BOSS_SPEED,
    BOSS_PATROL_DISTANCE,
    BOSS_HURT_COOLDOWN,
)


class Boss(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface((BOSS_WIDTH, BOSS_HEIGHT))
        self.image.fill(BOSS_COLOR)

        self.rect = self.image.get_rect(topleft=(x, y))

        self.health = BOSS_HEALTH
        self.max_health = BOSS_HEALTH

        self.start_x = x
        self.direction = 1
        self.speed = BOSS_SPEED
        self.patrol_distance = BOSS_PATROL_DISTANCE

        self.hurt_cooldown = 0

    def update(self):
        if self.hurt_cooldown > 0:
            self.hurt_cooldown -= 1

        self.rect.x += self.speed * self.direction

        if self.rect.x >= self.start_x + self.patrol_distance:
            self.rect.x = self.start_x + self.patrol_distance
            self.direction = -1

        if self.rect.x <= self.start_x:
            self.rect.x = self.start_x
            self.direction = 1

    def take_damage(self, damage):
        if self.hurt_cooldown == 0:
            self.health -= damage
            self.hurt_cooldown = BOSS_HURT_COOLDOWN

            if self.health <= 0:
                self.kill()
                return True

        return False


class BossManager:
    def __init__(self, level_number):
        self.boss_group = pygame.sprite.Group()
        self.boss_defeated = False

        self.create_boss(level_number)

    def create_boss(self, level_number):
        # Boss hanya muncul di level 2
        if level_number == 5:
            boss = Boss(2450, 510)
            self.boss_group.add(boss)

    def update(self):
        self.boss_group.update()

    def is_boss_alive(self):
        return len(self.boss_group) > 0

    def check_player_collision(self, player):
        return pygame.sprite.spritecollide(player, self.boss_group, False)

    def check_tail_attack_collision(self, attack_rect):
        if attack_rect is None:
            return 0

        defeated_count = 0

        for boss in self.boss_group:
            if attack_rect.colliderect(boss.rect):
                defeated = boss.take_damage(1)

                if defeated:
                    defeated_count += 1

        return defeated_count

    def check_projectile_collision(self, projectiles):
        defeated_count = 0

        for projectile in projectiles:
            for boss in self.boss_group:
                if projectile.rect.colliderect(boss.rect):
                    projectile.kill()

                    defeated = boss.take_damage(2)

                    if defeated:
                        defeated_count += 1

                    break

        return defeated_count

    def draw(self, screen, camera, font):
        for boss in self.boss_group:
            screen.blit(
                boss.image,
                camera.apply(boss.rect)
            )

            # Health bar background
            bar_x = boss.rect.x
            bar_y = boss.rect.y - 15
            bar_width = boss.rect.width
            bar_height = 8

            health_ratio = boss.health / boss.max_health
            current_bar_width = int(bar_width * health_ratio)

            bg_rect = pygame.Rect(bar_x, bar_y, bar_width, bar_height)
            hp_rect = pygame.Rect(bar_x, bar_y, current_bar_width, bar_height)

            pygame.draw.rect(
                screen,
                (80, 80, 80),
                camera.apply(bg_rect)
            )

            pygame.draw.rect(
                screen,
                (255, 60, 60),
                camera.apply(hp_rect)
            )