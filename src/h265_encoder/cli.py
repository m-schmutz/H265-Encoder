#
# Handles and returns command line arguments that are supplied to 'h265-encoder'
#

#
# Imports
#

import os
from argparse import ArgumentParser
from dataclasses import dataclass
from pathlib import Path
from shutil import which
from subprocess import run

from .ffmpeg import ffmpeg_basic_args

#
# dataclass for holding command line arguments
#


@dataclass
class CommandArgs:
    inputFile: Path
    outputFile: Path


#
# Internal
#


def _get_command_args() -> CommandArgs:
    # initialize argument parser
    parser = ArgumentParser(description="Tool for re-encoding videos to H.265")

    # add argument for input file
    parser.add_argument("inputFile", type=Path, help="Video file to re-encode")

    # add argument for output file
    parser.add_argument(
        "-o", "--outputFile",
        type=Path,
        default=None,
        metavar="FILE",
        help="Output file (default: <input>_h265.mp4 in the current directory)",
    )

    # parse arguments given to tool
    args = parser.parse_args()

    # get absolute path of file
    inputAbsPath: Path = args.inputFile.resolve()

    # check that it exists
    if not inputAbsPath.is_file():
        parser.error(f"Input file not found: {inputAbsPath}")

    # check that it is readable
    if not os.access(inputAbsPath, os.R_OK):
        parser.error(f"Input file is not readable: {inputAbsPath}")

    # derive output path: supplied, or <input_stem>_h265.mp4 in the pwd
    if args.outputFile is None:
        outputAbsPath = Path.cwd() / f"{inputAbsPath.stem}_h265.mp4"
    else:
        outputAbsPath = args.outputFile.resolve()

    # refuse to clobber an existing output file
    if outputAbsPath.exists():
        parser.error(f"Output file already exists: {outputAbsPath}")

    # update the inputFile to be the absolute path
    args.inputFile = inputAbsPath
    args.outputFile = outputAbsPath

    # From the AI Gods
    # CommandArgs(**vars(args)) — vars() turns the Namespace into a dict, and the ** splat feeds it to your dataclass. Instant typed object.

    # return as CommandArgs object
    return CommandArgs(**vars(args))


def _check_env_path() -> None:
    """Check that the FFmpeg executable is available on PATH.

    Raises:
        RuntimeError: If FFmpeg cannot be found on PATH.
    """
    # check that ffmpeg is on PATH
    if which("ffmpeg") is None:
        raise RuntimeError("ffmpeg was not found on PATH")


def _run_cmd(args: list[str], returnOutput: bool = False) -> str | None:
    """Run a command and optionally return its standard output.

    Args:
        args: The command and its arguments.
        return_output: If True, return captured stdout; otherwise return None.

    Returns:
        The command's standard output as text if return_output is True,
        otherwise None.

    Raises:
        subprocess.CalledProcessError: If the command exits with a nonzero
            status.
        OSError: If the process cannot be started.
    """
    # run command with supplied args
    result = run(args, check=True, capture_output=True, text=True)

    # check if output is wanted
    if returnOutput:
        return result.stdout

    # otherwise return nothing
    return

#
# Public
#

def cli() -> int:
    # get command line arguments
    cmdArgs = _get_command_args()

    # check that ffmpeg binary is on path
    _check_env_path()

    # get basic arguments for conversion
    convertArgs = ffmpeg_basic_args(cmdArgs.inputFile, cmdArgs.outputFile)

    try:
        # run command
        _run_cmd(convertArgs)

    except Exception as e:
        # print and return error
        print(e)
        return 1

    # return success
    return 0
