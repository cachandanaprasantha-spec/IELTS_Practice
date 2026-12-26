"""Combined expansion bank: 1,000 additional IELTS Academic grammar drills.

Modules 01-09 are extended to 40 drills each (module 06 - Prepositions is new),
and modules 10-25 add sixteen further topics at 40 drills each.

Import GRAMMAR_BANK_EXTRA and append it to the curated GRAMMAR_DRILLS list.
"""

from grammar_bank_06_prepositions import GRAMMAR_06_PREPOSITIONS
from grammar_bank_ext_01_02 import GRAMMAR_EXT_01_02
from grammar_bank_ext_03_04 import GRAMMAR_EXT_03_04
from grammar_bank_ext_05_07 import GRAMMAR_EXT_05_07
from grammar_bank_ext_08_09 import GRAMMAR_EXT_08_09
from grammar_bank_10_11 import GRAMMAR_10_11
from grammar_bank_12_13 import GRAMMAR_12_13
from grammar_bank_14_15 import GRAMMAR_14_15
from grammar_bank_16_17 import GRAMMAR_16_17
from grammar_bank_18_19 import GRAMMAR_18_19
from grammar_bank_20_21 import GRAMMAR_20_21
from grammar_bank_22_23 import GRAMMAR_22_23
from grammar_bank_24_25 import GRAMMAR_24_25

GRAMMAR_BANK_EXTRA = (
    GRAMMAR_EXT_01_02
    + GRAMMAR_EXT_03_04
    + GRAMMAR_EXT_05_07
    + GRAMMAR_06_PREPOSITIONS
    + GRAMMAR_EXT_08_09
    + GRAMMAR_10_11
    + GRAMMAR_12_13
    + GRAMMAR_14_15
    + GRAMMAR_16_17
    + GRAMMAR_18_19
    + GRAMMAR_20_21
    + GRAMMAR_22_23
    + GRAMMAR_24_25
)
