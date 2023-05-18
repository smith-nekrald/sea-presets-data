#!/usr/bin/env python3

import os
import pathlib


def assign_samples(dirname, samples_count):
    lines = []
    with open(dirname + "/config.txt", "r") as fconf:
        for line in fconf:
            lines.append(line)
    second = lines[1].strip().split()
    second[1] = str(samples_count)
    lines[1] = " ".join(second) + "\n"
    with open(dirname + "/config.txt", "w") as fconf:
        for line in lines:
            fconf.write(line)


def assign_length(dirname, pre_period, active_period):
    lines = []
    with open(dirname + "/config.txt", "r") as fconf:
        for line in fconf:
            if "FULL_TIME_PERIOD" in line:
                splitted = line.strip().split()
                splitted[1] = str(active_period)
                line = " ".join(splitted) + "\n"
            if "START_PRICING_SHIFT" in line:
                splitted = line.strip().split()
                splitted[1] = str(pre_period)
                line = " ".join(splitted) + "\n"
            lines.append(line)
    with open(dirname + "/config.txt", "w") as fconf:
        for line in lines:
            fconf.write(line)


def assign_itinerary_selection(dirname: str, selection_ratio: float, forward_look: int) -> None:
    lines = []
    with open(dirname + "/config.txt", "r") as fconf:
        for line in fconf:
            if "ITINERARY_SELECTION_RATIO" in line:
                splitted = line.strip().split()
                splitted[1] = str(selection_ratio)
                line = " ".join(splitted) + "\n"
            if "FORWARD_LOOK" in line:
                splitted = line.strip().split()
                splitted[1] = str(forward_look)
                line = " ".join(splitted) + "\n"
            lines.append(line)
    with open(dirname + "/config.txt", "w") as fconf:
        for line in lines:
            fconf.write(line)



def prolong_set(dirname):
    lines = list()
    with open(os.path.join(dirname, "config.txt"), "r") as fconf:
        for line in fconf:
            if "TIME_MAX" in line:
                splitted = line.strip().split()
                splitted[1] = str(365 + 90 + 1)
                line = " ".join(splitted) + "\n"
            lines.append(line)

    with open(os.path.join(dirname, "config.txt"), "w") as fconf:
        for line in lines:
            fconf.write(line)


def adjust_common(dirname):
    lines = list()
    with open(os.path.join(dirname, "config.txt"), "r") as fconf:
        prev_one_liner: Optional[str] = None
        for index, line in enumerate(fconf):
            splitted = line.strip().split()
            if len(splitted) == 1:
                prev_one_liner = splitted[0]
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
                splitted[1] = str(20.)
            if "HIRING_UPPER" in line:
                splitted[1] = str(30.)
            if "OFF_HIRING_LOWER" in line:
                splitted[1] = str(20.)
            if "OFF_HIRING_UPPER" in line:
                splitted[1] = str(30.)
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
                splitted[1] = str(0.2)
            if "COST_PER_MILE" in line:
                splitted[1] = str(0.2)
            line = " ".join(splitted) + "\n"
            lines.append(line)
    with open(os.path.join(dirname, "config.txt"), "w") as fconf:
        for line in lines:
            fconf.write(line)

def adjust_large(dirname):
    lines = list()
    with open(os.path.join(dirname, "config.txt"), "r") as fconf:
        prev_one_liner: Optional[str] = None
        for index, line in enumerate(fconf):
            splitted = line.strip().split()
            if len(splitted) == 1:
                prev_one_liner = splitted[0]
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
    with open(os.path.join(dirname, "config.txt"), "w") as fconf:
        for line in lines:
            fconf.write(line)



def adjust_cost(dirname, hiring_adjust, cost_per_mile):
    lines = list()
    with open(os.path.join(dirname, "config.txt"), "r") as fconf:
        prev_one_liner: Optional[str] = None
        for index, line in enumerate(fconf):
            splitted = line.strip().split()
            if len(splitted) == 1:
                prev_one_liner = splitted[0]
            if "HIRING_ADJUST_COEF" in line:
                splitted[1] = str(hiring_adjust)
            if "COST_PER_MILE" in line:
                splitted[1] = str(cost_per_mile)
            line = " ".join(splitted) + "\n"
            lines.append(line)
    with open(os.path.join(dirname, "config.txt"), "w") as fconf:
        for line in lines:
            fconf.write(line)



