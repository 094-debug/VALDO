from levels.assets_common import (
    STANDARD_TERRAIN_TILES,
    COMMON_SOLID_SPRITES,
    FLOWER_SPRITES,
    CHECKPOINT_SIGN,
)


LEVEL_3_AUTUMN = {
    "name": "Autumn Forest",
    "theme": "autumn",

    "terrain_file": "assets/tilesets/autumn/terrain.png",
    "terrain_tiles": STANDARD_TERRAIN_TILES,

    "background_layers": [
        ("assets/tilesets/autumn/bg_full.png", 0.00),
        ("assets/tilesets/autumn/trees_far.png", 0.18),
        ("assets/tilesets/autumn/trees_1.png", 0.28),
        ("assets/tilesets/autumn/trees_2.png", 0.38),
        ("assets/tilesets/autumn/leaves.png", 0.50),
    ],

    "sprites": {
        **COMMON_SOLID_SPRITES,
        **FLOWER_SPRITES,

        "autumn_tree_1": {
            "file": "assets/tilesets/autumn/entities.png",
            "rect": (19, 20, 42, 44),
            "size": (126, 132),
        },
        "autumn_tree_2": {
            "file": "assets/tilesets/autumn/entities.png",
            "rect": (83, 20, 42, 44),
            "size": (126, 132),
        },
        "autumn_fence": {
            "file": "assets/tilesets/autumn/entities.png",
            "rect": (157, 49, 39, 15),
            "size": (120, 50),
        },
        "autumn_bridge": {
            "file": "assets/tilesets/autumn/entities.png",
            "size": (250, 150),
        },
        "autumn_bush": {
            "file": "assets/tilesets/autumn/entities.png",
            "rect": (16, 84, 16, 12),
            "size": (48, 36),
        },
    },

    "ground_segments": [
        (-1, 18, 10),
        (18, 31, 8),
        (31, 44, 10),
        (44, 55, 9),
        (55, 71, 10),
    ],

    "solid_objects": [
        {"sprite": "wood_box", "col": 17, "row": 8},
        {"sprite": "wood_box", "col": 16, "row": 8},

        {"sprite": "metal_platform", "col": 31, "row": 9},
        {"sprite": "metal_platform", "col": 14, "row": 9},
    ],

    "decorations": [
        {"sprite": "autumn_tree_1", "col": 2, "ground_row": 10},
        {"sprite": "autumn_tree_1", "col": 9, "ground_row": 10},
        {"sprite": "autumn_tree_1", "col": 27, "ground_row": 8},
        {"sprite": "autumn_tree_1", "col": 19, "ground_row": 8},
        {"sprite": "autumn_tree_1", "col": 38, "ground_row": 10},
        {"sprite": "autumn_bush", "col": 48, "ground_row": 9},
        {"sprite": "autumn_tree_1", "col": 60, "ground_row": 10},
        {"sprite": "flower_white", "col": 62, "ground_row": 10},
        {"sprite": "rock", "col": 17, "row": 9},
        {"sprite": "rock", "col": 0, "row": 9},
    ],

    "checkpoint_sprite": CHECKPOINT_SIGN,
    "checkpoints": [
        {"col": 41, "ground_row": 10},
    ],

    "campfire": (3400, 475),
}