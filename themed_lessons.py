"""Combined themed IELTS lessons: 12 topic-based units, each with vocabulary (IPA +
plain respelling), useful phrases, a grammar focus with drills, a reading passage,
a listening script, and speaking practice. Served at /api/lessons."""

from themed_lessons_01 import THEMED_LESSONS_01
from themed_lessons_02 import THEMED_LESSONS_02
from themed_lessons_03 import THEMED_LESSONS_03
from themed_lessons_04 import THEMED_LESSONS_04

THEMED_LESSONS = (
    THEMED_LESSONS_01
    + THEMED_LESSONS_02
    + THEMED_LESSONS_03
    + THEMED_LESSONS_04
)

# Attach Band 9 sample ("model") speaking answers to each lesson's speaking dict.
# Added as extra keys so existing part1/part2/part3 practice content is untouched:
#   part1_samples -> list aligned to speaking["part1"]
#   part2_sample  -> single model monologue for the Part 2 cue card
#   part3_samples -> list aligned to speaking["part3"]
from themed_lessons_models import SPEAKING_MODELS

for _lesson in THEMED_LESSONS:
    _m = SPEAKING_MODELS.get(_lesson["id"])
    if not _m:
        continue
    _sp = _lesson.get("speaking")
    if not isinstance(_sp, dict):
        continue
    _sp["part1_samples"] = _m.get("part1", [])
    _sp["part2_sample"] = _m.get("part2", "")
    _sp["part3_samples"] = _m.get("part3", [])

