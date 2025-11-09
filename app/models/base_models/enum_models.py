from enum import Enum

class Alignment(str, Enum):
    """Мировоззрение персонажа."""

    LAWFUL_GOOD = "законно-добрый"
    NEUTRAL_GOOD = "нейтрально-добрый"
    CHAOTIC_GOOD = "хаотично-добрый"
    LAWFUL_NEUTRAL = "законно-нейтральный"
    TRUE_NEUTRAL = "истинно нейтральный"
    CHAOTIC_NEUTRAL = "хаотично-нейтральный"
    LAWFUL_EVIL = "законно-злой"
    NEUTRAL_EVIL = "нейтрально-злой"
    CHAOTIC_EVIL = "хаотично-злой"


class CreatureType(str, Enum):
    """Тип существа."""

    ABERRATION = "аберрация"
    ANIMAL = "животное"
    BEAST = "чудовище"
    CELESTIAL = "небожитель"
    CONSTRUCT = "конструкт"
    DRAGON = "дракон"
    ELEMENTAL = "элементаль"
    FEY = "фея"
    FIEND = "исчадие"
    GIANT = "великан"
    HUMANOID = "гуманоид"
    OOZE = "слизь"
    PLANT = "растение"
    UNDEAD = "нежить"


class DamageType(str, Enum):
    """Тип урона."""

    SLASHING = "рубящий"
    PIERCING = "колющий"
    BLUDGEONING = "дробящий"
    FIRE = "огонь"
    COLD = "холод"
    LIGHTNING = "электричество"
    POISON = "яд"
    ACID = "кислота"
    PSYCHIC = "психический"
    RADIANT = "излучение"
    THUNDER = "звук"
    FORCE = "силовое поле"
    HEALING = "лечение"
    OTHER = "другое"


class ItemRarity(str, Enum):
    COMMON = "обычный"
    UNCOMMON = "необычный"
    RARE = "редкий"
    LEGENDARY = "легендарный"
    ARTIFACT = "артефакт"
    UNIQUE = "уникальный"


class ItemType(str, Enum):
    """Тип предмета."""

    ARMOR = "броня"
    FOOD = "еда"
    JEWELRY = "драгоценности"
    MAGIC_ITEM = "магический предмет"
    POTION = "зелье"
    TOOL = "инструмент"
    WEAPON = "оружие"
    OTHER = "другое"


class MagicSchool(str, Enum):
    """Школа магии."""

    ABJURATION = "ограждение"
    CONJURATION = "вызов"
    DIVINATION = "прорицание"
    ENCHANTMENT = "очарование"
    EVOCATION = "воплощение"
    ILLUSION = "иллюзия"
    NECROMANCY = "некромантия"
    TRANSMUTATION = "преобразование"
    OTHER = "другое"


class SpellCastingTime(str, Enum):
    """Время накладывания заклинания."""

    ACTION = "действие"
    BONUS_ACTION = "бонусное действие"
    REACTION = "реакция"
    MINUTE = "минута"
    HOUR = "час"
    SPECIAL = "особое"


class SpellDuration(str, Enum):
    """Длительность заклинания."""

    INSTANTANEOUS = "мгновение"
    ROUND = "1 раунд"
    MINUTE = "1 минута"
    SOME_MINUTES = "10 минут"
    HOUR = "1 час"
    SOME_HOURS = "8 часов"
    DAY = "1 день"
    PERMANENT = "постоянное"
    SPECIAL = "особое"


class SpellTarget(str, Enum):
    """Цель заклинания."""

    SELF = "на себя"
    CREATURE = "существо"
    ALLY = "союзник"
    ENEMY = "враг"
    ITEM = "предмет"
    AREA = "область"
    SPECIAL = "особое"


class Size(str, Enum):
    """Размер существа."""

    TINY = "крошечный"
    SMALL = "маленький"
    MEDIUM = "средний"
    LARGE = "большой"
    HUGE = "огромный"


class TraitSource(str, Enum):
    """Источник особенности."""

    SPECIES = "раса"
    CLASS = "класс"
    BACKGROUND = "предыстория"
    MAGIC = "магия"
    OTHER = "другое"
