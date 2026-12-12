#
# Enum for
#

from enum import StrEnum


class CompressionPreset(StrEnum):
    ULTRAFAST = 'ultrafast'
    SUPERFAST = 'superfast'
    VERYFAST  = 'veryfast'
    FASTER    = 'faster'
    FAST      = 'fast'
    MEDIUM    = 'medium'
    SLOWER    = 'slower'
    SLOW      = 'slow'
    VERYSLOW  = 'veryslow'
    PLACEBO   = 'placebo'
