# Day 001 – Popular & Recent Videos

## 🧠 Problem Statement

You are working as a **Data Engineer** at a video streaming platform.  
Your team wants to highlight **popular and recently released videos** on the homepage to boost user engagement.

You have been provided with a DataFrame named **`video_stream_df`**, which contains metadata for all videos available on the platform.

---

## 🎯 Task

Write a function that:

- Accepts `video_stream_df` as input
- Returns a **filtered DataFrame** containing only videos that:
  - Have **more than 1,000,000 views**
  - Were **released in the last 6 years** (relative to the current year)
- Reorders the output columns in the following order:

```text
duration, genre, release_year, title, video_id, view_count


- Sorts the result by `duration` in ascending order

---

## 🗃️ Dataset Schema (`video_stream_df`)

| Column Name   | Data Type |
|--------------|----------|
| video_id     | Integer  |
| title        | String   |
| genre        | String   |
| release_year | Integer  |
| duration     | Integer (minutes) |
| view_count   | Integer  |

---

## 🔍 Sample Input

| video_id | title                | genre   | release_year | duration | view_count |
|---------|----------------------|---------|--------------|----------|------------|
| 1 | Amazing Adventure | Action | 2020 | 120 | 2,500,000 |
| 2 | Sci-fi World | Sci-fi | 2018 | 140 | 800,000 |
| 3 | Mysterious Island | Drama | 2022 | 115 | 1,500,000 |
| 4 | Uncharted Realms | Action | 2019 | 134 | 3,200,000 |
| 5 | Journey to the Stars | Sci-fi | 2021 | 128 | 1,100,000 |

---

## ✅ Expected Output

| duration | genre | release_year | title | video_id | view_count |
|---------|-------|--------------|-------|----------|------------|
| 115 | Drama | 2022 | Mysterious Island | 3 | 1,500,000 |
| 120 | Action | 2020 | Amazing Adventure | 1 | 2,500,000 |
| 128 | Sci-fi | 2021 | Journey to the Stars | 5 | 1,100,000 |
| 134 | Action | 2019 | Uncharted Realms | 4 | 3,200,000 |

---

## 📝 Notes

- Assume the current year is derived dynamically
- The same problem is solved using **SQL**, **Python**, and **PySpark**