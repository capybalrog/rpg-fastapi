DEFAULTS: dict = {
    "dice_amount": 1,
    "dice_sides": 20,
    "roll_modifier": 0,
}

EXAMPLES: dict = {
    "dice_amounts": [
        2,
    ],
    "dice_sides": [8],
    "roll_descriptions": ["2d8+3"],
    "roll_modifiers": [3],
    "roll_results": [11],
    "stat_values": [3],
    "stats_lists": [[8, 12, 15, 14, 10, 16]],
    "stats_strings": ["8, 12, 15, 14, 10, 16"],
}

RESTRICTIONS: dict = {
    "max_stat_value": 18,
    "min_dice_amount": 1,
    "min_dice_sides": 2,
    "min_stat_value": 3,
    "stats_list_length": 6,
}
