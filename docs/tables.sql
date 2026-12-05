countries
---------
country_id integer primary key 
iso2_code varchar(2) unique not null
iso3_code varchar(3) unique not null
name varchar(100) not null 

indicators
----------
indicator_id integer primary key 
code varchar(50) unique not null 
name varchar(255) not null

observations
------------
observation_id bigint primary key 
country_id integer forigen key references countries.country_id not null 
indicator_id integer foriegn key references indicators.indicator_id not null 
year smallint not null  
unique (country_id, indicator_id, year)
value numaric (20, 2) 
unit smallint 
obs_status text 
decimal smallint not null  
