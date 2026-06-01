import os
import pygame

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    FPS,
    GAME_TITLE,
    SKY_BLUE,
    DEATH_Y,
    MAX_HEALTH,
)

from src.player import PlayerParty
from src.level import Level
from src.camera import Camera
from src.item import ItemManager
from src.enemy import EnemyManager
from src.checkpoint import CheckpointManager
from src.ui import GameUI


pygame.init()

# ================= MUSIC SETUP =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUSIC_VOLUME = 5
music_on = True
music_loaded = False

try:
    pygame.mixer.init()
except pygame.error as error:
    print("Mixer tidak bisa dijalankan:", error)


def play_background_music():
    global music_loaded

    music_files = [
        os.path.join(BASE_DIR, "assets", "sounds", "bgm.ogg"),
        os.path.join(BASE_DIR, "assets", "sounds", "bgm.wav"),
        os.path.join(BASE_DIR, "assets", "sounds", "bgm.mp3"),
    ]

    for music_file in music_files:
        if os.path.exists(music_file):
            try:
                pygame.mixer.music.load(music_file)
                pygame.mixer.music.set_volume(MUSIC_VOLUME)
                pygame.mixer.music.play(-1)
                music_loaded = True
                print("Music loaded:", music_file)
                return
            except pygame.error as error:
                print("Gagal load music:", error)

    print("File music tidak ditemukan di assets/sounds/")


def toggle_music():
    global music_on

    if not music_loaded:
        return

    music_on = not music_on

    if music_on:
        pygame.mixer.music.unpause()
        show_message("Music: ON")
    else:
        pygame.mixer.music.pause()
        show_message("Music: OFF")


screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(GAME_TITLE)

clock = pygame.time.Clock()
ui = GameUI()

START_LEVEL = 1
current_level = START_LEVEL
MAX_LEVEL = 4

FADE_SPEED = 12
FOOD_PRICE = 5
FOOD_HEAL = 1
MESSAGE_TIME = 90

fade_alpha = 0
interaction_message = ""
interaction_message_timer = 0

party = PlayerParty()
level = Level(current_level)
camera = Camera()

item_manager = ItemManager(current_level)
enemy_manager = EnemyManager(current_level)
checkpoint_manager = CheckpointManager(current_level)

score = 0
game_state = "menu"
running = True

current_dialog = []
current_dialog_title = ""
ending_started = False


OPENING_STORY = [
    "Monster mulai mengganggu jalur perjalanan di beberapa wilayah.",
    "Grassland, Tropics, Autumn Forest, dan Winter World menjadi tidak aman.",
    "Reno pergi bersama Percy untuk membasmi monster-monster itu.",
    "Petualangan mereka dimulai dari Grassland.",
]


CAMPFIRE_DIALOGS = {
    1: [
        "Catatan: Monster terlihat bergerak menuju wilayah Tropics.",
        "Catatan: Bersihkan jalur ini sebelum melanjutkan perjalanan.",
    ],
    2: [
        "Catatan: Beberapa monster melewati dermaga menuju Autumn Forest.",
        "Catatan: Ikuti jejak mereka untuk menemukan sumber gangguan.",
    ],
    3: [
        "Catatan: Monster yang lebih kuat terlihat menuju Winter World.",
        "Catatan: Siapkan diri sebelum masuk ke wilayah terakhir.",
    ],
    4: [
        "Catatan: Boss monster berada tidak jauh dari sini.",
        "Catatan: Gunakan coin untuk membeli food sebelum bertarung.",
    ],
}


ENDING_DIALOGS = [
    "Boss monster berhasil dikalahkan.",
    "Monster yang mengganggu wilayah mulai menghilang.",
    "Reno dan Percy berhasil membuat jalur perjalanan aman kembali.",
]


PERCY_MESSAGES = {
    "checkpoint": "Percy can't read the sign.",
    "campfire": "Percy sniffs the note, but can't read it.",
    "vending": "Percy is too small to use this machine.",
}


def is_reno_active():
    return party.active_character.name == "Reno"


