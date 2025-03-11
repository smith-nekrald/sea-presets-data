#!/usr/bin/env python3

from typing import TextIO
from typing import Optional

import os
import pathlib


def assign_samples(directory_address: str, samples_count: int) -> None:
    lines: list[str] = list()
    config_address: str = os.path.join(directory_address, "config.txt")
    file_config: TextIO
    with open(config_address, "r") as file_config:
        line: str
        for line in file_config:
            lines.append(line)
    second: list[str] = lines[1].strip().split()
    second[1] = str(samples_count)
    lines[1] = " ".join(second) + "\n"
    file_config: TextIO
    with open(config_address, "w") as file_config:
        line: str
        for line in lines:
            file_config.write(line)


def assign_length(directory_address: str, pre_period: int, active_period: int) -> None:
    lines: list[str] = list()
    config_address: str = os.path.join(directory_address, "config.txt")
    file_config: TextIO
    with open(config_address, "r") as file_config:
        line: str
        for line in file_config:
            if "FULL_TIME_PERIOD" in line:
                splitted: list[str] = line.strip().split()
                splitted[1] = str(active_period)
                line = " ".join(splitted) + "\n"
            if "START_PRICING_SHIFT" in line:
                splitted: list[str] = line.strip().split()
                splitted[1] = str(pre_period)
                line = " ".join(splitted) + "\n"
            lines.append(line)
    file_config: TextIO
    with open(config_address, "w") as file_config:
        line: str
        for line in lines:
            file_config.write(line)


def assign_itinerary_selection(
        directory_address: str, selection_ratio: float, forward_look: int) -> None:
    lines: list[str] = list()
    config_address: str = os.path.join(directory_address, "config.txt")
    file_config: TextIO
    with open(config_address, "r") as file_config:
        line: str
        for line in file_config:
            if "ITINERARY_SELECTION_RATIO" in line:
                splitted: list[str] = line.strip().split()
                splitted[1] = str(selection_ratio)
                line = " ".join(splitted) + "\n"
            if "FORWARD_LOOK" in line:
                splitted: list[str] = line.strip().split()
                splitted[1] = str(forward_look)
                line = " ".join(splitted) + "\n"
            lines.append(line)
    with open(config_address, "w") as file_config:
        line: str
        for line in lines:
            file_config.write(line)


def prolong_set(directory_address: str) -> None:
    lines: list[str] = list()
    config_address: str = os.path.join(directory_address, "config.txt")
    file_config: TextIO
    with open(config_address, "r") as file_config:
        line: str
        for line in file_config:
            if "TIME_MAX" in line:
                splitted: list[str] = line.strip().split()
                splitted[1] = str(365 + 90 + 1)
                line = " ".join(splitted) + "\n"
            lines.append(line)

    file_config: TextIO
    with open(config_address, "w") as file_config:
        line: str
        for line in lines:
            file_config.write(line)


def adjust_common(directory_address: str) -> None:
    lines: list[str] = list()
    config_address: str = os.path.join(directory_address, "config.txt")
    file_config: TextIO
    with open(config_address, "r") as file_config:
        prev_one_liner: Optional[str] = None
        index: int; line: str
        for index, line in enumerate(file_config):
            splitted: list[str] = line.strip().split()
            if len(splitted) == 1:
                prev_one_liner: str = splitted[0]
            if "LONG_SHOW_MAX_PROBA" in line:
                splitted[1] = str(0.95)
            if "LONG_SHOW_MIN_PROBA" in line:
                splitted[1] = str(0.9)
            if "SPOT_SHOW_MIN_PROBA" in line:
                splitted[1] = str(0.9)
            if "SPOT_SHOW_MAX_PROBA" in line:
                splitted[1] = str(0.95)
            if "DECLINE_COST_RATIO" in line:
                splitted[1] = str(8.)
            if "HIRING_LOWER" in line:
                splitted[1] = str(160.)
            if "HIRING_UPPER" in line:
                splitted[1] = str(200.)
            if "OFF_HIRING_LOWER" in line:
                splitted[1] = str(120.)
            if "OFF_HIRING_UPPER" in line:
                splitted[1] = str(160.)
            if "LONG_RETURN_RATIO" in line:
                splitted[1] = str(0.3)
            if "SPOT_RETURN_RATIO" in line:
                splitted[1] = str(0.9)
            if "MAX_ALLOTMENT_ENTRIES_PER_ITINERARY" in line:
                splitted[1] = str(5)
            if "MIN_ALLOTMENT_ENTRIES_PER_ITINERARY" in line:
                splitted[1] = str(2)
            if "ALLOTMENT_PRICE_FLUCTUATION_MIN" in line:
                splitted[1] = str(0.)
            if "ALLOTMENT_PRICE_FLUCTUATION_MAX" in line:
                splitted[1] = str(5.)
            if "HIRING_ADJUST_COEF" in line:
                splitted[1] = str(2)
            if "COST_PER_MILE" in line:
                splitted[1] = str(0.2)
            line = " ".join(splitted) + "\n"
            lines.append(line)
    file_config: TextIO
    with open(config_address, "w") as file_config:
        line: str
        for line in lines:
            file_config.write(line)

