
maersk_small_sets=(
    data_maersk_ports_3_vessels_3_period_long_demand_linear_fast
    data_maersk_ports_10_vessels_3_period_long_demand_linear_fast
    data_maersk_ports_10_vessels_2_period_long_demand_linear_fast
    data_maersk_ports_10_vessels_2_period_long_demand_exponential_fast
    data_maersk_ports_3_vessels_3_period_long_demand_exponential_fast
)

maersk_medium_sets=(
    data_maersk_ports_4_vessels_4_period_long_demand_linear_fast
    data_maersk_ports_4_vessels_4_period_long_demand_exponential_fast
)

artificial_small_sets=(
    data_artificial_ports_8_vessels_3_period_long_demand_linear_fast
    data_artificial_ports_8_vessels_3_period_long_demand_exponential_fast
    data_artificial_ports_10_vessels_5_period_long_demand_linear_fast
    data_artificial_ports_10_vessels_5_period_long_demand_exponential_fast
)

artificial_medium_sets=(
    data_artificial_ports_20_vessels_36_period_long_demand_linear_fast
    data_artificial_ports_20_vessels_36_period_long_demand_exponential_fast
)

shock_artificial_sets=(
    data_shock_ports_8_vessels_3_period_long_demand_linear_fast
    data_shock_ports_8_vessels_3_period_long_demand_exponential_fast
)

simple_small_sets=(
    data_simple_ports_2_vessels_1_period_short_demand_linear_fast
    data_simple_ports_2_vessels_1_period_short_demand_linear_slow
    data_simple_ports_2_vessels_1_period_short_demand_exponential_fast
    data_simple_ports_2_vessels_1_period_short_demand_exponential_slow
    data_simple_ports_3_vessels_1_period_short_demand_linear_fast
    data_simple_ports_3_vessels_1_period_short_demand_linear_slow
    data_simple_ports_3_vessels_1_period_short_demand_exponential_fast
    data_simple_ports_3_vessels_1_period_short_demand_exponential_slow
    data_simple_ports_5_vessels_1_period_short_demand_linear_fast
    data_simple_ports_5_vessels_1_period_short_demand_linear_slow
    data_simple_ports_5_vessels_1_period_short_demand_exponential_fast
    data_simple_ports_5_vessels_1_period_short_demand_exponential_slow
)

shock_simple_sets=(
    data_duty_ports_5_vessels_1_period_short_demand_exponential_slow
    data_duty_ports_5_vessels_1_period_short_demand_linear_slow
)

simple_medium_sets=(
    data_simple_ports_8_vessels_3_period_short_demand_linear_fast
    data_simple_ports_8_vessels_3_period_short_demand_exponential_fast
    data_simple_ports_10_vessels_5_period_short_demand_linear_fast
    data_simple_ports_10_vessels_5_period_short_demand_exponential_fast
)

simple_sets=( ${simple_small_sets[@]} ${simple_medium_sets[@]} )
artificial_sets=( ${artificial_small_sets[@]} ${artificial_medium_sets[@]} )
maersk_sets=( ${maersk_small_sets[@]} ${maersk_medium_sets[@]} )
shock_sets=( ${shock_simple_sets[@]} ${shock_artificial_sets[@]} )

dataset_list=( ${simple_sets[@]} ${artificial_sets[@]} ${maersk_sets[@]} ${shock_sets[@]} )
debug_dataset_list=( ${simple_sets[@]} ${shock_simple_sets[@]} )
draft_dataset_list=( ${simple_sets[@]} ${shock_simple_sets[@]} ${artificial_small_sets[@]} )


