# `powerflow` data model

Classes of the `powerflow` module and their published properties, generated from `DATAMODEL.json` by `.github/datamodel.py`; don't edit this file, run `python3 .github/datamodel.py` instead.

Members are `type name [unit]`; an `object` property shows the class it refers to as `object~class~` when it refers to one class. Solid arrows are published inheritance (gridlabd `PT_INHERIT`): the class has its parent's properties. Dotted arrows are `object` properties that refer to another class of the module shown in the same diagram, labeled with the names of those properties. A parent class shown without members is drawn in full in another diagram. `DATAMODEL.json` has the keywords, flags, defaults, and descriptions.

## Overview

All the classes, with inheritance and references, without their members.

```mermaid
classDiagram
    direction LR
    class powerflow_object
    class powerflow_library
    class node
    class link_["link"]
    class capacitor
    class fuse
    class meter
    class line
    class line_sensor
    class line_spacing
    class overhead_line
    class underground_line
    class overhead_line_conductor
    class underground_line_conductor
    class line_configuration
    class transformer_configuration
    class transformer
    class load
    class regulator_configuration
    class regulator
    class triplex_node
    class triplex_meter
    class triplex_line
    class triplex_line_configuration
    class triplex_line_conductor
    class switch_coordinator
    class switch
    class substation
    class pqload
    class voltdump
    class series_reactor
    class restoration
    class frequency_gen
    class volt_var_control
    class fault_check
    class motor
    class billdump
    class power_metrics
    class currdump
    class recloser
    class sectionalizer
    class emissions
    class load_tracker
    class triplex_load
    class triplex_zipload
    class impedance_dump
    class vfd
    class pole
    class pole_configuration
    class pole_mount
    class building
    class industrial
    class agricultural
    class public_service
    class ductbank
    class zipload
    powerflow_object <|-- node
    powerflow_object <|-- link_
    node <|-- capacitor
    link_ <|-- fuse
    node <|-- meter
    link_ <|-- line
    line <|-- overhead_line
    line <|-- underground_line
    link_ <|-- transformer
    node <|-- load
    link_ <|-- regulator
    powerflow_object <|-- triplex_node
    triplex_node <|-- triplex_meter
    line <|-- triplex_line
    link_ <|-- switch
    node <|-- substation
    load <|-- pqload
    link_ <|-- series_reactor
    node <|-- motor
    switch <|-- recloser
    switch <|-- sectionalizer
    triplex_node <|-- triplex_load
    triplex_load <|-- triplex_zipload
    link_ <|-- vfd
    load <|-- building
    load <|-- industrial
    load <|-- agricultural
    load <|-- public_service
    load <|-- zipload
    node ..> node : reference_bus topological_parent
    link_ ..> node : from to
    capacitor ..> node : remote_sense remote_sense_B
    capacitor ..> link_ : remote_sense remote_sense_B
    line ..> line_configuration : configuration
    underground_line ..> ductbank : ductbank
    line_configuration ..> overhead_line_conductor : conductor_A conductor_B conductor_C conductor_N
    line_configuration ..> underground_line_conductor : conductor_A conductor_B conductor_C conductor_N
    line_configuration ..> line_spacing : spacing
    transformer ..> transformer_configuration : configuration
    regulator ..> regulator_configuration : configuration
    regulator ..> node : sense_node
    triplex_node ..> node : reference_bus topological_parent
    triplex_line ..> triplex_line_configuration : configuration
    triplex_line_configuration ..> triplex_line_conductor : conductor_1 conductor_2 conductor_N
    triplex_line_configuration ..> line_spacing : spacing
    restoration ..> node : source_vertex
    restoration ..> link_ : faulted_section
    volt_var_control ..> link_ : substation_link
    pole ..> pole_configuration : configuration
    pole_mount ..> link_ : equipment
```

## Nodes

Classes derived from `node` and `triplex_node`.

