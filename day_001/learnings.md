# Learning Notes – Filtering & Date Handling in Pandas

This document captures key learnings and common pitfalls encountered while implementing ETL logic using pandas.

---

## 1. Ambiguity Error in Pandas Boolean Filtering

### Issue
While filtering a DataFrame using multiple conditions, the following error occurred:

**The truth value of a Series is ambiguous**

### Root Cause
In pandas, each condition like `df['col'] > value` returns a **Series of booleans**.  
Python cannot evaluate a Series as a single `True` or `False`.  
Without parentheses, operator precedence causes ambiguity when using `&` or `|`.

### Fix
Each condition must be wrapped in parentheses so pandas can evaluate them element-wise.

```python
(video_stream_df['view_count'] > 1_000_000) &
(video_stream_df['release_year'] >= year)
````

### Key Takeaway

Always wrap individual boolean conditions in parentheses when combining them with `&` or `|`.

---

## 2. `datetime` Import Issue

### Issue

The following error was encountered while fetching the current year:

**module 'datetime' has no attribute 'now'**

### Root Cause

`datetime` is a module, while `now()` belongs to the `datetime` class inside that module.
Calling `now()` directly on the module causes this error.

### Fix

Reference the `datetime` class correctly.

```python
import datetime
current_year = datetime.datetime.now().year
```

### Alternative (Cleaner Import)

```python
from datetime import datetime
current_year = datetime.now().year
```

---

## 3. Final Working ETL Function

```python
import pandas as pd
import numpy as np
import datetime
import json
import math
import re

def etl(video_stream_df):

    current_year = datetime.datetime.now().year

    video_stream_df = video_stream_df[
        (video_stream_df['view_count'] > 1_000_000) &
        (video_stream_df['release_year'] >= (current_year - 7))
    ]

    video_stream_df = video_stream_df.sort_values(by='duration', ascending=True)

    video_stream_df = video_stream_df[
        ['duration', 'genre', 'release_year', 'title', 'video_id', 'view_count']
    ]

    return video_stream_df
```

---

## Summary

* Boolean ambiguity errors occur due to missing parentheses in pandas filters
* Always use parentheses with `&` and `|`
* Understand the difference between Python modules and classes when importing
* Apply sorting and column selection after filtering for clean ETL logic