def show_message(message):
    global interaction_message
    global interaction_message_timer

    interaction_message = message
    interaction_message_timer = MESSAGE_TIME


def clear_message():
    global interaction_message
    global interaction_message_timer

    interaction_message = ""
    interaction_message_timer = 0


def set_dialog(title, lines):
    global current_dialog
    global current_dialog_title

    current_dialog_title = title
    current_dialog = lines


def reset_game():
    global current_level
    global party
    global level
    global camera
    global item_manager
    global enemy_manager
    global checkpoint_manager
    global score
    global fade_alpha
    global ending_started

    current_level = START_LEVEL

    party = PlayerParty()
    level = Level(current_level)
    camera = Camera()

    item_manager = ItemManager(current_level)
    enemy_manager = EnemyManager(current_level)
    checkpoint_manager = CheckpointManager(current_level)

    score = 0
    fade_alpha = 0
    ending_started = False
    clear_message()
    set_dialog("", [])


def restart_level():
    global party
    global level
    global camera
    global item_manager
    global enemy_manager
    global checkpoint_manager
    global game_state
    global fade_alpha
    global ending_started

    party = PlayerParty()
    level = Level(current_level)
    camera = Camera()

    item_manager = ItemManager(current_level)
    enemy_manager = EnemyManager(current_level)
    checkpoint_manager = CheckpointManager(current_level)

    fade_alpha = 0
    ending_started = False
    clear_message()
    set_dialog("", [])
    game_state = "playing"


def start_campfire_dialog():
    global game_state

    set_dialog(
        f"Campfire Note - Level {current_level}",
        CAMPFIRE_DIALOGS.get(
            current_level,
            [
                "Catatan: Jalur berikutnya masih dipenuhi monster.",
                "Catatan: Bersiaplah sebelum melanjutkan perjalanan.",
            ]
        )
    )

    party.active_character.velocity_y = 0
    party.partner_character.velocity_y = 0

    party.active_character.set_state("idle", reset=True, loop=True)
    party.partner_character.set_state("idle", reset=True, loop=True)

    game_state = "campfire_dialog"


def buy_food_from_vending():
    global score

    if party.health >= MAX_HEALTH:
        show_message("Health already full")
        return

    if score < FOOD_PRICE:
        show_message("Not enough coin")
        return

    if not level.vending_machine:
        show_message("Vending machine not found")
        return

    score -= FOOD_PRICE

    food_x = level.vending_machine.rect.centerx + 35
    food_y = level.vending_machine.rect.bottom
    item_manager.spawn_food_from_vending(food_x, food_y)

    show_message(f"Food dropped! -{FOOD_PRICE} coin")


def start_fade_out():
    global game_state
    global fade_alpha

    fade_alpha = 0
    game_state = "fade_out"


def load_next_level_after_fade():
    global current_level
    global level
    global camera
    global item_manager
    global enemy_manager
    global checkpoint_manager
    global game_state
    global fade_alpha
    global ending_started

    current_level += 1
    ending_started = False
    clear_message()
    set_dialog("", [])

    if current_level > MAX_LEVEL:
        party.play_victory()
        fade_alpha = 255
        game_state = "fade_in_finished"
        return

    level = Level(current_level)
    camera = Camera()

    item_manager = ItemManager(current_level)
    enemy_manager = EnemyManager(current_level)
    checkpoint_manager = CheckpointManager(current_level)

    party.projectiles.empty()
    party.set_respawn_position(party.start_x, party.start_y, False)
    party.reset_position()
    party.start_intro()

    fade_alpha = 255
    game_state = "fade_in_intro"


def start_intro_after_opening():
    global game_state
    global fade_alpha

    party.start_intro()
    fade_alpha = 255
    game_state = "fade_in_intro"


def start_ending_after_boss():
    global game_state
    global ending_started

    if ending_started:
        return

    ending_started = True
    clear_message()
    set_dialog("Ending", ENDING_DIALOGS)
    party.play_victory()
    game_state = "finished"