```mermaid
classDiagram
    direction LR
    class node {
        enumeration bustype
        set busflags
        object~node~ reference_bus
        double maximum_voltage_error [V]
        complex voltage_A [V]
        complex voltage_B [V]
        complex voltage_C [V]
        complex voltage_AB [V]
        complex voltage_BC [V]
        complex voltage_CA [V]
        complex current_A [A]
        complex current_B [A]
        complex current_C [A]
        complex power_A [VA]
        complex power_B [VA]
        complex power_C [VA]
        complex shunt_A [S]
        complex shunt_B [S]
        complex shunt_C [S]
        complex prerotated_current_A [A]
        complex prerotated_current_B [A]
        complex prerotated_current_C [A]
        complex current_AB [A]
        complex current_BC [A]
        complex current_CA [A]
        complex current_AN [A]
        complex current_BN [A]
        complex current_CN [A]
        complex power_AB [VA]
        complex power_BC [VA]
        complex power_CA [VA]
        complex power_AN [VA]
        complex power_BN [VA]
        complex power_CN [VA]
        complex shunt_AB [S]
        complex shunt_BC [S]
        complex shunt_CA [S]
        complex shunt_AN [S]
        complex shunt_BN [S]
        complex shunt_CN [S]
        double mean_repair_time [s]
        enumeration frequency_measure_type
        double sfm_Tf [s]
        double pll_Kp [pu]
        double pll_Ki [pu]
        double measured_angle_A [rad]
        double measured_frequency_A [Hz]
        double measured_angle_B [rad]
        double measured_frequency_B [Hz]
        double measured_angle_C [rad]
        double measured_frequency_C [Hz]
        double measured_frequency [Hz]
        enumeration service_status
        double service_status_double
        double previous_uptime [min]
        double current_uptime [min]
        bool Norton_dynamic
        bool generator_dynamic
        bool reset_disabled_island_state
        bool GFA_enable
        double GFA_freq_low_trip [Hz]
        double GFA_freq_high_trip [Hz]
        double GFA_volt_low_trip [pu]
        double GFA_volt_high_trip [pu]
        double GFA_reconnect_time [s]
        double GFA_freq_disconnect_time [s]
        double GFA_volt_disconnect_time [s]
        bool GFA_status
        enumeration GFA_trip_method
        object~node~ topological_parent
        double voltage_violation_threshold [pu]
        double undervoltage_violation_threshold [pu]
        double overvoltage_violation_threshold [pu]
        double voltage_fluctuation_threshold [pu]
        complex DER_value [VA]
    }
    class capacitor {
        set pt_phase
        set phases_connected
        enumeration switchA
        enumeration switchB
        enumeration switchC
        enumeration control
        double cap_A_switch_count
        double cap_B_switch_count
        double cap_C_switch_count
        double voltage_set_high [V]
        double voltage_set_low [V]
        double VAr_set_high [VAr]
        double VAr_set_low [VAr]
        double current_set_low [A]
        double current_set_high [A]
        double capacitor_A [VAr]
        double capacitor_B [VAr]
        double capacitor_C [VAr]
        double cap_nominal_voltage [V]
        double time_delay [s]
        double dwell_time [s]
        double lockout_time [s]
        object remote_sense
        object remote_sense_B
        enumeration control_level
    }
    class meter {
        double measured_real_energy [Wh]
        double measured_real_energy_delta [Wh]
        double measured_reactive_energy [VAh]
        double measured_reactive_energy_delta [VAh]
        double measured_energy_delta_timestep [s]
        complex measured_power [VA]
        complex measured_power_A [VA]
        complex measured_power_B [VA]
        complex measured_power_C [VA]
        double measured_demand [W]
        double measured_real_power [W]
        double measured_reactive_power [VAr]
        complex meter_power_consumption [VA]
        complex measured_voltage_A [V]
        complex measured_voltage_B [V]
        complex measured_voltage_C [V]
        complex measured_voltage_AB [V]
        complex measured_voltage_BC [V]
        complex measured_voltage_CA [V]
        double measured_real_max_voltage_in_interval_A
        double measured_real_max_voltage_in_interval_B
        double measured_real_max_voltage_in_interval_C
        double measured_reactive_max_voltage_in_interval_A
        double measured_reactive_max_voltage_in_interval_B
        double measured_reactive_max_voltage_in_interval_C
        double measured_real_max_voltage_in_interval_AB
        double measured_real_max_voltage_in_interval_BC
        double measured_real_max_voltage_in_interval_CA
        double measured_reactive_max_voltage_in_interval_AB
        double measured_reactive_max_voltage_in_interval_BC
        double measured_reactive_max_voltage_in_interval_CA
        double measured_real_min_voltage_in_interval_A
        double measured_real_min_voltage_in_interval_B
        double measured_real_min_voltage_in_interval_C
        double measured_reactive_min_voltage_in_interval_A
        double measured_reactive_min_voltage_in_interval_B
        double measured_reactive_min_voltage_in_interval_C
        double measured_real_min_voltage_in_interval_AB
        double measured_real_min_voltage_in_interval_BC
        double measured_real_min_voltage_in_interval_CA
        double measured_reactive_min_voltage_in_interval_AB
        double measured_reactive_min_voltage_in_interval_BC
        double measured_reactive_min_voltage_in_interval_CA
        double measured_avg_voltage_mag_in_interval_A
        double measured_avg_voltage_mag_in_interval_B
        double measured_avg_voltage_mag_in_interval_C
        double measured_avg_voltage_mag_in_interval_AB
        double measured_avg_voltage_mag_in_interval_BC
        double measured_avg_voltage_mag_in_interval_CA
        complex measured_current_A [A]
        complex measured_current_B [A]
        complex measured_current_C [A]
        bool customer_interrupted
        bool customer_interrupted_secondary
        double monthly_bill [$]
        double previous_monthly_bill [$]
        double previous_monthly_energy [kWh]
        double monthly_fee [$]
        double monthly_energy [kWh]
        enumeration bill_mode
        object~market.auction~ power_market
        int32 bill_day
        double price [$/kWh]
        double price_base [$/kWh]
        double first_tier_price [$/kWh]
        double first_tier_energy [kWh]
        double second_tier_price [$/kWh]
        double second_tier_energy [kWh]
        double third_tier_price [$/kWh]
        double third_tier_energy [kWh]
        enumeration service_level
    }
    class load {
        enumeration load_class
        complex constant_power_A [VA]
        complex constant_power_B [VA]
        complex constant_power_C [VA]
        double constant_power_A_real [W]
        double constant_power_B_real [W]
        double constant_power_C_real [W]
        double constant_power_A_reac [VAr]
        double constant_power_B_reac [VAr]
        double constant_power_C_reac [VAr]
        complex constant_current_A [A]
        complex constant_current_B [A]
        complex constant_current_C [A]
        double constant_current_A_real [A]
        double constant_current_B_real [A]
        double constant_current_C_real [A]
        double constant_current_A_reac [A]
        double constant_current_B_reac [A]
        double constant_current_C_reac [A]
        complex constant_impedance_A [Ohm]
        complex constant_impedance_B [Ohm]
        complex constant_impedance_C [Ohm]
        double constant_impedance_A_real [Ohm]
        double constant_impedance_B_real [Ohm]
        double constant_impedance_C_real [Ohm]
        double constant_impedance_A_reac [Ohm]
        double constant_impedance_B_reac [Ohm]
        double constant_impedance_C_reac [Ohm]
        complex constant_power_AN [VA]
        complex constant_power_BN [VA]
        complex constant_power_CN [VA]
        double constant_power_AN_real [W]
        double constant_power_BN_real [W]
        double constant_power_CN_real [W]
        double constant_power_AN_reac [VAr]
        double constant_power_BN_reac [VAr]
        double constant_power_CN_reac [VAr]
        complex constant_current_AN [A]
        complex constant_current_BN [A]
        complex constant_current_CN [A]
        double constant_current_AN_real [A]
        double constant_current_BN_real [A]
        double constant_current_CN_real [A]
        double constant_current_AN_reac [A]
        double constant_current_BN_reac [A]
        double constant_current_CN_reac [A]
        complex constant_impedance_AN [Ohm]
        complex constant_impedance_BN [Ohm]
        complex constant_impedance_CN [Ohm]
        double constant_impedance_AN_real [Ohm]
        double constant_impedance_BN_real [Ohm]
        double constant_impedance_CN_real [Ohm]
        double constant_impedance_AN_reac [Ohm]
        double constant_impedance_BN_reac [Ohm]
        double constant_impedance_CN_reac [Ohm]
        complex constant_power_AB [VA]
        complex constant_power_BC [VA]
        complex constant_power_CA [VA]
        double constant_power_AB_real [W]
        double constant_power_BC_real [W]
        double constant_power_CA_real [W]
        double constant_power_AB_reac [VAr]
        double constant_power_BC_reac [VAr]
        double constant_power_CA_reac [VAr]
        complex constant_current_AB [A]
        complex constant_current_BC [A]
        complex constant_current_CA [A]
        double constant_current_AB_real [A]
        double constant_current_BC_real [A]
        double constant_current_CA_real [A]
        double constant_current_AB_reac [A]
        double constant_current_BC_reac [A]
        double constant_current_CA_reac [A]
        complex constant_impedance_AB [Ohm]
        complex constant_impedance_BC [Ohm]
        complex constant_impedance_CA [Ohm]
        double constant_impedance_AB_real [Ohm]
        double constant_impedance_BC_real [Ohm]
        double constant_impedance_CA_real [Ohm]
        double constant_impedance_AB_reac [Ohm]
        double constant_impedance_BC_reac [Ohm]
        double constant_impedance_CA_reac [Ohm]
        complex measured_voltage_A [V]
        complex measured_voltage_B [V]
        complex measured_voltage_C [V]
        complex measured_voltage_AB [V]
        complex measured_voltage_BC [V]
        complex measured_voltage_CA [V]
        bool phase_loss_protection
        double base_power_A [VA]
        double base_power_B [VA]
        double base_power_C [VA]
        double power_pf_A [pu]
        double current_pf_A [pu]
        double impedance_pf_A [pu]
        double power_pf_B [pu]
        double current_pf_B [pu]
        double impedance_pf_B [pu]
        double power_pf_C [pu]
        double current_pf_C [pu]
        double impedance_pf_C [pu]
        double power_fraction_A [pu]
        double current_fraction_A [pu]
        double impedance_fraction_A [pu]
        double power_fraction_B [pu]
        double current_fraction_B [pu]
        double impedance_fraction_B [pu]
        double power_fraction_C [pu]
        double current_fraction_C [pu]
        double impedance_fraction_C [pu]
    }
    class triplex_node {
        enumeration bustype
        set busflags
        object~node~ reference_bus
        double maximum_voltage_error [V]
        complex voltage_1 [V]
        complex voltage_2 [V]
        complex voltage_N [V]
        complex voltage_12 [V]
        complex voltage_1N [V]
        complex voltage_2N [V]
        complex prerotated_current_1 [A]
        complex prerotated_current_2 [A]
        complex prerotated_current_12 [A]
        complex residential_nominal_current_1 [A]
        complex residential_nominal_current_2 [A]
        complex residential_nominal_current_12 [A]
        double residential_nominal_current_1_real [A]
        double residential_nominal_current_1_imag [A]
        double residential_nominal_current_2_real [A]
        double residential_nominal_current_2_imag [A]
        double residential_nominal_current_12_real [A]
        double residential_nominal_current_12_imag [A]
        complex acc_temp_current_1 [A]
        complex acc_temp_current_2 [A]
        complex acc_temp_current_N [A]
        complex acc_temp_current_12 [A]
        complex acc_temp_power_1 [VA]
        complex acc_temp_power_2 [VA]
        complex acc_temp_power_12 [VA]
        complex acc_temp_shunt_1 [S]
        complex acc_temp_shunt_2 [S]
        complex acc_temp_shunt_12 [S]
        complex current_1 [A]
        complex current_2 [A]
        complex current_N [A]
        complex current_12 [A]
        complex power_1 [VA]
        complex power_2 [VA]
        complex power_12 [VA]
        complex shunt_1 [S]
        complex shunt_2 [S]
        complex shunt_12 [S]
        bool house_present
        bool reset_disabled_island_state
        bool GFA_enable
        double GFA_freq_low_trip [Hz]
        double GFA_freq_high_trip [Hz]
        double GFA_volt_low_trip [pu]
        double GFA_volt_high_trip [pu]
        double GFA_reconnect_time [s]
        double GFA_freq_disconnect_time [s]
        double GFA_volt_disconnect_time [s]
        bool GFA_status
        enumeration service_status
        double service_status_double
        double previous_uptime [min]
        double current_uptime [min]
        object~node~ topological_parent
        enumeration frequency_measure_type
        double sfm_Tf [s]
        double pll_Kp [pu]
        double pll_Ki [pu]
        double measured_angle_1 [rad]
        double measured_frequency_1 [Hz]
        double measured_angle_2 [rad]
        double measured_frequency_2 [Hz]
        double measured_angle_12 [rad]
        double measured_frequency_12 [Hz]
        double measured_frequency [Hz]
    }
    class triplex_meter {
        double measured_real_energy [Wh]
        double measured_real_energy_delta [Wh]
        double measured_reactive_energy [VAh]
        double measured_reactive_energy_delta [VAh]
        double measured_energy_delta_timestep [s]
        complex measured_power [VA]
        complex indiv_measured_power_1 [VA]
        complex indiv_measured_power_2 [VA]
        complex indiv_measured_power_N [VA]
        double measured_demand [W]
        double measured_real_power [W]
        double measured_reactive_power [VAr]
        complex meter_power_consumption [VA]
        complex measured_voltage_1 [V]
        complex measured_voltage_2 [V]
        complex measured_voltage_12 [V]
        complex measured_voltage_N [V]
        double measured_real_max_voltage_1_in_interval
        double measured_real_max_voltage_2_in_interval
        double measured_real_max_voltage_12_in_interval
        double measured_imag_max_voltage_1_in_interval
        double measured_imag_max_voltage_2_in_interval
        double measured_imag_max_voltage_12_in_interval
        double measured_real_min_voltage_1_in_interval
        double measured_real_min_voltage_2_in_interval
        double measured_real_min_voltage_12_in_interval
        double measured_imag_min_voltage_1_in_interval
        double measured_imag_min_voltage_2_in_interval
        double measured_imag_min_voltage_12_in_interval
        double measured_avg_voltage_mag_1_in_interval
        double measured_avg_voltage_mag_2_in_interval
        double measured_avg_voltage_mag_12_in_interval
        complex measured_current_1 [A]
        complex measured_current_2 [A]
        complex measured_current_N [A]
        bool customer_interrupted
        bool customer_interrupted_secondary
        double monthly_bill [$]
        double previous_monthly_bill [$]
        double previous_monthly_energy [kWh]
        double monthly_fee [$]
        double monthly_energy [kWh]
        enumeration bill_mode
        object~market.auction~ power_market
        int32 bill_day
        double price [$/kWh]
        double price_base [$/kWh]
        double first_tier_price [$/kWh]
        double first_tier_energy [kWh]
        double second_tier_price [$/kWh]
        double second_tier_energy [kWh]
        double third_tier_price [$/kWh]
        double third_tier_energy [kWh]
        enumeration service_level
    }
    class substation {
        complex zero_sequence_voltage [V]
        complex positive_sequence_voltage [V]
        complex negative_sequence_voltage [V]
        double base_power [VA]
        double power_convergence_value [VA]
        enumeration reference_phase
        complex transmission_level_constant_power_load [VA]
        complex transmission_level_constant_current_load [A]
        complex transmission_level_constant_impedance_load [Ohm]
        complex distribution_load [VA]
        complex distribution_power_A [VA]
        complex distribution_power_B [VA]
        complex distribution_power_C [VA]
        complex distribution_voltage_A [V]
        complex distribution_voltage_B [V]
        complex distribution_voltage_C [V]
        complex distribution_voltage_AB [V]
        complex distribution_voltage_BC [V]
        complex distribution_voltage_CA [V]
        complex distribution_current_A [A]
        complex distribution_current_B [A]
        complex distribution_current_C [A]
        double distribution_real_energy [Wh]
    }
    class pqload {
        object~climate.climate~ weather
        double T_nominal [degF]
        double Zp_T [ohm/degF]
        double Zp_H [ohm/%]
        double Zp_S [ohm*h/Btu]
        double Zp_W [ohm/mph]
        double Zp_R [ohm*h/in]
        double Zp [ohm]
        double Zq_T [F/degF]
        double Zq_H [F/%]
        double Zq_S [F*h/Btu]
        double Zq_W [F/mph]
        double Zq_R [F*h/in]
        double Zq [F]
        double Im_T [A/degF]
        double Im_H [A/%]
        double Im_S [A*h/Btu]
        double Im_W [A/mph]
        double Im_R [A*h/in]
        double Im [A]
        double Ia_T [deg/degF]
        double Ia_H [deg/%]
        double Ia_S [deg*h/Btu]
        double Ia_W [deg/mph]
        double Ia_R [deg*h/in]
        double Ia [deg]
        double Pp_T [W/degF]
        double Pp_H [W/%]
        double Pp_S [W*h/Btu]
        double Pp_W [W/mph]
        double Pp_R [W*h/in]
        double Pp [W]
        double Pq_T [VAr/degF]
        double Pq_H [VAr/%]
        double Pq_S [VAr*h/Btu]
        double Pq_W [VAr/mph]
        double Pq_R [VAr*h/in]
        double Pq [VAr]
        double input_temp [degF]
        double input_humid [%]
        double input_solar [Btu/h]
        double input_wind [mph]
        double input_rain [in/h]
        double output_imped_p [Ohm]
        double output_imped_q [Ohm]
        double output_current_m [A]
        double output_current_a [deg]
        double output_power_p [W]
        double output_power_q [VAr]
        complex output_impedance [ohm]
        complex output_current [A]
        complex output_power [VA]
    }
    class motor {
        double base_power [W]
        double n
        double Rds [ohm]
        double Rqs [ohm]
        double Rr [ohm]
        double Xm [ohm]
        double Xr [ohm]
        double Xc_run [ohm]
        double Xc_start [ohm]
        double Xd_prime [ohm]
        double Xq_prime [ohm]
        double A_sat
        double b_sat
        double H
        double To_prime [s]
        double capacitor_speed [%]
        double trip_time [s]
        double reconnect_time [s]
        double mechanical_torque
        double iteration_count
        double delta_mode_voltage_trigger [%]
        double delta_mode_rotor_speed_trigger [%]
        double delta_mode_voltage_exit [%]
        double delta_mode_rotor_speed_exit [%]
        double maximum_speed_error
        double wr
        enumeration motor_status
        int32 motor_status_number
        enumeration motor_override
        enumeration motor_operation_type
        enumeration triplex_connection_type
        double wb [rad/s]
        double ws
        complex psi_b
        complex psi_f
        complex psi_dr
        complex psi_qr
        complex Ids
        complex Iqs
        complex If
        complex Ib
        complex Is
        complex Ss
        double electrical_torque
        complex Vs
        bool motor_trip
        double trip
        double reconnect
        double rs [pu]
        double rr [pu]
        double lm [pu]
        double lls [pu]
        double llr [pu]
        double TPIM_rated_mechanical_Load_torque
        double friction_coefficient
        enumeration TPIM_initial_status
        double wsyn
        complex phips
        complex phins_cj
        complex phipr
        complex phinr_cj
        double omgr0
        double TL
        complex Ias
        complex Ibs
        complex Ics
        complex Smt
        complex Vas
        complex Vbs
        complex Vcs
        complex Ips
        complex Ipr
        complex Ins_cj
        complex Inr_cj
        double Ls
        double Lr
        double sigma1
        double sigma2
    }
    class triplex_load {
        enumeration load_class
        complex constant_power_1 [VA]
        complex constant_power_2 [VA]
        complex constant_power_12 [VA]
        double constant_power_1_real [W]
        double constant_power_2_real [W]
        double constant_power_12_real [W]
        double constant_power_1_reac [VAr]
        double constant_power_2_reac [VAr]
        double constant_power_12_reac [VAr]
        complex constant_current_1 [A]
        complex constant_current_2 [A]
        complex constant_current_12 [A]
        double constant_current_1_real [A]
        double constant_current_2_real [A]
        double constant_current_12_real [A]
        double constant_current_1_reac [A]
        double constant_current_2_reac [A]
        double constant_current_12_reac [A]
        complex constant_impedance_1 [Ohm]
        complex constant_impedance_2 [Ohm]
        complex constant_impedance_12 [Ohm]
        double constant_impedance_1_real [Ohm]
        double constant_impedance_2_real [Ohm]
        double constant_impedance_12_real [Ohm]
        double constant_impedance_1_reac [Ohm]
        double constant_impedance_2_reac [Ohm]
        double constant_impedance_12_reac [Ohm]
        complex measured_voltage_1 [V]
        complex measured_voltage_2 [V]
        complex measured_voltage_12 [V]
        double base_power_1 [VA]
        double base_power_2 [VA]
        double base_power_12 [VA]
        double power_pf_1 [pu]
        double current_pf_1 [pu]
        double impedance_pf_1 [pu]
        double power_pf_2 [pu]
        double current_pf_2 [pu]
        double impedance_pf_2 [pu]
        double power_pf_12 [pu]
        double current_pf_12 [pu]
        double impedance_pf_12 [pu]
        double power_fraction_1 [pu]
        double current_fraction_1 [pu]
        double impedance_fraction_1 [pu]
        double power_fraction_2 [pu]
        double current_fraction_2 [pu]
        double impedance_fraction_2 [pu]
        double power_fraction_12 [pu]
        double current_fraction_12 [pu]
        double impedance_fraction_12 [pu]
    }
    class triplex_zipload {
        char32 load_type
        object~climate.climate~ weather
        double Theat [degF]
        double Tcool [degF]
        double Pz_H [W/degF]
        double Pz_C [W/degF]
        double Pz_S [m^2]
        double Pz_W [W/mph]
        double Pz_R [W*h/in]
        double Pz [W]
        double Qz_H [VAr/degF]
        double Qz_C [VAr/degF]
        double Qz_S [VAr*h/Btu]
        double Qz_W [VAr/mph]
        double Qz_R [VAr*h/in]
        double Qz [VAr]
        double Pi_H [W/degF]
        double Pi_C [W/degF]
        double Pi_S [m^2]
        double Pi_W [W/mph]
        double Pi_R [W*h/in]
        double Pi [W]
        double Qi_H [VAr/degF]
        double Qi_C [VAr/degF]
        double Qi_S [m^2]
        double Qi_W [VAr/mph]
        double Qi_R [VAr*h/in]
        double Qi [VAr]
        double Pp_H [W/degF]
        double Pp_C [W/degF]
        double Pp_S [m^2]
        double Pp_W [W/mph]
        double Pp_R [W*h/in]
        double Pp [W]
        double Qp_H [VAr/degF]
        double Qp_C [VAr/degF]
        double Qp_S [m^2]
        double Qp_W [VAr/mph]
        double Qp_R [VAr*h/in]
        double Qp [VAr]
        double scalar [pu.W]
        double H [degF]
        double C [degF]
        double S [kW]
        double W [mph]
        double R [in/h]
        complex Z [ohm]
        complex I [A]
        complex P [VA]
        char1024 schedule
    }
    class building {
        double dt [s]
        double TA [degC]
        double TM [degC]
        double M [pu]
        double ES [J]
        double UA [W/K]
        double CA [J/K]
        double UI [W/K]
        double CM [J/K]
        double UM [W/K]
        double TH [degC]
        double TC [degC]
        double DF [pu]
        double QH [W]
        double QE [W/m^2]
        double QG [W/m^2]
        double QO [W/unit]
        double QV [W/unit]
        double SA [m^2]
        double PV [m^2]
        double BS [J]
        double PX [W]
        double PG [W]
        double K [pu]
        enumeration IC
        double TO [degC]
        double EU [unit]
        double NG [unit]
        double NH [unit]
        double QS [W/m^2]
        double TS [degC]
        double PZM [pu]
        double PPM [pu]
        double QPM [pu]
        double PZE [pu]
        double PIE [pu]
        double PPE [pu]
        double QZE [pu]
        double QIE [pu]
        double QPE [pu]
        double PPH [pu]
        double QPH [pu]
        double measured_real_power [W]
        double measured_reactive_power [VAr]
        double measured_real_energy [Wh]
        double measured_real_energy_delta [Wh]
        double measured_reactive_energy [Wh]
        double measured_reactive_energy_delta [Wh]
        double measured_energy_delta_timestep [s]
        double measured_demand [W]
        double measured_demand_timestep [s]
        double measured_resource_power [W]
        char256 temperature_source
        char256 solar_source
        char256 cooling_design
        char256 heating_design
        char32 building_type
        double floor_area [m^2]
        double electric_gain_fraction [pu]
        double gas_gain_fraction [pu]
        double electrification_fraction [pu]
        double electrification_efficiency [pu]
        int32 occupancy
        bool electric_heat
    }
    class industrial {
        char32 industry_code
        method schedule
        double P0 [W]
        double Pz [pu]
        double Pi [pu]
        double Ma [pu]
        double Mb [pu]
        double Mc [pu]
        double Md [pu]
        double Pe [pu]
        double measured_real_power [W]
        double measured_reactive_power [VAr]
        double measured_real_energy [Wh]
        double measured_real_energy_delta [Wh]
        double measured_reactive_energy [Wh]
        double measured_reactive_energy_delta [Wh]
        double measured_energy_delta_timestep [s]
        double measured_demand [W]
        double measured_demand_timestep [s]
    }
    class agricultural {
        method schedule
        double P0 [W]
        char256 sensitivity_source
        double sensitivity_base
        double sensitivity_value
        double Pz [pu]
        double Pi [pu]
        double Ma [pu]
        double Mb [pu]
        double Mc [pu]
        double Md [pu]
        double Pe [pu]
        double Pf [pu]
        double measured_real_power [W]
        double measured_reactive_power [VAr]
        double measured_real_energy [Wh]
        double measured_real_energy_delta [Wh]
        double measured_reactive_energy [Wh]
        double measured_reactive_energy_delta [Wh]
        double measured_energy_delta_timestep [s]
        double measured_demand [W]
        double measured_demand_timestep [s]
    }
    class public_service {
        method schedule
        double P0 [W]
        char256 threshold_source
        double threshold_value
        bool threshold_invert
        double Pz [pu]
        double Pi [pu]
        double Ma [pu]
        double Mb [pu]
        double Mc [pu]
        double Md [pu]
        double Pe [pu]
        double Pf [pu]
        double measured_real_power [W]
        double measured_reactive_power [VAr]
        double measured_real_energy [Wh]
        double measured_real_energy_delta [Wh]
        double measured_reactive_energy [Wh]
        double measured_reactive_energy_delta [Wh]
        double measured_energy_delta_timestep [s]
        double measured_demand [W]
        double measured_demand_timestep [s]
    }
    class zipload {
        char32 load_type
        object~climate.climate~ weather
        double Theat [degF]
        double Tcool [degF]
        double Pz_H [W/degF]
        double Pz_C [W/degF]
        double Pz_S [m^2]
        double Pz_W [W/mph]
        double Pz_R [W*h/in]
        double Pz [W]
        double Qz_H [VAr/degF]
        double Qz_C [VAr/degF]
        double Qz_S [VAr*h/Btu]
        double Qz_W [VAr/mph]
        double Qz_R [VAr*h/in]
        double Qz [VAr]
        double Pi_H [W/degF]
        double Pi_C [W/degF]
        double Pi_S [m^2]
        double Pi_W [W/mph]
        double Pi_R [W*h/in]
        double Pi [W]
        double Qi_H [VAr/degF]
        double Qi_C [VAr/degF]
        double Qi_S [m^2]
        double Qi_W [VAr/mph]
        double Qi_R [VAr*h/in]
        double Qi [VAr]
        double Pp_H [W/degF]
        double Pp_C [W/degF]
        double Pp_S [m^2]
        double Pp_W [W/mph]
        double Pp_R [W*h/in]
        double Pp [W]
        double Qp_H [VAr/degF]
        double Qp_C [VAr/degF]
        double Qp_S [m^2]
        double Qp_W [VAr/mph]
        double Qp_R [VAr*h/in]
        double Qp [VAr]
        double scalar [pu.W]
        double H [degF]
        double C [degF]
        double S [kW]
        double W [mph]
        double R [in/h]
        complex Z [ohm]
        complex I [A]
        complex P [VA]
        char1024 schedule
    }
    class powerflow_object
    powerflow_object <|-- node
    node <|-- capacitor
    node <|-- meter
    node <|-- load
    powerflow_object <|-- triplex_node
    triplex_node <|-- triplex_meter
    node <|-- substation
    load <|-- pqload
    node <|-- motor
    triplex_node <|-- triplex_load
    triplex_load <|-- triplex_zipload
    load <|-- building
    load <|-- industrial
    load <|-- agricultural
    load <|-- public_service
    load <|-- zipload
    node ..> node : reference_bus topological_parent
    capacitor ..> node : remote_sense remote_sense_B
    triplex_node ..> node : reference_bus topological_parent
```

