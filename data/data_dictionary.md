# Data Dictionary

## energy_market_training_data.csv

- `timestamp`: Hourly timestamp for the node-level market record.
- `operating_date`: Market operating date aligned to the timestamp.
- `hour_ending`: ERCOT-style hour ending from 1 to 24.
- `node`: Synthetic node identifier inspired by ERCOT zone naming.
- `zone`: Market zone for the node.
- `da_price`: Day-ahead LMP estimate.
- `rt_price`: Real-time LMP estimate, intentionally more volatile than day-ahead.
- `da_rt_spread`: `rt_price - da_price`.
- `load_mw`: Hourly zone load allocated to each node.
- `load_forecast_mw`: Day-ahead load forecast.
- `load_forecast_error`: `load_forecast_mw - load_mw`.
- `wind_mw`: Realized wind generation.
- `wind_forecast_mw`: Wind forecast.
- `solar_mw`: Realized solar generation.
- `solar_forecast_mw`: Solar forecast.
- `temp_f`: Temperature in Fahrenheit.
- `outage_mw`: Forced/planned outage proxy.
- `congestion_component`: Congestion component of price.
- `loss_component`: Loss component of price.
- `energy_component`: Energy component of price.
- `binding_constraint`: Sparse constraint label when congestion binds.
- `fuel_price`: Synthetic gas price signal.
- `is_weekend`: Weekend flag.
- `is_holiday`: US holiday flag for a small 2025 subset.
- `month`: Calendar month extracted from timestamp.
- `day_of_week`: Monday=0 through Sunday=6.
- `hour`: Hour of day from 0 through 23.

## node_metadata.csv

- `node`: Node identifier.
- `zone`: Zone for the node.
- `node_type`: `hub`, `load`, or `gen`.
- `hub_flag`: 1 when the node is a hub.
- `load_zone_flag`: 1 when the node is a load-focused node.

## fake_api_forecast_response.json

- `forecast_runs`: List of synthetic API model runs.
- `model_run_time_utc`: Timestamp when the model run was produced.
- `forecasts`: Nested hourly forecast records by zone.
