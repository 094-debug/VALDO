import os
import pygame

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    WHITE,
    MAX_HEALTH,
)


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PANEL_WHITE = (245, 250, 255)
TEXT_DARK = (7, 24, 33)
TEXT_SOFT = (42, 82, 72)

DIALOG_FILL = (248, 248, 248)

UI_MENU_PANEL_FILE = "assets/ui/mana_panel_dark.png"
UI_DIALOG_FRAME_FILE = "assets/ui/dialog_frame.png"


def asset_path(relative_path):
    return os.path.join(BASE_DIR, relative_path)


def load_font(size):
    font_path = asset_path("assets/fonts/at01.ttf")

    if os.path.exists(font_path):
        return pygame.font.Font(font_path, size)

    return pygame.font.SysFont("Arial", size)


def load_image(relative_path):
    path = asset_path(relative_path)

    if not os.path.exists(path):
        print("Asset UI tidak ketemu:", path)
        return None

    return pygame.image.load(path).convert_alpha()


def scale_image(image, size):
    return pygame.transform.scale(image, size)


def replace_center_color(image, new_color, tolerance=90):
    if image is None:
        return None

    fixed_image = image.copy().convert_alpha()

    width = fixed_image.get_width()
    height = fixed_image.get_height()

    center_color = fixed_image.get_at((width // 2, height // 2))
    base_r = center_color.r
    base_g = center_color.g
    base_b = center_color.b

    for y in range(height):
        for x in range(width):
            pixel = fixed_image.get_at((x, y))

            if pixel.a == 0:
                continue

            distance = (
                abs(pixel.r - base_r)
                + abs(pixel.g - base_g)
                + abs(pixel.b - base_b)
            )

            if distance <= tolerance:
                fixed_image.set_at(
                    (x, y),
                    (
                        new_color[0],
                        new_color[1],
                        new_color[2],
                        pixel.a
                    )
                )

    return fixed_image


def load_icon_frame(relative_path, draw_size, frame_index=0):
    image = load_image(relative_path)

    if image is None:
        return None

    width = image.get_width()
    height = image.get_height()

    if width > height:
        frame_size = height
        frame_count = width // frame_size

        if frame_count <= 0:
            return scale_image(image, draw_size)

        if frame_index >= frame_count:
            frame_index = 0

        rect = pygame.Rect(
            frame_index * frame_size,
            0,
            frame_size,
            frame_size
        )

        frame = image.subsurface(rect).copy()
        return scale_image(frame, draw_size)

    if height > width:
        frame_size = width
        frame_count = height // frame_size

        if frame_count <= 0:
            return scale_image(image, draw_size)

        if frame_index >= frame_count:
            frame_index = 0

        rect = pygame.Rect(
            0,
            frame_index * frame_size,
            frame_size,
            frame_size
        )

        frame = image.subsurface(rect).copy()
        return scale_image(frame, draw_size)

    return scale_image(image, draw_size)


def make_fallback_empty_heart(relative_path, draw_size):
    image = load_icon_frame(relative_path, draw_size, 0)

    if image is None:
        return None

    empty = pygame.Surface(draw_size, pygame.SRCALPHA)

    mask = pygame.mask.from_surface(image)
    outline_points = mask.outline()

    if len(outline_points) > 2:
        pygame.draw.lines(
            empty,
            (255, 255, 255, 180),
            True,
            outline_points,
            4
        )

    return empty


def draw_scaled_image(screen, image, x, y, width, height, alpha=255):
    if image is None:
        return False

    panel = pygame.transform.scale(
        image,
        (int(width), int(height))
    )

    if alpha < 255:
        panel.set_alpha(alpha)

    screen.blit(panel, (x, y))
    return True


class AnimatedIcon:
    def __init__(self, relative_path, draw_size=(30, 30), frame_delay=120):
        self.frames = []
        self.frame_index = 0
        self.frame_delay = frame_delay
        self.last_update = pygame.time.get_ticks()

        image = load_image(relative_path)

        if image is None:
            return

        width = image.get_width()
        height = image.get_height()

        if width == height:
            frame = scale_image(image, draw_size)
            self.frames.append(frame)
            return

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
                frame = scale_image(frame, draw_size)
                self.frames.append(frame)

        else:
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
                frame = scale_image(frame, draw_size)
                self.frames.append(frame)

    def update(self):
        if len(self.frames) <= 1:
            return

        now = pygame.time.get_ticks()

        if now - self.last_update >= self.frame_delay:
            self.frame_index += 1

            if self.frame_index >= len(self.frames):
                self.frame_index = 0

            self.last_update = now

    def draw(self, screen, x, y):
        if not self.frames:
            return False

        self.update()
        screen.blit(self.frames[self.frame_index], (x, y))
        return True

    def draw_frame(self, screen, x, y, frame_index):
        if not self.frames:
            return False

        index = frame_index % len(self.frames)
        screen.blit(self.frames[index], (x, y))
        return True


class GameUI:
    def __init__(self):
        self.font = load_font(24)
        self.small_font = load_font(18)
        self.tiny_font = load_font(15)
        self.title_font = load_font(36)
        self.big_title_font = load_font(54)

        self.menu_panel = load_image(UI_MENU_PANEL_FILE)

        raw_dialog_frame = load_image(UI_DIALOG_FRAME_FILE)
        self.dialog_frame = replace_center_color(
            raw_dialog_frame,
            DIALOG_FILL,
            tolerance=90
        )

        self.heart_size = (70, 70)

        self.heart_icon = AnimatedIcon(
            "assets/items/heart/heart.png",
            self.heart_size,
            140
        )

        self.empty_heart_icon = AnimatedIcon(
            "assets/items/heart/heart_empty.png",
            self.heart_size,
            140
        )

        self.coin_icon = AnimatedIcon(
            "assets/items/coin/coin.png",
            (28, 28),
            140
        )

        self.empty_heart = make_fallback_empty_heart(
            "assets/items/heart/heart.png",
            self.heart_size
        )

    def draw_panel(self, screen, x, y, width, height, alpha=210):
        drawn = draw_scaled_image(
            screen,
            self.menu_panel,
            x,
            y,
            width,
            height,
            alpha
        )

        if drawn:
            return

        panel = pygame.Surface((width, height), pygame.SRCALPHA)
        panel.fill((0, 0, 0, alpha))

        pygame.draw.rect(
            panel,
            (255, 255, 255, 80),
            panel.get_rect(),
            2,
            border_radius=8
        )

        screen.blit(panel, (x, y))

    def draw_dialog_frame(self, screen, x, y, width, height, alpha=255):
        width = int(width)
        height = int(height)

        if self.dialog_frame is None:
            panel = pygame.Surface((width, height), pygame.SRCALPHA)
            panel.fill((DIALOG_FILL[0], DIALOG_FILL[1], DIALOG_FILL[2], alpha))
            pygame.draw.rect(panel, TEXT_DARK, panel.get_rect(), 3)
            screen.blit(panel, (x, y))
            return

        source = self.dialog_frame
        source_width = source.get_width()
        source_height = source.get_height()

        if source_width < 3 or source_height < 3:
            draw_scaled_image(
                screen,
                source,
                x,
                y,
                width,
                height,
                alpha
            )
            return

        source_corner = min(
            8,
            max(1, source_width // 3),
            max(1, source_height // 3)
        )

        border = 16

        if width < border * 2:
            border = max(4, width // 4)

        if height < border * 2:
            border = max(4, height // 4)

        center_width = max(1, width - border * 2)
        center_height = max(1, height - border * 2)

        frame = pygame.Surface((width, height), pygame.SRCALPHA)

        pygame.draw.rect(
            frame,
            (DIALOG_FILL[0], DIALOG_FILL[1], DIALOG_FILL[2], 255),
            frame.get_rect()
        )

        src_top_left = pygame.Rect(
            0,
            0,
            source_corner,
            source_corner
        )

        src_top = pygame.Rect(
            source_corner,
            0,
            source_width - source_corner * 2,
            source_corner
        )

        src_top_right = pygame.Rect(
            source_width - source_corner,
            0,
            source_corner,
            source_corner
        )

        src_left = pygame.Rect(
            0,
            source_corner,
            source_corner,
            source_height - source_corner * 2
        )

        src_right = pygame.Rect(
            source_width - source_corner,
            source_corner,
            source_corner,
            source_height - source_corner * 2
        )

        src_bottom_left = pygame.Rect(
            0,
            source_height - source_corner,
            source_corner,
            source_corner
        )

        src_bottom = pygame.Rect(
            source_corner,
            source_height - source_corner,
            source_width - source_corner * 2,
            source_corner
        )

        src_bottom_right = pygame.Rect(
            source_width - source_corner,
            source_height - source_corner,
            source_corner,
            source_corner
        )

        dst_top_left = pygame.Rect(
            0,
            0,
            border,
            border
        )

        dst_top = pygame.Rect(
            border,
            0,
            center_width,
            border
        )

        dst_top_right = pygame.Rect(
            width - border,
            0,
            border,
            border
        )

        dst_left = pygame.Rect(
            0,
            border,
            border,
            center_height
        )

        dst_right = pygame.Rect(
            width - border,
            border,
            border,
            center_height
        )

        dst_bottom_left = pygame.Rect(
            0,
            height - border,
            border,
            border
        )

        dst_bottom = pygame.Rect(
            border,
            height - border,
            center_width,
            border
        )

        dst_bottom_right = pygame.Rect(
            width - border,
            height - border,
            border,
            border
        )

        parts = [
            (src_top_left, dst_top_left),
            (src_top, dst_top),
            (src_top_right, dst_top_right),
            (src_left, dst_left),
            (src_right, dst_right),
            (src_bottom_left, dst_bottom_left),
            (src_bottom, dst_bottom),
            (src_bottom_right, dst_bottom_right),
        ]

        for src_rect, dst_rect in parts:
            if src_rect.width <= 0 or src_rect.height <= 0:
                continue

            if dst_rect.width <= 0 or dst_rect.height <= 0:
                continue

            piece = source.subsurface(src_rect).copy()
            piece = pygame.transform.scale(
                piece,
                (
                    max(1, int(dst_rect.width)),
                    max(1, int(dst_rect.height))
                )
            )

            frame.blit(piece, dst_rect.topleft)

        if alpha < 255:
            frame.set_alpha(alpha)

        screen.blit(frame, (x, y))

    def draw_text(self, screen, text, x, y, font=None, color=WHITE):
        if font is None:
            font = self.font

        text_surface = font.render(str(text), True, color)
        screen.blit(text_surface, (x, y))

    def draw_centered_text(self, screen, text, y, font=None, color=WHITE):
        if font is None:
            font = self.font

        text_surface = font.render(str(text), True, color)

        screen.blit(
            text_surface,
            (
                SCREEN_WIDTH // 2 - text_surface.get_width() // 2,
                y
            )
        )

    def draw_wrapped_line(
        self,
        screen,
        text,
        x,
        y,
        max_width,
        font,
        color
    ):
        words = str(text).split(" ")
        line = ""
        line_y = y
        line_height = font.get_height() + 7

        for word in words:
            test_line = word if line == "" else line + " " + word
            test_surface = font.render(test_line, True, color)

            if test_surface.get_width() <= max_width:
                line = test_line
            else:
                if line:
                    line_surface = font.render(line, True, color)
                    screen.blit(line_surface, (x, line_y))
                    line_y += line_height

                line = word

        if line:
            line_surface = font.render(line, True, color)
            screen.blit(line_surface, (x, line_y))
            line_y += line_height

        return line_y

    def draw_hearts(self, screen, x, y, health):
        self.heart_icon.update()
        shared_frame = self.heart_icon.frame_index

        for i in range(MAX_HEALTH):
            heart_x = x + i * 56

            if i < health:
                drawn = self.heart_icon.draw_frame(
                    screen,
                    heart_x,
                    y,
                    shared_frame
                )

                if not drawn:
                    pygame.draw.circle(
                        screen,
                        (255, 80, 130),
                        (heart_x + 15, y + 15),
                        13
                    )
            else:
                drawn = self.empty_heart_icon.draw_frame(
                    screen,
                    heart_x,
                    y,
                    shared_frame
                )

                if not drawn:
                    if self.empty_heart:
                        screen.blit(self.empty_heart, (heart_x, y))
                    else:
                        pygame.draw.circle(
                            screen,
                            (255, 255, 255),
                            (heart_x + 15, y + 15),
                            13,
                            3
                        )

    def draw_coin(self, screen, x, y, score):
        drawn = self.coin_icon.draw(screen, x, y)

        if drawn:
            self.draw_text(
                screen,
                f"x {score}",
                x + 36,
                y + 2,
                self.font,
                PANEL_WHITE
            )
        else:
            self.draw_text(
                screen,
                f"Coin: {score}",
                x,
                y,
                self.font,
                PANEL_WHITE
            )

    def draw_hud(
        self,
        screen,
        level_number,
        level_name,
        active_name,
        health,
        score,
    ):
        self.draw_panel(screen, 15, 15, 330, 165, alpha=235)

        self.draw_text(
            screen,
            f"LEVEL {level_number}: {level_name}",
            50,
            40,
            self.font,
            PANEL_WHITE
        )

        self.draw_text(
            screen,
            f"Active: {active_name}",
            50,
            62,
            self.small_font,
            PANEL_WHITE
        )

        self.draw_hearts(screen, 27, 45, health)
        self.draw_coin(screen, 45, 125, score)

    def draw_center_message(self, screen, message, sub_message=None):
        width = 560
        height = 150

        x = SCREEN_WIDTH // 2 - width // 2
        y = 70

        self.draw_panel(screen, x, y, width, height, alpha=230)

        self.draw_centered_text(
            screen,
            message,
            y + 34,
            self.title_font,
            PANEL_WHITE
        )

        if sub_message:
            self.draw_centered_text(
                screen,
                sub_message,
                y + 92,
                self.small_font,
                PANEL_WHITE
            )

    def draw_interaction_prompt(self, screen, text, center_x, y):
        text_surface = self.small_font.render(text, True, TEXT_DARK)

        width = text_surface.get_width() + 54
        height = 52
        x = center_x - width // 2

        self.draw_dialog_frame(
            screen,
            x,
            y,
            width,
            height,
            alpha=220
        )

        screen.blit(
            text_surface,
            (
                center_x - text_surface.get_width() // 2,
                y + 16
            )
        )

    def draw_overlay(self, screen, alpha=105):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, alpha))
        screen.blit(overlay, (0, 0))

    def draw_story_dialog(self, screen, title, lines, hint):
        self.draw_overlay(screen, alpha=95)

        width = 820
        height = 225

        x = SCREEN_WIDTH // 2 - width // 2
        y = SCREEN_HEIGHT - height - 45

        self.draw_dialog_frame(
            screen,
            x,
            y,
            width,
            height,
            alpha=255
        )

        title_surface = self.font.render(title, True, TEXT_DARK)

        screen.blit(
            title_surface,
            (
                SCREEN_WIDTH // 2 - title_surface.get_width() // 2,
                y + 30
            )
        )

        text_x = x + 58
        line_y = y + 78
        max_text_width = width - 116

        for line in lines:
            line_y = self.draw_wrapped_line(
                screen,
                line,
                text_x,
                line_y,
                max_text_width,
                self.small_font,
                TEXT_DARK
            )
            line_y += 6

        hint_surface = self.tiny_font.render(hint, True, TEXT_SOFT)

        screen.blit(
            hint_surface,
            (
                SCREEN_WIDTH // 2 - hint_surface.get_width() // 2,
                y + height - 43
            )
        )

    def draw_opening_story(self, screen, lines):
        self.draw_overlay(screen, alpha=115)

        width = 820
        height = 310

        x = SCREEN_WIDTH // 2 - width // 2
        y = SCREEN_HEIGHT // 2 - height // 2

        self.draw_dialog_frame(
            screen,
            x,
            y,
            width,
            height,
            alpha=255
        )

        title_surface = self.title_font.render(
            "RENO ADVENTURE",
            True,
            TEXT_DARK
        )

        subtitle_surface = self.small_font.render(
            "Opening Story",
            True,
            TEXT_SOFT
        )

        screen.blit(
            title_surface,
            (
                SCREEN_WIDTH // 2 - title_surface.get_width() // 2,
                y + 34
            )
        )

        screen.blit(
            subtitle_surface,
            (
                SCREEN_WIDTH // 2 - subtitle_surface.get_width() // 2,
                y + 80
            )
        )

        text_x = x + 65
        line_y = y + 122
        max_text_width = width - 130

        for line in lines:
            line_y = self.draw_wrapped_line(
                screen,
                line,
                text_x,
                line_y,
                max_text_width,
                self.small_font,
                TEXT_DARK
            )
            line_y += 8

        self.draw_centered_text(
            screen,
            "Press ENTER / E to continue",
            y + height - 48,
            self.tiny_font,
            TEXT_SOFT
        )

    def draw_campfire_dialog(self, screen, lines, level_number):
        self.draw_story_dialog(
            screen,
            f"Campfire Note - Level {level_number}",
            lines,
            "Press E / ENTER to continue"
        )

    def draw_menu(self, screen):
        panel_width = 760
        panel_height = 470

        panel_x = SCREEN_WIDTH // 2 - panel_width // 2
        panel_y = 85

        self.draw_panel(
            screen,
            panel_x,
            panel_y,
            panel_width,
            panel_height,
            alpha=245
        )

        self.draw_centered_text(
            screen,
            "RENO ADVENTURE",
            panel_y + 68,
            self.big_title_font,
            PANEL_WHITE
        )

        self.draw_centered_text(
            screen,
            "Reno and Percy Monster Hunt",
            panel_y + 132,
            self.font,
            PANEL_WHITE
        )

        self.draw_centered_text(
            screen,
            "START",
            panel_y + 205,
            self.font,
            PANEL_WHITE
        )

        self.draw_centered_text(
            screen,
            "EXIT",
            panel_y + 250,
            self.font,
            PANEL_WHITE
        )

        self.draw_centered_text(
            screen,
            "Controls",
            panel_y + 325,
            self.font,
            PANEL_WHITE
        )

        self.draw_centered_text(
            screen,
            "Move: A / D or Arrow     Jump: SPACE / W ",
            panel_y + 370,
            self.small_font,
            PANEL_WHITE
        )

        self.draw_centered_text(
            screen,
            "Switch: Q     Action: E     Fireball: R",
            panel_y + 402,
            self.small_font,
            PANEL_WHITE
        )

    def draw_game_over(self, screen):
        self.draw_center_message(
            screen,
            "GAME OVER",
            "Press R to Restart Level"
        )

        self.draw_centered_text(
            screen,
            "Press ESC to Exit",
            230,
            self.small_font,
            PANEL_WHITE
        )

    def draw_finished(self, screen):
        self.draw_center_message(
            screen,
            "YOU WIN!",
            "Press ENTER to Back to Menu"
        )

        self.draw_centered_text(
            screen,
            "Press ESC to Exit",
            230,
            self.small_font,
            PANEL_WHITE
        )