## Links

`powerflow_object` and the classes derived from `link`.

```mermaid
classDiagram
    direction LR
    class powerflow_object {
        set phases
        double nominal_voltage [V]
        set violation_detected
    }
    class link_["link"] {
        enumeration status
        object~node~ from
        object~node~ to
        complex power_in [VA]
        complex power_out [VA]
        double power_out_real [W]
        complex power_losses [VA]
        complex power_in_A [VA]
        complex power_in_B [VA]
        complex power_in_C [VA]
        complex power_out_A [VA]
        complex power_out_B [VA]
        complex power_out_C [VA]
        complex power_losses_A [VA]
        complex power_losses_B [VA]
        complex power_losses_C [VA]
        complex current_out_A [A]
        complex current_out_B [A]
        complex current_out_C [A]
        complex current_in_A [A]
        complex current_in_B [A]
        complex current_in_C [A]
        complex fault_current_in_A [A]
        complex fault_current_in_B [A]
        complex fault_current_in_C [A]
        complex fault_current_out_A [A]
        complex fault_current_out_B [A]
        complex fault_current_out_C [A]
        complex fault_voltage_A [A]
        complex fault_voltage_B [A]
        complex fault_voltage_C [A]
        set flow_direction
        double mean_repair_time [s]
        double continuous_rating [A]
        double emergency_rating [A]
        double inrush_convergence_value [V]
        double violation_rating [A]
    }
    class fuse {
        enumeration phase_A_status
        enumeration phase_B_status
        enumeration phase_C_status
        enumeration repair_dist_type
        double current_limit [A]
        double mean_replacement_time [s]
        double fuse_resistance [Ohm]
    }
    class line {
        object~line_configuration~ configuration
        double length [ft]
    }
    class overhead_line {
        double ice_thickness [in]
        bool is_covered
    }
    class underground_line {
        object~ductbank~ ductbank
    }
    class transformer {
        object~transformer_configuration~ configuration
        object~climate.climate~ climate
        double ambient_temperature [degC]
        double top_oil_hot_spot_temperature [degC]
        double winding_hot_spot_temperature [degC]
        double percent_loss_of_life
        double aging_constant
        bool use_thermal_model
        double transformer_replacement_count
        double aging_granularity [s]
        double phase_A_primary_flux_value [Wb]
        double phase_B_primary_flux_value [Wb]
        double phase_C_primary_flux_value [Wb]
        double phase_A_secondary_flux_value [Wb]
        double phase_B_secondary_flux_value [Wb]
        double phase_C_secondary_flux_value [Wb]
        double degradation_factor [pu]
    }
    class regulator {
        object~regulator_configuration~ configuration
        int16 tap_A
        int16 tap_B
        int16 tap_C
        double tap_A_change_count
        double tap_B_change_count
        double tap_C_change_count
        object~node~ sense_node
        double regulator_resistance [Ohm]
    }
    class triplex_line {
        object~triplex_line_configuration~ configuration
        double length [ft]
    }
    class switch {
        enumeration phase_A_state
        enumeration phase_B_state
        enumeration phase_C_state
        enumeration operating_mode
        complex switch_impedance [Ohm]
        double switch_resistance [Ohm]
        double switch_reactance [Ohm]
    }
    class series_reactor {
        complex phase_A_impedance [Ohm]
        double phase_A_resistance [Ohm]
        double phase_A_reactance [Ohm]
        complex phase_B_impedance [Ohm]
        double phase_B_resistance [Ohm]
        double phase_B_reactance [Ohm]
        complex phase_C_impedance [Ohm]
        double phase_C_resistance [Ohm]
        double phase_C_reactance [Ohm]
        double rated_current_limit [A]
    }
    class recloser {
        double retry_time [s]
        double max_number_of_tries
        double number_of_tries
    }
    class sectionalizer {
    }
    class vfd {
        double rated_motor_speed [1/min]
        double desired_motor_speed [1/min]
        double motor_poles
        double rated_output_voltage [V]
        double rated_horse_power [hp]
        double nominal_output_frequency [Hz]
        double desired_output_frequency [Hz]
        double current_output_frequency [Hz]
        double efficiency [%]
        double stable_time [s]
        enumeration vfd_state
    }
    powerflow_object <|-- link_
    link_ <|-- fuse
    link_ <|-- line
    line <|-- overhead_line
    line <|-- underground_line
    link_ <|-- transformer
    link_ <|-- regulator
    line <|-- triplex_line
    link_ <|-- switch
    link_ <|-- series_reactor
    switch <|-- recloser
    switch <|-- sectionalizer
    link_ <|-- vfd
```

