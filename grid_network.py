grids = {

"north_substation":{
"ip_range":"192.168.1.",
"protocol":"MODBUS",
"devices":{
1:"transformer",
2:"tap_changer",
3:"breaker"
},
"state":{"voltage":400,"frequency":50,"breaker":1}
},

"south_substation":{
"ip_range":"192.168.2.",
"protocol":"MODBUS",
"devices":{
1:"transformer",
2:"voltage_regulator",
3:"breaker"
},
"state":{"voltage":420,"frequency":50,"breaker":1}
},

"east_substation":{
"ip_range":"192.168.3.",
"protocol":"IEC61850",
"devices":{
1:"generator",
2:"protection_relay",
3:"breaker"
},
"state":{"voltage":415,"frequency":50,"breaker":1}
},

"west_microgrid":{
"ip_range":"192.168.4.",
"protocol":"DNP3",
"devices":{
1:"battery_storage",
2:"solar_inverter",
3:"load_controller"
},
"state":{"voltage":380,"frequency":50,"breaker":1}
},

"industrial_zone":{
"ip_range":"192.168.5.",
"protocol":"MODBUS",
"devices":{
1:"motor_controller",
2:"pump_controller",
3:"breaker"
},
"state":{"voltage":400,"frequency":50,"breaker":1}
},

"city_grid":{
"ip_range":"192.168.6.",
"protocol":"IEC61850",
"devices":{
1:"distribution_transformer",
2:"relay",
3:"breaker"
},
"state":{"voltage":405,"frequency":50,"breaker":1}
},

"solar_farm":{
"ip_range":"192.168.7.",
"protocol":"DNP3",
"devices":{
1:"solar_array",
2:"inverter",
3:"load_switch"
},
"state":{"voltage":370,"frequency":50,"breaker":1}
},

"wind_farm":{
"ip_range":"192.168.8.",
"protocol":"IEC61850",
"devices":{
1:"wind_turbine",
2:"power_converter",
3:"breaker"
},
"state":{"voltage":395,"frequency":50,"breaker":1}
},

"research_grid":{
"ip_range":"192.168.9.",
"protocol":"MODBUS",
"devices":{
1:"test_generator",
2:"grid_analyzer",
3:"breaker"
},
"state":{"voltage":410,"frequency":50,"breaker":1}
}

}