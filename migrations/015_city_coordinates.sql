-- 015_city_coordinates.sql
--
-- A point for each city: latitude and longitude in decimal degrees (WGS84).
-- Source: the Census Gazetteer Places file (INTPTLAT, INTPTLONG), the
-- "internal point" Census publishes for each place. It is inside the place's
-- boundary, near its center; it is not the location of city hall.
--
-- Filled by civicgrid-eval/backfill_coordinates.py, which matches on
-- cities.place_fips (the Gazetteer GEOID), never on city name plus state.
-- Cities without a place_fips stay null, and the API returns null for them.
--
-- Additive and nullable: the API can run before or after the backfill.
-- Run this migration BEFORE deploying the API image that selects the columns.
--
-- No new grants: the table-level grants on cities (migration 009) cover new
-- columns. Safe to run more than once, and on plain Postgres (CI and local
-- tests): "if not exists" skips a column that is already there, check included.

alter table cities
    add column if not exists latitude  double precision
        check (latitude between -90 and 90),
    add column if not exists longitude double precision
        check (longitude between -180 and 180);