## Other classes

Library, control, measurement, and output classes.

```mermaid
classDiagram
    direction LR
    class powerflow_library {
        <<abstract>>
    }
    class line_sensor {
        enumeration measured_phase
        complex measured_voltage [V]
        complex measured_current [A]
        complex measured_power [VA]
        double location [ft]
        double_array covariance
    }
    class line_spacing {
        double distance_AB [ft]
        double distance_BC [ft]
        double distance_AC [ft]
        double distance_AN [ft]
        double distance_BN [ft]
        double distance_CN [ft]
        double distance_AE [ft]
        double distance_BE [ft]
        double distance_CE [ft]
        double distance_NE [ft]
    }
    class overhead_line_conductor {
        double geometric_mean_radius [ft]
        double resistance [Ohm/mile]
        double diameter [in]
        double rating.summer.continuous [A]
        double rating.summer.emergency [A]
        double rating.winter.continuous [A]
        double rating.winter.emergency [A]
        double weight [lb/ft]
        double strength [lb]
    }
    class underground_line_conductor {
        double outer_diameter [in]
        double conductor_gmr [ft]
        double conductor_diameter [in]
        double conductor_resistance [Ohm/mile]
        double neutral_gmr [ft]
        double neutral_diameter [in]
        double neutral_resistance [Ohm/mile]
        int16 neutral_strands
        double shield_thickness [in]
        double shield_diameter [in]
        double insulation_relative_permitivitty [unit]
        double shield_gmr [ft]
        double shield_resistance [Ohm/mile]
        double rating.summer.continuous [A]
        double rating.summer.emergency [A]
        double rating.winter.continuous [A]
        double rating.winter.emergency [A]
        double insulation_R [K/W]
    }
    class line_configuration {
        object conductor_A
        object conductor_B
        object conductor_C
        object conductor_N
        object~line_spacing~ spacing
        complex z11 [Ohm/mile]
        complex z12 [Ohm/mile]
        complex z13 [Ohm/mile]
        complex z21 [Ohm/mile]
        complex z22 [Ohm/mile]
        complex z23 [Ohm/mile]
        complex z31 [Ohm/mile]
        complex z32 [Ohm/mile]
        complex z33 [Ohm/mile]
        double c11 [nF/mile]
        double c12 [nF/mile]
        double c13 [nF/mile]
        double c21 [nF/mile]
        double c22 [nF/mile]
        double c23 [nF/mile]
        double c31 [nF/mile]
        double c32 [nF/mile]
        double c33 [nF/mile]
        double rating.summer.continuous [A]
        double rating.summer.emergency [A]
        double rating.winter.continuous [A]
        double rating.winter.emergency [A]
    }
    class transformer_configuration {
        enumeration connect_type
        enumeration install_type
        enumeration coolant_type
        enumeration cooling_type
        double primary_voltage [V]
        double secondary_voltage [V]
        double power_rating [kVA]
        double powerA_rating [kVA]
        double powerB_rating [kVA]
        double powerC_rating [kVA]
        double powerN_rating [kVA]
        double resistance [pu.Ohm]
        double reactance [pu.Ohm]
        complex impedance [pu.Ohm]
        double resistance1 [pu.Ohm]
        double reactance1 [pu.Ohm]
        complex impedance1 [pu.Ohm]
        double resistance2 [pu.Ohm]
        double reactance2 [pu.Ohm]
        complex impedance2 [pu.Ohm]
        double shunt_resistance [pu.Ohm]
        double shunt_reactance [pu.Ohm]
        complex shunt_impedance [pu.Ohm]
        double core_coil_weight [lb]
        double tank_fittings_weight [lb]
        double oil_volume [gal]
        double rated_winding_time_constant [h]
        double rated_winding_hot_spot_rise [degC]
        double rated_top_oil_rise [degC]
        double no_load_loss [pu]
        double full_load_loss [pu]
        double reactance_resistance_ratio
        double installed_insulation_life [h]
        enumeration magnetization_location
        bool inrush_saturation_enabled
        double L_A [pu]
        double phi_K [pu]
        double phi_M [pu]
        double I_M [pu]
        double T_D
    }
    class regulator_configuration {
        enumeration connect_type
        double band_center [V]
        double band_width [V]
        double time_delay [s]
        double dwell_time [s]
        int16 raise_taps
        int16 lower_taps
        double current_transducer_ratio [pu]
        double power_transducer_ratio [pu]
        double compensator_r_setting_A [V]
        double compensator_r_setting_B [V]
        double compensator_r_setting_C [V]
        double compensator_x_setting_A [V]
        double compensator_x_setting_B [V]
        double compensator_x_setting_C [V]
        set CT_phase
        set PT_phase
        double regulation [%]
        enumeration control_level
        enumeration Control
        enumeration reverse_flow_control
        enumeration Type
        int16 tap_pos_A
        int16 tap_pos_B
        int16 tap_pos_C
    }
    class triplex_line_configuration {
        object~triplex_line_conductor~ conductor_1
        object~triplex_line_conductor~ conductor_2
        object~triplex_line_conductor~ conductor_N
        double insulation_thickness [in]
        double diameter [in]
        object~line_spacing~ spacing
        complex z11 [Ohm/mile]
        complex z12 [Ohm/mile]
        complex z21 [Ohm/mile]
        complex z22 [Ohm/mile]
        double rating.summer.continuous [A]
        double rating.summer.emergency [A]
        double rating.winter.continuous [A]
        double rating.winter.emergency [A]
    }
    class triplex_line_conductor {
        double resistance [Ohm/mile]
        double geometric_mean_radius [ft]
        double rating.summer.continuous [A]
        double rating.summer.emergency [A]
        double rating.winter.continuous [A]
        double rating.winter.emergency [A]
    }
    class switch_coordinator {
        enumeration status
        method arm
        method disarm
        method connect
        set armed
    }
    class voltdump {
        char32 group
        timestamp runtime
        char256 filename
        int32 runcount
        int32 maxcount
        enumeration mode
        char8 filemode
        int32 version
        double interval [s]
    }
    class restoration {
        int32 reconfig_attempts
        int32 reconfig_iteration_limit
        object~node~ source_vertex
        object~link~ faulted_section
        char1024 feeder_power_limit
        char1024 feeder_power_links
        char1024 feeder_vertex_list
        char1024 microgrid_power_limit
        char1024 microgrid_power_links
        char1024 microgrid_vertex_list
        double lower_voltage_limit [pu]
        double upper_voltage_limit [pu]
        char1024 output_filename
        bool generate_all_scenarios
    }
    class frequency_gen {
        enumeration Frequency_Mode
        double Frequency [Hz]
        double FreqChange [Hz/s]
        double Deadband [Hz]
        double Tolerance [%]
        double M [pu.s]
        double D [%]
        double Rated_power [W]
        double Gen_power [W]
        double Load_power [W]
        double Gov_delay [s]
        double Ramp_rate [W/s]
        double Low_Freq_OI [Hz]
        double High_Freq_OI [Hz]
        double avg24 [Hz]
        double std24 [Hz]
        double avg168 [Hz]
        double std168 [Hz]
        int32 Num_Resp_Eqs
    }
    class volt_var_control {
        enumeration control_method
        double capacitor_delay [s]
        double regulator_delay [s]
        double desired_pf
        double d_max
        double d_min
        object~link~ substation_link
        set pf_phase
        char1024 regulator_list
        char1024 capacitor_list
        char1024 voltage_measurements
        char1024 minimum_voltages
        char1024 maximum_voltages
        char1024 desired_voltages
        char1024 max_vdrop
        char1024 high_load_deadband
        char1024 low_load_deadband
        bool pf_signed
    }
    class fault_check {
        enumeration check_mode
        char1024 output_filename
        bool reliability_mode
        bool strictly_radial
        bool full_output_file
        bool grid_association
        object~reliability.eventgen~ eventgen_object
    }
    class billdump {
        char32 group
        timestamp runtime
        char256 filename
        int32 runcount
        enumeration meter_type
    }
    class power_metrics {
        double SAIFI
        double SAIFI_int
        double SAIDI
        double SAIDI_int
        double CAIDI
        double CAIDI_int
        double ASAI
        double ASAI_int
        double MAIFI
        double MAIFI_int
        double base_time_value [s]
    }
    class currdump {
        char32 group
        timestamp runtime
        char256 filename
        int32 runcount
        int32 maxcount
        enumeration mode
        char8 filemode
        int32 version
        double interval [s]
    }
    class emissions {
        double Nuclear_Order
        double Hydroelectric_Order
        double Solarthermal_Order
        double Biomass_Order
        double Wind_Order
        double Coal_Order
        double Naturalgas_Order
        double Geothermal_Order
        double Petroleum_Order
        double Naturalgas_Max_Out [kWh]
        double Coal_Max_Out [kWh]
        double Biomass_Max_Out [kWh]
        double Geothermal_Max_Out [kWh]
        double Hydroelectric_Max_Out [kWh]
        double Nuclear_Max_Out [kWh]
        double Wind_Max_Out [kWh]
        double Petroleum_Max_Out [kWh]
        double Solarthermal_Max_Out [kWh]
        double Naturalgas_Out [kWh]
        double Coal_Out [kWh]
        double Biomass_Out [kWh]
        double Geothermal_Out [kWh]
        double Hydroelectric_Out [kWh]
        double Nuclear_Out [kWh]
        double Wind_Out [kWh]
        double Petroleum_Out [kWh]
        double Solarthermal_Out [kWh]
        double Naturalgas_Conv_Eff [Btu/kWh]
        double Coal_Conv_Eff [Btu/kWh]
        double Biomass_Conv_Eff [Btu/kWh]
        double Geothermal_Conv_Eff [Btu/kWh]
        double Hydroelectric_Conv_Eff [Btu/kWh]
        double Nuclear_Conv_Eff [Btu/kWh]
        double Wind_Conv_Eff [Btu/kWh]
        double Petroleum_Conv_Eff [Btu/kWh]
        double Solarthermal_Conv_Eff [Btu/kWh]
        double Naturalgas_CO2 [lb/Btu]
        double Coal_CO2 [lb/Btu]
        double Biomass_CO2 [lb/Btu]
        double Geothermal_CO2 [lb/Btu]
        double Hydroelectric_CO2 [lb/Btu]
        double Nuclear_CO2 [lb/Btu]
        double Wind_CO2 [lb/Btu]
        double Petroleum_CO2 [lb/Btu]
        double Solarthermal_CO2 [lb/Btu]
        double Naturalgas_SO2 [lb/Btu]
        double Coal_SO2 [lb/Btu]
        double Biomass_SO2 [lb/Btu]
        double Geothermal_SO2 [lb/Btu]
        double Hydroelectric_SO2 [lb/Btu]
        double Nuclear_SO2 [lb/Btu]
        double Wind_SO2 [lb/Btu]
        double Petroleum_SO2 [lb/Btu]
        double Solarthermal_SO2 [lb/Btu]
        double Naturalgas_NOx [lb/Btu]
        double Coal_NOx [lb/Btu]
        double Biomass_NOx [lb/Btu]
        double Geothermal_NOx [lb/Btu]
        double Hydroelectric_NOx [lb/Btu]
        double Nuclear_NOx [lb/Btu]
        double Wind_NOx [lb/Btu]
        double Petroleum_NOx [lb/Btu]
        double Solarthermal_NOx [lb/Btu]
        double Naturalgas_emissions_CO2 [lb]
        double Naturalgas_emissions_SO2 [lb]
        double Naturalgas_emissions_NOx [lb]
        double Coal_emissions_CO2 [lb]
        double Coal_emissions_SO2 [lb]
        double Coal_emissions_NOx [lb]
        double Biomass_emissions_CO2 [lb]
        double Biomass_emissions_SO2 [lb]
        double Biomass_emissions_NOx [lb]
        double Geothermal_emissions_CO2 [lb]
        double Geothermal_emissions_SO2 [lb]
        double Geothermal_emissions_NOx [lb]
        double Hydroelectric_emissions_CO2 [lb]
        double Hydroelectric_emissions_SO2 [lb]
        double Hydroelectric_emissions_NOx [lb]
        double Nuclear_emissions_CO2 [lb]
        double Nuclear_emissions_SO2 [lb]
        double Nuclear_emissions_NOx [lb]
        double Wind_emissions_CO2 [lb]
        double Wind_emissions_SO2 [lb]
        double Wind_emissions_NOx [lb]
        double Petroleum_emissions_CO2 [lb]
        double Petroleum_emissions_SO2 [lb]
        double Petroleum_emissions_NOx [lb]
        double Solarthermal_emissions_CO2 [lb]
        double Solarthermal_emissions_SO2 [lb]
        double Solarthermal_emissions_NOx [lb]
        double Total_emissions_CO2 [lb]
        double Total_emissions_SO2 [lb]
        double Total_emissions_NOx [lb]
        double Total_energy_out [kWh]
        double Region
        double cycle_interval [s]
    }
    class load_tracker {
        object target
        char256 target_property
        enumeration operation
        double full_scale
        double setpoint
        double deadband
        double damping
        double output
        double feedback
    }
    class impedance_dump {
        char32 group
        char256 filename
        timestamp runtime
        int32 runcount
    }
    class pole {
        enumeration status
        double tilt_angle [deg]
        double tilt_direction [deg]
        object~climate.climate~ weather
        object~pole_configuration~ configuration
        int32 install_year
        double repair_time [h]
        double wind_speed [m/s]
        double wind_direction [deg]
        double wind_gusts [m/s]
        double pole_stress [pu]
        double pole_stress_polynomial_a [ft*lb]
        double pole_stress_polynomial_b [ft*lb]
        double pole_stress_polynomial_c [ft*lb]
        double susceptibility [pu.s/m]
        double total_moment [ft*lb]
        double resisting_moment [ft*lb]
        double pole_moment [ft*lb]
        double pole_moment_per_wind [ft*lb]
        double equipment_moment [ft*lb]
        double equipment_weight [ft*lb]
        double equipment_moment_nowind [ft*lb]
        double critical_wind_speed [m/s]
        double wire_weight [ft*lb]
        double wire_moment_x [ft*lb]
        double wire_moment_y [ft*lb]
        double equipment_moment_x [ft*lb]
        double equipment_moment_y [ft*lb]
        double wire_tension [ft*lb]
        double guy_height [ft]
    }
    class pole_configuration {
        enumeration pole_type
        double design_ice_thickness [in]
        double design_wind_loading [psi]
        double design_temperature [degF]
        double overload_factor_vertical
        double overload_factor_transverse_general
        double overload_factor_transverse_crossing
        double overload_factor_transverse_wire
        double overload_factor_longitudinal_general
        double overload_factor_longitudinal_deadend
        double strength_factor_250b_wood
        double strength_factor_250b_support
        double strength_factor_250c_wood
        double strength_factor_250c_support
        double pole_length [ft]
        double pole_depth [ft]
        double ground_diameter [in]
        double top_diameter [in]
        double fiber_strength [psi]
        double repair_time [h]
        double degradation_rate [in/yr]
        enumeration treatment_method
        double material_density [lb/cf]
        double wind_overdesign [pu]
    }
    class pole_mount {
        object~link~ equipment
        double height [ft]
        double offset [ft]
        double direction [deg]
        double area [sf]
        double weight [lb]
        double pole_spacing [ft]
        double wind_speed [m/s]
        double wind_direction [deg]
    }
    class ductbank {
        char1024 configuration
        char256 temperature_source
        double surface_temperature [degC]
        int32 channels
        double fill_R [K/W]
        double duct_R [K/W]
        double air_R [K/W]
        double insulation_R [K/W]
        double duct_area [m^2]
        double heatgain [W/m]
        double cable_temperature [degC]
        double peak_temperature [degC]
        enumeration cable_status
    }
    line_configuration ..> overhead_line_conductor : conductor_A conductor_B conductor_C conductor_N
    line_configuration ..> underground_line_conductor : conductor_A conductor_B conductor_C conductor_N
    line_configuration ..> line_spacing : spacing
    triplex_line_configuration ..> triplex_line_conductor : conductor_1 conductor_2 conductor_N
    triplex_line_configuration ..> line_spacing : spacing
    pole ..> pole_configuration : configuration
```
