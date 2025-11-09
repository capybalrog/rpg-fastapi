from typing import Annotated, List

from app.core.magic_numbers import EXAMPLES, RESTRICTIONS
from app.core.magic_strings import ANNOTATIONS
from fastapi import Query
from pydantic import Field

# Аннотации
DiceAmount = Annotated[
    int,
    Field(
        ge=RESTRICTIONS["min_dice_amount"],
        description=ANNOTATIONS["dice_amount"],
        examples=EXAMPLES["dice_amounts"],
    ),
]

DiceResult = Annotated[
    int,
    Field(description=ANNOTATIONS["roll_result"], examples=EXAMPLES["roll_results"]),
]

DiceSides = Annotated[
    int,
    Field(
        ge=RESTRICTIONS["min_dice_sides"],
        description=ANNOTATIONS["dice_sides"],
        examples=EXAMPLES["dice_sides"],
    ),
]

RollDescription = Annotated[
    str,
    Field(
        description=ANNOTATIONS["roll_description"],
        examples=EXAMPLES["roll_descriptions"],
    ),
]

RollModifier = Annotated[
    int,
    Field(
        description=ANNOTATIONS["roll_modifier"],
        examples=EXAMPLES["roll_modifiers"],
    ),
]

StatValue = Annotated[
    int,
    Field(
        ge=RESTRICTIONS["min_stat_value"],
        le=RESTRICTIONS["max_stat_value"],
        description=ANNOTATIONS["stat_value"],
        examples=EXAMPLES["stat_values"],
    ),
]

StatsList = Annotated[
    List[StatValue],
    Field(
        description=ANNOTATIONS["stats_list"],
        min_length=RESTRICTIONS["stats_list_length"],
        max_length=RESTRICTIONS["stats_list_length"],
        examples=EXAMPLES["stats_lists"],
    ),
]

StatsString = Annotated[
    str,
    Field(
        description=ANNOTATIONS["stats_string"],
        examples=EXAMPLES["stats_strings"],
    ),
]


# Параметры запросов
AmountParam = Annotated[
    int,
    Query(
        ge=RESTRICTIONS["min_dice_amount"],
        description=ANNOTATIONS["dice_amount"],
        examples=EXAMPLES["dice_amounts"],
    ),
]

ModifierParam = Annotated[
    int,
    Query(
        description=ANNOTATIONS["roll_modifier"],
        examples=EXAMPLES["roll_modifiers"],
    ),
]

SidesParam = Annotated[
    int,
    Query(
        ge=RESTRICTIONS["min_dice_sides"],
        description=ANNOTATIONS["dice_sides"],
        examples=EXAMPLES["dice_sides"],
    ),
]