def draw_gameplay_world(show_hud=False, prompt_text=None):
    level.draw(screen, camera)

    item_manager.draw(screen, camera)
    checkpoint_manager.draw(screen, camera)
    enemy_manager.draw(screen, camera)
    party.draw(screen, camera)

    if show_hud:
        level_name = level.data.get(
            "name",
            f"Level {current_level}"
        )

        ui.draw_hud(
            screen,
            current_level,
            level_name,
            party.active_character.name,
            party.health,
            score
        )

    if prompt_text:
        ui.draw_interaction_prompt(
            screen,
            prompt_text,
            SCREEN_WIDTH // 2,
            635
        )


def draw_fade_overlay():
    if fade_alpha <= 0:
        return

    overlay = pygame.Surface(
        (SCREEN_WIDTH, SCREEN_HEIGHT),
        pygame.SRCALPHA
    )

    overlay.fill((0, 0, 0, fade_alpha))
    screen.blit(overlay, (0, 0))


play_background_music()


while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_m:
                toggle_music()

            if event.key == pygame.K_ESCAPE:
                running = False

            if game_state == "menu":
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    reset_game()
                    fade_alpha = 0
                    game_state = "fade_out_opening"

            elif game_state == "opening_story":
                if event.key == pygame.K_RETURN or event.key == pygame.K_e:
                    start_intro_after_opening()

            elif game_state == "playing":
                if event.key == pygame.K_q:
                    party.switch_character()

                if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
                    party.jump()

                if event.key == pygame.K_e:
                    if level.is_near_campfire(party.active_character):
                        if not is_reno_active():
                            show_message(PERCY_MESSAGES["campfire"])
                        elif current_level == MAX_LEVEL and enemy_manager.is_boss_alive():
                            show_message("Defeat the boss first")
                        else:
                            start_campfire_dialog()

                    elif level.is_near_vending_machine(party.active_character):
                        if is_reno_active():
                            buy_food_from_vending()
                        else:
                            show_message(PERCY_MESSAGES["vending"])

                    elif checkpoint_manager.is_near_checkpoint(party.active_character):
                        if is_reno_active():
                            checkpoint_manager.try_activate_checkpoint(
                                party.active_character,
                                party
                            )
                            show_message("Checkpoint saved")
                        else:
                            show_message(PERCY_MESSAGES["checkpoint"])

                    else:
                        party.action()

                if event.key == pygame.K_r:
                    party.shoot_fireball()

            elif game_state == "campfire_dialog":
                if event.key == pygame.K_e or event.key == pygame.K_RETURN:
                    start_fade_out()

            elif game_state == "game_over":
                if event.key == pygame.K_r:
                    restart_level()

            elif game_state == "finished":
                if event.key == pygame.K_RETURN:
                    reset_game()
                    game_state = "menu"

    level.update()

    if interaction_message_timer > 0:
        interaction_message_timer -= 1

        if interaction_message_timer <= 0:
            interaction_message = ""

    if game_state == "fade_out_opening":
        fade_alpha += FADE_SPEED

        if fade_alpha >= 255:
            fade_alpha = 0
            game_state = "opening_story"

    elif game_state == "opening_story":
        camera.update(party.active_character)

    elif game_state == "intro":
        intro_done = party.update_intro()
        camera.update(party.active_character)

        if intro_done:
            game_state = "playing"

    elif game_state == "playing":
        party.update(level.platforms)
        enemy_manager.update(party.active_character)
        item_manager.update()
        camera.update(party.active_character)

        score += item_manager.check_coin_collision(
            party.active_character
        )

        healed = item_manager.check_heart_collision(
            party.active_character,
            party.health
        )

        if healed > 0:
            party.health += healed

            if party.health > MAX_HEALTH:
                party.health = MAX_HEALTH

        defeated_by_tail = enemy_manager.check_tail_attack_collision(
            party.get_tail_attack_rect(),
            party.tail_hit_targets
        )

        defeated_by_fireball = enemy_manager.check_projectile_collision(
            party.projectiles
        )

        if defeated_by_tail > 0 or defeated_by_fireball > 0:
            item_manager.spawn_drops(enemy_manager.pop_drops())

        if enemy_manager.was_boss_defeated():
            start_ending_after_boss()

        hit_enemies = enemy_manager.check_collision(
            party.active_character
        )

        if hit_enemies:
            damaged = party.take_damage()

            if damaged:
                party.knockback(hit_enemies[0])

            if party.health <= 0:
                if not party.respawn_after_death():
                    party.play_sleep()
                    game_state = "game_over"

        if party.active_character.rect.y > DEATH_Y:
            damaged = party.take_damage()

            if party.health <= 0:
                if not party.respawn_after_death():
                    party.play_sleep()
                    game_state = "game_over"

            elif damaged:
                party.reset_position()

    elif game_state == "campfire_dialog":
        camera.update(party.active_character)

    elif game_state == "fade_out":
        camera.update(party.active_character)

        fade_alpha += FADE_SPEED

        if fade_alpha >= 255:
            fade_alpha = 255
            load_next_level_after_fade()

    elif game_state == "fade_in_intro":
        intro_done = party.update_intro()
        camera.update(party.active_character)

        fade_alpha -= FADE_SPEED

        if fade_alpha <= 0:
            fade_alpha = 0

            if intro_done:
                game_state = "playing"
            else:
                game_state = "intro"

    elif game_state == "fade_in_finished":
        party.update_special_animation()
        camera.update(party.active_character)

        fade_alpha -= FADE_SPEED

        if fade_alpha <= 0:
            fade_alpha = 0
            game_state = "finished"

    elif game_state == "game_over":
        party.update_special_animation()
        camera.update(party.active_character)

    elif game_state == "finished":
        party.update_special_animation()
        camera.update(party.active_character)

    screen.fill(SKY_BLUE)

    if game_state == "menu":
        level.draw(screen, camera)
        ui.draw_menu(screen)

    elif game_state == "fade_out_opening":
        level.draw(screen, camera)
        ui.draw_menu(screen)

    elif game_state == "opening_story":
        draw_gameplay_world()
        ui.draw_opening_story(screen, OPENING_STORY)

    elif game_state == "intro":
        draw_gameplay_world()

    elif game_state == "playing":
        near_campfire = level.is_near_campfire(
            party.active_character
        )

        near_vending = level.is_near_vending_machine(
            party.active_character
        )

        near_checkpoint = checkpoint_manager.is_near_checkpoint(
            party.active_character
        )

        prompt_text = None

        if interaction_message:
            prompt_text = interaction_message
        elif near_campfire:
            if is_reno_active():
                prompt_text = "Press E to Read Note"
            else:
                prompt_text = PERCY_MESSAGES["campfire"]
        elif near_vending:
            if is_reno_active():
                prompt_text = f"Press E to Buy Food ({FOOD_PRICE} Coin)"
            else:
                prompt_text = PERCY_MESSAGES["vending"]
        elif near_checkpoint:
            if is_reno_active():
                prompt_text = "Press E to Save Checkpoint"
            else:
                prompt_text = PERCY_MESSAGES["checkpoint"]

        draw_gameplay_world(
            show_hud=True,
            prompt_text=prompt_text
        )

    elif game_state == "campfire_dialog":
        draw_gameplay_world()

        ui.draw_story_dialog(
            screen,
            current_dialog_title,
            current_dialog,
            "Press ENTER / E to continue"
        )

    elif game_state == "fade_out":
        draw_gameplay_world()

    elif game_state == "fade_in_intro":
        draw_gameplay_world()

    elif game_state == "fade_in_finished":
        draw_gameplay_world()
        ui.draw_finished(screen)

    elif game_state == "game_over":
        draw_gameplay_world()
        ui.draw_game_over(screen)

    elif game_state == "finished":
        draw_gameplay_world()

        if current_dialog:
            ui.draw_story_dialog(
                screen,
                current_dialog_title,
                current_dialog,
                "Press ENTER to Back to Menu"
            )
        else:
            ui.draw_finished(screen)

    draw_fade_overlay()

    pygame.display.update()

pygame.quit()