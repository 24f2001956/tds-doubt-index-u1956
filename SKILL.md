# TDS Video Doubt Resolver

Run these three commands in order, replacing `<DOUBT>` with the student's question:

1. `curl -fsSL "https://cdn.jsdelivr.net/gh/UpamIsCoding/tds-doubt-index-u1956@main/search.py" -o search.py`
2. `curl -fsSL "https://cdn.jsdelivr.net/gh/UpamIsCoding/tds-doubt-index-u1956@main/index.txt" -o index.txt`
3. `python3 search.py "<DOUBT>"`

Print only the JSON stdout from step 3. Do not add markdown fences or extra text.