def adjust_large(directory_address: str) -> None:
    lines: list[str] = list()
    config_address: str = os.path.join(directory_address, "config.txt")
    file_config: TextIO
    with open(config_address, "r") as file_config:
        prev_one_liner: Optional[str] = None
        index: int; line: str
        for index, line in enumerate(file_config):
            splitted: list[str] = line.strip().split()
            if len(splitted) == 1:
                prev_one_liner: str = splitted[0]
            if "HIRING_LOWER" in line:
                splitted[1] = str(20.)
            if "HIRING_UPPER" in line:
                splitted[1] = str(30.)
            if "OFF_HIRING_LOWER" in line:
                splitted[1] = str(20.)
            if "OFF_HIRING_UPPER" in line:
                splitted[1] = str(30.)
            if "MAX_ALLOTMENT_ENTRIES_PER_ITINERARY" in line:
                splitted[1] = str(3)
            if "MIN_ALLOTMENT_ENTRIES_PER_ITINERARY" in line:
                splitted[1] = str(1)
            if "ALLOTMENT_PRICE_FLUCTUATION_MIN" in line:
                splitted[1] = str(0.)
            if "ALLOTMENT_PRICE_FLUCTUATION_MAX" in line:
                splitted[1] = str(2.)
            line = " ".join(splitted) + "\n"
            lines.append(line)
    file_config: TextIO
    with open(config_address, "w") as file_config:
        line: str
        for line in lines:
            file_config.write(line)


def adjust_cost(directory_address: str, hiring_adjust: float, cost_per_mile: Optional[float]) -> None:
    lines: list[str] = list()
    config_address: str = os.path.join(directory_address, "config.txt")
    file_config: TextIO
    with open(config_address, "r") as file_config:
        prev_one_liner: Optional[str] = None
        index: int; line: str
        for index, line in enumerate(file_config):
            splitted: list[str] = line.strip().split()
            if len(splitted) == 1:
                prev_one_liner: str = splitted[0]
            if "HIRING_ADJUST_COEF" in line and hiring_adjust:
                splitted[1] = str(hiring_adjust)
            if "COST_PER_MILE" in line and cost_per_mile is not None:
                splitted[1] = str(cost_per_mile)
            line = " ".join(splitted) + "\n"
            lines.append(line)
    file_config: TextIO
    with open(config_address, "w") as file_config:
        line: str
        for line in lines:
            file_config.write(line)


def adjust_pricing_scales(
        directory_address: str, k_spot: float, k_long: float, sense_power: float) -> None:
    lines: list[str] = list()
    config_address: str = os.path.join(directory_address, "config.txt")
    file_config: TextIO
    with open(config_address, "r") as file_config:
        prev_one_liner: Optional[str] = None
        index: int; line: str
        for index, line in enumerate(file_config):
            splitted: list[str] = line.strip().split()
            if len(splitted) == 1:
                prev_one_liner: str = splitted[0]
            if "SENSITIVITY_RATIO_POWER" in line:
                splitted[1] = str(sense_power)

            k_scale = k_spot
            if index == 11 and prev_one_liner == 'PRICING_SPOT_GEOGRAPHY_COEFF':
                splitted[0] = str(2.1 * k_scale)
                splitted[1] = str(8.3 * k_scale)

            if index == 12 and prev_one_liner == 'PRICING_SPOT_GEOGRAPHY_COEFF':
                splitted[0] = str(1.9 * k_scale)
                splitted[1] = str(2.3 * k_scale)

            k_scale = k_long
            if index == 15 and prev_one_liner == 'PRICING_LONG_GEOGRAPHY_COEFF':
                splitted[0] = str(2.0 * k_scale)
                splitted[1] = str(8.2 * k_scale)

            if index == 16 and prev_one_liner == 'PRICING_LONG_GEOGRAPHY_COEFF':
                splitted[0] = str(1.8 * k_scale)
                splitted[1] = str(2.2 * k_scale)

            line = " ".join(splitted) + "\n"
            lines.append(line)
    file_config: TextIO
    with open(config_address, "w") as file_config:
        line: str
        for line in lines:
            file_config.write(line)


