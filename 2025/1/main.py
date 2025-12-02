"""Advent of code 2025"""

import argparse
import enum
import logging
import time


class FileType(enum.Enum):
    TEST = "test_data.txt"
    REAL = "data.txt"


def setup_logger(log_level: int = logging.INFO) -> None:
    """Setup for logging"""
    logger = logging.getLogger()
    logger.setLevel(log_level)

    ch = logging.StreamHandler()
    ch.setLevel(log_level)

    f = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s", datefmt="%Y-%m-%d %H:%M:%S"
    )
    ch.setFormatter(f)

    logger.addHandler(ch)


def get_data(file_type: FileType) -> list:
    """Get data from file."""
    file_name = file_type.value
    try:
        with open(file_name, "r", encoding="utf-8") as the_file:
            return the_file.read().splitlines()
    except FileNotFoundError:
        logging.error("File not found: %s", file_name)
        return []


def part_one_two(data: list) -> None:
    start_time = time.time()
    logging.info("%s()", part_one_two.__name__)
    value = 50
    amount = 0
    amount_of_wraps = 0
    for line in data:
        lr = line[0]
        turns = int(line[1:])
        wraps = 0

        if lr == "L":
            if value == 0:
                wraps = turns // 100
            elif turns < value:
                wraps = 0
            else:
                wraps = (turns - value) // 100 + 1
            value = (value - turns) % 100

        if lr == "R":
            wraps = (value + turns) // 100
            value = (value + turns) % 100

        logging.debug("new value: %s", value)

        if value == 0:
            amount += 1
        amount_of_wraps += wraps
    logging.info("Zeroes: %s", amount)
    logging.info("Wraps: %s", amount_of_wraps)
    end_time = time.time()
    logging.info(
        "end %s in %.2f seconds\n", part_one_two.__name__, end_time - start_time
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of code 2025")
    parser.add_argument("--real", action="store_true", default=False)
    args = parser.parse_args()

    if args.real:
        setup_logger(logging.INFO)
        file_type = FileType.REAL
    else:
        setup_logger(logging.DEBUG)
        file_type = FileType.TEST
    data = get_data(file_type)
    part_one_two(data)
    # part_two(data)
    logging.debug("end %s()", main.__name__)


if __name__ == "__main__":
    main()
