-- Seed country reference data
INSERT INTO wbank.countries (
    iso2_code,
    iso3_code,
    name
)
VALUES (
    'IN',
    'IND',
    'India'
)
ON CONFLICT (iso3_code) DO NOTHING;

select * from wbank.countries as c;

-- Seed indicator reference data
INSERT INTO wbank.indicators (
    code,
    name
)
VALUES
    ('NY.GDP.MKTP.CD', 'GDP (current US$)'),
    ('SP.POP.TOTL', 'Population, total'),
    ('NY.GDP.PCAP.CD', 'GDP per capita (current US$)')
ON CONFLICT (code) DO NOTHING;

select * from wbank.indicators as i;