def enchance_drift(directory_address: str, range_min: float, range_max: float,
        brownian_on: int, brownian_scale: float, brownian_drift: float,
        autoreg_on: int, autoreg_ar: float, autoreg_ma: float):
    lines: list[str] = list()
    config_address: str = os.path.join(directory_address, "config.txt")
    file_config: TextIO
    with open(config_address, "r") as file_config:
        prev_one_liner: Optional[str] = None
        index: int; line: str
        for index, line in enumerate(file_config):
            splitted: list[str] = line.strip().split()
            if len(splitted) == 1:
                prev_one_liner:str = splitted[0]

            if "RANGE_MIN" in line:
                splitted[1] = str(range_min)
            if "RANGE_MAX" in line:
                splitted[1] = str(range_max)

            if "USE_BROWNIAN_MOTION" in line:
                splitted[1] = str(brownian_on)
            if "BROWNIAN_SCALE" in line:
                splitted[1] = str(brownian_scale)
            if "BROWNIAN_DRIFT" in line:
                splitted[1] = str(brownian_drift)

            if "USE_AUTOREGRESSIVE" in line:
                splitted[1] = str(autoreg_on)
            if "AUTOREGRESSIVE_AR" in line:
                splitted[1] = str(autoreg_ar)
            if "AUTOREGRESSIVE_MA" in line:
                splitted[1] = str(autoreg_ma)

            line = " ".join(splitted) + "\n"
            lines.append(line)
    file_config: TextIO
    with open(config_address, "w") as file_config:
        line: str
        for line in lines:
            file_config.write(line)



script_path: pathlib.Path = pathlib.Path(__file__)
script_root: str = str(script_path.parent)

directory: str
for directory in os.listdir(script_root):
    folder_address: str = os.path.join(script_root, directory)
    if os.path.isdir(folder_address):
        tokens: list[str] = directory.split("_")
        ports: int = int(tokens[3])
        vessels: int = int(tokens[5])

        enchance_drift(folder_address, 0.16, 6.0, 1, 0.5, 0.2, 1, 0.65, 0.55)
        adjust_common(folder_address)

        if "linear" in directory:
            adjust_pricing_scales(folder_address, 0.2, 0.15, 0.03)
            if "20_vessels_36" in directory:
                adjust_pricing_scales(folder_address, 0.5, 0.45, 0.03)
        if "exponential" in directory:
            adjust_pricing_scales(folder_address, 0.2, 0.15, 0.01)
            if "simple" in directory:
                adjust_pricing_scales(folder_address, 0.5, 0.45, 0.01)
                adjust_cost(folder_address, 3, 0.05)
            if "artificial" in directory:
                adjust_pricing_scales(folder_address, 0.5, 0.45, 0.05)
                adjust_cost(folder_address, 3, 0.03)
                if "20_vessels_36" in directory:
                    adjust_pricing_scales(folder_address, 1.1, 1, 0.15)
                    adjust_cost(folder_address, 3, 0.01)
                    adjust_large(folder_address)


        if "maersk" in directory:
            prolong_set(folder_address)

        if "maersk" in directory:
            if vessels <= 3:
                assign_itinerary_selection(folder_address, 0.5, 7)
            elif vessels <= 4:
                assign_itinerary_selection(folder_address, 0.4, 7)
            else:
                assign_itinerary_selection(folder_address, 0.3, 7)

        if "maersk" in directory:
            assign_length(folder_address, 90, 180)
        elif "short" in directory:
            assign_length(folder_address, 15, 45)
        elif "long" in directory:
            assign_length(folder_address, 30, 90)
        else:
            raise RuntimeError("Unknown length!")

        if "maersk" in directory:
            if vessels <= 3:
                assign_samples(folder_address, 12)
            elif vessels <= 4:
                assign_samples(folder_address, 4)
            else:
                assign_samples(folder_address, 1)

        elif "simple" in directory:
            assign_samples(folder_address, 25)

        elif "artificial" in directory:
            if ports <= 20:
                if "slow" in directory:
                    assign_samples(folder_address, 12)
                else:
                    assign_samples(folder_address, 25)
            elif ports > 20:
                assign_samples(folder_address, 1)
            else:
                raise RuntimeError("Unknown situation: artificial folder_address.")
        else:
            raise RuntimeError("Unknown case: folder_address structure.")

