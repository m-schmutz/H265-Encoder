#
# Generates flags for ffmpeg and ffprobe commands
#

#
# Imports
#

from pathlib import Path

from .presets import CompressionPreset

#
# Public Functions
#

def ffmpeg_basic_args(inputPath: Path, outputPath: Path, crfValue: int = 28, preset: CompressionPreset = CompressionPreset.MEDIUM):
    return [
        'ffmpeg',
        '-i', str(inputPath),
        '-c:v', 'libx265',
        '-crf', str(crfValue),
        '-preset', preset.value,
        '-c:a', 'copy',
        str(outputPath),
    ]