def adjust_pricing_scales(dirname, k_spot, k_long, sense_power):
    lines = list()
    with open(os.path.join(dirname, "config.txt"), "r") as fconf:
        prev_one_liner: Optional[str] = None
        for index, line in enumerate(fconf):
            splitted = line.strip().split()
            if len(splitted) == 1:
                prev_one_liner = splitted[0]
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
    with open(os.path.join(dirname, "config.txt"), "w") as fconf:
        for line in lines:
            fconf.write(line)


def enchance_drift(dirname, range_min: float, range_max: float,
        brownian_on: int, brownian_scale: float, brownian_drift: float,
        autoreg_on: int, autoreg_ar: float, autoreg_ma: float):
    lines = list()
    with open(os.path.join(dirname, "config.txt"), "r") as fconf:
        prev_one_liner: Optional[str] = None
        for index, line in enumerate(fconf):
            splitted = line.strip().split()
            if len(splitted) == 1:
                prev_one_liner = splitted[0]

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
    with open(os.path.join(dirname, "config.txt"), "w") as fconf:
        for line in lines:
            fconf.write(line)



script_path = pathlib.Path(__file__)
script_root = str(script_path.parent)

for directory in os.listdir(script_root):
    dirname = os.path.join(script_root, directory)
    if os.path.isdir(dirname):
        tokens = dirname.split("_")
        ports = int(tokens[3])
        vessels = int(tokens[5])

        enchance_drift(dirname, 0.16, 6.0, 1, 0.5, 0.2, 1, 0.65, 0.55)

        adjust_common(dirname)
        if "linear" in dirname:
            adjust_pricing_scales(dirname, 0.5, 0.1, 0.03)
            if "20_vessels_36" in dirname:
                adjust_pricing_scales(dirname, 0.5, 0.5, 0.03)
        if "exponential" in dirname:
            adjust_pricing_scales(dirname, 0.25, 0.05, 0.01)
            if "simple" in dirname:
                adjust_pricing_scales(dirname, 0.5, 0.1, 0.01)
                adjust_cost(dirname, 0.1, 0.05)
            if "artificial" in dirname:
                adjust_pricing_scales(dirname, 0.5, 0.1, 0.05)
                adjust_cost(dirname, 0.1, 0.03)
                if "20_vessels_36" in dirname:
                    adjust_pricing_scales(dirname, 1, 1, 0.15)
                    adjust_cost(dirname, 0.1, 0.01)
                    adjust_large(dirname)


        if "maersk" in dirname:
            prolong_set(dirname)

        if "maersk" in dirname:
            if vessels <= 3:
                assign_itinerary_selection(dirname, 0.5, 7)
            elif vessels <= 4:
                assign_itinerary_selection(dirname, 0.4, 7)
            else:
                assign_itinerary_selection(dirname, 0.3, 7)

        if "maersk" in dirname:
            assign_length(dirname, 90, 180)
        elif "short" in dirname:
            assign_length(dirname, 15, 45)
        elif "long" in dirname:
            assign_length(dirname, 30, 90)
        else:
            raise RuntimeError("Unknown length!")

        if "maersk" in dirname:
            if vessels <= 3:
                assign_samples(dirname, 12)
            elif vessels <= 4:
                assign_samples(dirname, 4)
            else:
                assign_samples(dirname, 1)

        elif "simple" in dirname:
            assign_samples(dirname, 50)

        elif "artificial" in dirname:
            if ports <= 20:
                if "slow" in dirname:
                    assign_samples(dirname, 12)
                else:
                    assign_samples(dirname, 50)
            elif ports > 20:
                assign_samples(dirname, 1)
            else:
                raise RuntimeError("Unknown situation: artificial dirname.")
        else:
            raise RuntimeError("Unknown case: dirname structure.")

