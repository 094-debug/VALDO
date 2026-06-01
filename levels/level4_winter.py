from levels.assets_common import (
    STANDARD_TERRAIN_TILES,
    COMMON_SOLID_SPRITES,
    FLOWER_SPRITES,
    CHECKPOINT_SIGN,
)


LEVEL_4_WINTER = {
    "name": "Winter World",
    "theme": "winter",

    "terrain_file": "assets/tilesets/winter/terrain.png",
    "terrain_tiles": STANDARD_TERRAIN_TILES,

    "background_layers": [
        ("assets/tilesets/winter/bg_full.png", 0.00),
        ("assets/tilesets/winter/mountain_big.png", 0.18),
        ("assets/tilesets/winter/mountains_small.png", 0.28),
        ("assets/tilesets/winter/snow_fg.png", 0.45),
    ],

    "sprites": {
        **COMMON_SOLID_SPRITES,
        **FLOWER_SPRITES,

        "snow_tree_1": {
            "file": "assets/tilesets/winter/entities.png",
            "rect": (19, 20, 42, 44),
            "size": (126, 132),
        },
        "snow_tree_2": {
            "file": "assets/tilesets/winter/entities.png",
            "rect": (83, 20, 42, 44),
            "size": (126, 132),
        },
        "snow_fence": {
            "file": "assets/tilesets/winter/entities.png",
            "rect": (157, 48, 39, 16),
            "size": (117, 48),
        },
        "snow_bush": {
            "file": "assets/tilesets/winter/entities.png",
            "rect": (16, 84, 16, 12),
            "size": (48, 36),
        },
    },

    "ground_segments": [
        (-1, 20, 10),
        (20, 34, 9),
        (34, 44, 10),
        (44, 50, 8),
        (50, 71, 10),
    ],

    "solid_objects": [
        {"sprite": "brick", "col": 41, "row": 9},
        {"sprite": "blue_machine", "col": 42, "row": 8},
        {"sprite": "ice_block", "col": 19, "row": 9},
        {"sprite": "ice_block", "col": 20, "row": 8},
        {"sprite": "ice_block", "col": 21, "row": 8},
    ],

    "decorations": [
        {"sprite": "snow_tree_1", "col": 4, "ground_row": 10},
        {"sprite": "snow_tree_1", "col": 15, "ground_row": 10},
        {"sprite": "snow_tree_1", "col": 25, "ground_row": 9},
        {"sprite": "snow_tree_1", "col": 55, "ground_row": 10},
        {"sprite": "snow_tree_1", "col": 64, "ground_row": 10},
        {"sprite": "snow_fence", "col": 28, "ground_row": 9},
        {"sprite": "flower_yellow", "col": 30, "ground_row": 9},
        {"sprite": "snow_tree_1", "col": 47, "ground_row": 8},
        {"sprite": "snow_bush", "col": 62, "ground_row": 10},
        {"sprite": "flower_red", "col": 66, "ground_row": 10},
    ],

    "checkpoint_sprite": CHECKPOINT_SIGN,
    "checkpoints": [
        {"col": 47, "ground_row": 8},
    ],

    "vending_machine": {
        "col": 50,
        "ground_row": 10,
    },

    "campfire": (3400, 475),
}