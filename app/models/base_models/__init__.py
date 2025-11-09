from sqlalchemy import Column, String, Text, Integer, ForeignKey, Table
from .base import BaseModel, Base

# Association tables for many-to-many relationships
hero_classes = Table(
    'hero_classes',
    Base.metadata,
    Column('hero_id', Integer, ForeignKey('heroes.id')),
    Column('class_id', Integer, ForeignKey('classes.id'))
)

class_spells = Table(
    'class_spells',
    Base.metadata,
    Column('class_id', Integer, ForeignKey('classes.id')),
    Column('spell_id', Integer, ForeignKey('spells.id'))
)

hero_features = Table(
    'hero_features',
    Base.metadata,
    Column('hero_id', Integer, ForeignKey('heroes.id')),
    Column('feature_id', Integer, ForeignKey('features.id')),
    Column('source_type', String(50)),
    Column('source_id', Integer),
    Column('custom_description', Text, nullable=True)
)
