from levels.assets_common import (
    STANDARD_TERRAIN_TILES,
    COMMON_SOLID_SPRITES,
    FLOWER_SPRITES,
    CHECKPOINT_SIGN,
)


LEVEL_1_GRASSLAND = {
    "name": "Grassland",
    "theme": "grassland",

    "terrain_file": "assets/tilesets/grassland/terrain.png",
    "terrain_tiles": STANDARD_TERRAIN_TILES,

    "background_layers": [
        ("assets/tilesets/grassland/sky.png", 0.00),
        ("assets/tilesets/grassland/clouds_1.png", 0.08),
        ("assets/tilesets/grassland/clouds_2.png", 0.14),
        ("assets/tilesets/grassland/hills.png", 0.28),
        ("assets/tilesets/grassland/fg.png", 0.45),
    ],

    "sprites": {
        **COMMON_SOLID_SPRITES,
        **FLOWER_SPRITES,

        "tree_round": {
            "file": "assets/tilesets/grassland/entities.png",
            "rect": (21, 19, 38, 45),
            "size": (114, 135),
        },
        "tree_pine": {
            "file": "assets/tilesets/grassland/entities.png",
            "rect": (83, 20, 42, 44),
            "size": (126, 132),
        },
        "tree_round_alt": {
            "file": "assets/tilesets/grassland/entities.png",
            "rect": (149, 19, 38, 45),
            "size": (114, 135),
        },
        "bush": {
            "file": "assets/tilesets/grassland/entities.png",
            "rect": (16, 84, 16, 12),
            "size": (48, 36),
        },
        "wood_fence": {
            "file": "assets/tilesets/grassland/entities.png",
            "rect": (81, 81, 47, 15),
            "size": (141, 45),
        },
        "flower_bed": {
            "file": "assets/tilesets/grassland/plants.png",
            "rect": (87, 46, 50, 18),
            "size": (150, 54),
        },
    },

    "ground_segments": [
        (-1, 30, 10),
        (30, 49, 8),
        (49, 71, 10),
    ],

    "solid_objects": [
        {"sprite": "green_block", "col": 8, "row": 9},
        {"sprite": "green_block", "col": 9, "row": 8},
        {"sprite": "green_block", "col": 9, "row": 9},
        {"sprite": "green_block", "col": 10, "row": 9},
        {"sprite": "green_block", "col": 10, "row": 8},
        {"sprite": "purple_block", "col": 27, "row": 9},
        {"sprite": "blue_machine", "col": 28, "row": 8},
        {"sprite": "blue_machine", "col": 49, "row": 8},
        {"sprite": "brick", "col": 51, "row": 9},
    ],

    "decorations": [
        {"sprite": "rock", "col": 3, "ground_row": 10},
        {"sprite": "flower_bed", "col": 0, "ground_row": 10},
        {"sprite": "tree_round", "col": 11, "ground_row": 10},
        {"sprite": "flower_red", "col": 13, "ground_row": 10},
        {"sprite": "wood_fence", "col": 35, "ground_row": 8},
        {"sprite": "flower_yellow", "col": 32, "ground_row": 8},
        {"sprite": "tree_pine", "col": 37, "ground_row": 8},
        {"sprite": "flower_blue", "col": 47, "ground_row": 8},
        {"sprite": "bush", "col": 50, "ground_row": 10},
        {"sprite": "tree_round_alt", "col": 56, "ground_row": 10},
        {"sprite": "tree_round_alt", "col": 65, "ground_row": 10},
        {"sprite": "bush", "col": 39, "ground_row": 8},
    ],

    "checkpoint_sprite": CHECKPOINT_SIGN,
    "checkpoints": [
        {"col": 45, "ground_row": 8},
    ],

    "campfire": (3400, 475),
}