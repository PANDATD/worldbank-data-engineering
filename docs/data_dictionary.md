

# World Bank Data Dictionary

## 1. Source Information

| Attribute | Description |
|---|---|
| Source | World Bank |
| API | https://api.worldbank.org/v2/ |
| Country | India (IND) |
| Observation Period | 2015–2024 |
| Response Format | JSON |

### Indicators

| Indicator | Indicator Code |
|---|---|
| GDP (current US$) | `NY.GDP.MKTP.CD` |
| Population, total | `SP.POP.TOTL` |
| GDP per capita (current US$) | `NY.GDP.PCAP.CD` |

## 2. API Response Metadata

The API response is a two-element JSON array:

- Element `[0]`: Response metadata
- Element `[1]`: Observation records

| Field | JSON Type | Description |
|---|---|---|
| `page` | Number | Current page number |
| `pages` | Number | Total number of pages |
| `per_page` | Number | Maximum number of records per page |
| `total` | Number | Total number of observations |
| `sourceid` | String | World Bank data source identifier |
| `lastupdated` | String | Last update date of the source |

## 3. Observation Fields

| Field | JSON Type | Description | Required in Response | Can Be NULL | Can Be Empty |
|---|---|---|---|---|---|
| `countryiso3code` | String | Three-letter country code | Verify | Verify | Verify |
| `date` | String | Observation year (`YYYY`) | Verify | Verify | Verify |
| `value` | Number / NULL | Actual indicator measurement | Yes | Yes | N/A |
| `unit` | String | Measurement unit | Verify | Verify | Yes |
| `obs_status` | String | Observation status metadata | Verify | Verify | Yes |
| `decimal` | Number | Decimal precision metadata | Verify | Verify | N/A |

## 4. Nested Objects

### 4.1 Country

| Field | JSON Type | Description |
|---|---|---|
| `country.id` | String | Two-letter country identifier |
| `country.value` | String | Country name |

### 4.2 Indicator

| Field | JSON Type | Description |
|---|---|---|
| `indicator.id` | String | Indicator code |
| `indicator.value` | String | Human-readable indicator description |

## 5. Data Quality Considerations

1. Observation values can be `NULL` when the source has no available measurement.
2. Empty strings (`""`) and `NULL` values must be treated differently.
3. Observation years are provided as strings in the API response.
4. Country and indicator information provide context for each observation.
5. The combination of country, indicator, and year can be used as a candidate business key for identifying observations.
6. Source metadata should be preserved for traceability and data lineage.

## 6. Source Data vs. Database Data Types

The JSON types documented above represent the source API format.

PostgreSQL data types will be decided separately during database schema design and should be based on data semantics, constraints, and expected operations.



# World Bank Data Dictionary

## 1. Source Information

| Attribute | Description |
|---|---|
| Source | World Bank |
| API | https://api.worldbank.org/v2/ |
| Country | India (IND) |
| Observation Period | 2015–2024 |
| Response Format | JSON |

### Indicators

| Indicator | Indicator Code |
|---|---|
| GDP (current US$) | `NY.GDP.MKTP.CD` |
| Population, total | `SP.POP.TOTL` |
| GDP per capita (current US$) | `NY.GDP.PCAP.CD` |

## 2. API Response Metadata

The API response is a two-element JSON array:

- Element `[0]`: Response metadata
- Element `[1]`: Observation records

| Field | JSON Type | Description |
|---|---|---|
| `page` | Number | Current page number |
| `pages` | Number | Total number of pages |
| `per_page` | Number | Maximum number of records per page |
| `total` | Number | Total number of observations |
| `sourceid` | String | World Bank data source identifier |
| `lastupdated` | String | Last update date of the source |

## 3. Observation Fields

| Field | JSON Type | Description | Required in Response | Can Be NULL | Can Be Empty |
|---|---|---|---|---|---|
| `countryiso3code` | String | Three-letter country code | Verify | Verify | Verify |
| `date` | String | Observation year (`YYYY`) | Verify | Verify | Verify |
| `value` | Number / NULL | Actual indicator measurement | Yes | Yes | N/A |
| `unit` | String | Measurement unit | Verify | Verify | Yes |
| `obs_status` | String | Observation status metadata | Verify | Verify | Yes |
| `decimal` | Number | Decimal precision metadata | Verify | Verify | N/A |

## 4. Nested Objects

### 4.1 Country

| Field | JSON Type | Description |
|---|---|---|
| `country.id` | String | Two-letter country identifier |
| `country.value` | String | Country name |

### 4.2 Indicator

| Field | JSON Type | Description |
|---|---|---|
| `indicator.id` | String | Indicator code |
| `indicator.value` | String | Human-readable indicator description |

## 5. Data Quality Considerations

1. Observation values can be `NULL` when the source has no available measurement.
2. Empty strings (`""`) and `NULL` values must be treated differently.
3. Observation years are provided as strings in the API response.
4. Country and indicator information provide context for each observation.
5. The combination of country, indicator, and year can be used as a candidate business key for identifying observations.
6. Source metadata should be preserved for traceability and data lineage.

## 6. Source Data vs. Database Data Types

The JSON types documented above represent the source API format.

PostgreSQL data types will be decided separately during database schema design and should be based on data semantics, constraints, and expected operations.

## 7. Data Profiling Results

- Total datasets: 3
- Total observations: 30
- Observations per dataset: 10
- Missing observation fields: 0
- Explicit NULL values: 0
- Empty unit values: 30
- Empty observation status values: 30
- Missing nested objects or fields: 0

Note: These results describe the current extraction only.
They do not guarantee that future API responses will have
the same characteristics.
