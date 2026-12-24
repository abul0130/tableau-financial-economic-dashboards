
# Tableau Calculated Fields (copy-paste)

## Is Latest Year
```
[Year] = { FIXED : MAX([Year]) }
```

## Previous Year Value
```
LOOKUP(SUM([Value Pct]), -1)
```
Compute along Year, partitioned by Indicator.

## Change vs Previous Year (pp)
```
SUM([Value Pct]) - LOOKUP(SUM([Value Pct]), -1)
```

## Selected Indicator Value
Parameter `Selected Indicator` (string list of the three indicator names):
```
IF [Indicator] = [Selected Indicator] THEN [Value Pct] END
```

## Sign Colour
```
IF SUM([Value Pct]) < 0 THEN "Negative" ELSE "Positive" END
```

## KPI Label
```
[Indicator] + " (" + STR([Year]) + ")"
```

## Shock Period Flag (annotation band 2020-2021)
```
[Year] >= 2020 AND [Year] <= 2021
```
