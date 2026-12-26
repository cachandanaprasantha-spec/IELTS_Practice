"""Aggregated Band 9 speaking model answers for the themed lessons.

Keyed by lesson id. Each value has: part1 (list), part2 (str), part3 (list).
Merged into each lesson's speaking dict by themed_lessons.py.
"""

from themed_lessons_models_a import SPEAKING_MODELS_A
from themed_lessons_models_b import SPEAKING_MODELS_B

SPEAKING_MODELS = {**SPEAKING_MODELS_A, **SPEAKING_MODELS_B}
