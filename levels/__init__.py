from levels.level1_grassland import LEVEL_1_GRASSLAND
from levels.level2_tropics import LEVEL_2_TROPICS
from levels.level3_autumn import LEVEL_3_AUTUMN
from levels.level4_winter import LEVEL_4_WINTER


LEVEL_DATA = {
    1: LEVEL_1_GRASSLAND,
    2: LEVEL_2_TROPICS,
    3: LEVEL_3_AUTUMN,
    4: LEVEL_4_WINTER,
}


def get_level_data(level_number):
    return LEVEL_DATA.get(level_number, LEVEL_1_GRASSLAND)