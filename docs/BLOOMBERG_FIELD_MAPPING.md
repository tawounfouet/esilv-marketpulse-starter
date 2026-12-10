
# Bloomberg Field Mapping


Source:
`data/sample/bloomberg_reference_sample.json`
`docs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md`
`data/sample/bloomberg_reference_expected.json`


# Market instruments

 Role - Canonical ticker - Bloomberg identifier :
 
 Instrument - AAPL - AAPL US Equity 
 Benchmark - SP500 - SPX Index -

# Market configuration
- Lookback: 1 month
- Interval: Daily

# Provider identifier mapping

 Canonical ticker - Yahoo Finance | Bloomberg 
 AAPL - AAPL - AAPL US Equity 
SP500 - ^GSPC - SPX Index 

# structure

Each series contains:
- role
- canonical_ticker
- provider_identifier
- observations

Each observation contains:
- observation_date
- open_value
- high_value
- low_value
- close_value
- volume_value

## Input inspection

Property - Instrument - Benchmark :

Canonical - ticker AAPL-  SP500 
 Provider identifier - AAPL US Equity - SPX Index 
 Observations - 21 - 21 
 First date - 2026-09-01 - 2026-09-01 
 Last date - 2026-09-30 - 2026-09-30 
 First close - 250.00 - 6600.00 
 Last close - 266.20 - 6742.00 
 Missing fields - None - None 
 Null values - None - None 
 Volume - Positive integers - Zero 

Both series contain the same 21 observation dates.


## TD10 handoff

- Access mode: APPROVED_SAMPLE
- Instrument identifier: AAPL US Equity
- Benchmark identifier: SPX Index
- Instrument canonical ticker: AAPL
- Benchmark canonical ticker: SP500
- Date representation: YYYY-MM-DD string
- Input structure: JSON object containing a series list
  with nested observations
- Missing fields: None 
- Missing values: None 
- Special normalization notes:
  - Extract observations from each series.
  - Convert volume to int.
 
  - Reuse the existing analytics functions unchanged.

