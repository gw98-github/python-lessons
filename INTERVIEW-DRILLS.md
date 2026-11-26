# Coding drills (interview-style)

Do these in `workspace/` in isolated folders. Timebox 30–45 minutes each. No AI.

| # | Prompt | Level |
|---|--------|-------|
| 1 | LRU cache with `get`/`put` O(1) average — used for HTTP caching discussion | Mid |
| 2 | Parse nested JSON log file; aggregate counts by status code | Junior |
| 3 | Implement retry with exponential backoff calling a flaky HTTP endpoint | Mid |
| 4 | Merge two sorted lists of `(timestamp, value)` streams | Junior |
| 5 | In-memory pub/sub; subscribers receive by topic | Mid |
| 6 | Design + code token bucket limiter (no framework) | Senior |
| 7 | CSV ingest endpoint stream — do not load whole file in RAM | Mid |
| 8 | Find duplicate IDs in two large files with limited memory | Senior |
| 9 | Serialize/deserialize tree to JSON for API | Junior |
| 10 | Write a decorator that logs function name and duration | Junior |

After each: explain time/space complexity and one production flaw of your solution.