from levels.assets_common import (
    STANDARD_TERRAIN_TILES,
    COMMON_SOLID_SPRITES,
    FLOWER_SPRITES,
    CHECKPOINT_SIGN,
)

LEVEL_2_TROPICS = {
    "name": "Tropics",
    "theme": "tropics",

    "terrain_file": "assets/tilesets/tropics/terrain.png",
    "terrain_tiles": STANDARD_TERRAIN_TILES,

    "background_layers": [
        ("assets/tilesets/tropics/sky.png", 0.00),
        ("assets/tilesets/tropics/clouds_bg.png", 0.10),
        ("assets/tilesets/tropics/clouds_float.png", 0.18),
        ("assets/tilesets/tropics/water_1.png", 0.35),
        ("assets/tilesets/tropics/water_2.png", 0.50),
    ],

    "sprites": {
        **COMMON_SOLID_SPRITES,
        **FLOWER_SPRITES,

        "palm_tree": {
            "file": "assets/tilesets/tropics/entities.png",
            "rect": (26, 27, 29, 37),
            "size": (87, 111),
        },

        "dock": {
            "file": "assets/tilesets/tropics/entities.png",
            "rect": (179, 32, 74, 32),
            "size": (250, 108),
        },

        "small_boat": {
            "file": "assets/tilesets/tropics/entities.png",
            "rect": (86, 48, 36, 16),
            "size": (108, 48),
        },

        "water_post": {
            "file": "assets/tilesets/tropics/entities.png",
            "rect": (192, 90, 16, 22),
            "size": (48, 66),
        },
    },

    "ground_segments": [
        (-1, 10, 10),
        (15, 25, 10),
        (30, 43, 9),
        (48, 56, 10),
        (61, 71, 9),
    ],

    "solid_objects": [
        {"sprite": "ice_block", "col": 15, "row": 9},
        {"sprite": "ice_block", "col": 16, "row": 9},
        {"sprite": "brick", "col": 43, "row": 9},
        {"sprite": "green_block", "col": 60, "row": 9},
        {"sprite": "metal_platform", "col": 28, "row": 9},
        {"sprite": "metal_platform", "col": 58, "row": 9},

        {"sprite": "dock", "col": 10, "row": 10, "layer": "bridge"},
        {"sprite": "dock", "col": 25, "row": 10},
        {"sprite": "dock", "col": 43, "row": 10},
        {"sprite": "dock", "col": 56, "row": 10},
    ],

    "decorations": [
        {"sprite": "water", "col": 10, "ground_row": 13, "layer": "water", "alpha": 150},
        {"sprite": "water", "col": 12, "ground_row": 13, "layer": "water", "alpha": 150},
        {"sprite": "water", "col": 14, "ground_row": 13, "layer": "water", "alpha": 150},

        {"sprite": "palm_tree", "col": 4, "ground_row": 10},
        {"sprite": "flower_yellow", "col": 6, "ground_row": 10},

        {"sprite": "palm_tree", "col": 18, "ground_row": 10},
        {"sprite": "flower_yellow", "col": 24, "ground_row": 10},

        {"sprite": "palm_tree", "col": 37, "ground_row": 9},
        {"sprite": "flower_red", "col": 52, "ground_row": 10},
        {"sprite": "flower_blue", "col": 66, "ground_row": 9},
        {"sprite": "rock", "col": 0, "row": 9},

        {"sprite": "palm_tree", "col": 54, "ground_row": 10},
        {"sprite": "palm_tree", "col": 64, "ground_row": 9},
        {"sprite": "water", "col": 25, "ground_row": 13, "layer": "water", "alpha": 150},
        {"sprite": "water", "col": 27, "ground_row": 13, "layer": "water", "alpha": 150},
        {"sprite": "water", "col": 29, "ground_row": 13, "layer": "water", "alpha": 150},
        {"sprite": "water", "col": 43, "ground_row": 13, "layer": "water", "alpha": 150},
        {"sprite": "water", "col": 45, "ground_row": 13, "layer": "water", "alpha": 150},
        {"sprite": "water", "col": 47, "ground_row": 13, "layer": "water", "alpha": 150},
        {"sprite": "water", "col": 56, "ground_row": 13, "layer": "water", "alpha": 150},
        {"sprite": "water", "col": 58, "ground_row": 13, "layer": "water", "alpha": 150},
        {"sprite": "water", "col": 60, "ground_row": 13, "layer": "water", "alpha": 150},
    ],

    "checkpoint_sprite": CHECKPOINT_SIGN,

    "checkpoints": [
        {"col": 39, "ground_row": 9},
    ],

    "campfire": (3400, 425),
}