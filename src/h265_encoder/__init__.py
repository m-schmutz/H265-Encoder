#
# h265-encoder: takes in a video file and re-encodes the video stream to h265 codec
#

#
# Imports
#

from .cli import cli

#
# Main function
#

def main() -> int:
    return cli()
