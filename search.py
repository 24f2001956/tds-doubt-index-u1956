import json, re, sys

def tokens(s):
    return [w for w in re.findall(r"[a-z0-9]+", s.lower()) if len(w) > 1]

def main():
    question = " ".join(sys.argv[1:]).strip()
    q_tokens = set(tokens(question))
    q_low = question.lower()

    scored = []
    with open("index.txt", encoding="utf-8", errors="ignore") as f:
        for line in f:
            parts = line.rstrip("\n").split("|", 2)
            if len(parts) != 3:
                continue
            vid, sec_s, text = parts
            try:
                sec = int(sec_s)
            except ValueError:
                continue
            t_low = text.lower()
            overlap = sum(1 for t in q_tokens if t in t_low)
            if overlap == 0:
                continue
            phrase_bonus = 5 if (len(q_low) > 4 and q_low in t_low) else 0
            scored.append((overlap + phrase_bonus, vid, sec))

    scored.sort(key=lambda x: (-x[0], x[1], x[2]))

    links, seen = [], set()
    for _, vid, sec in scored:
        if vid in seen:
            continue
        seen.add(vid)
        links.append(f"https://www.youtube.com/watch?v={vid}&t={sec}s")
        if len(links) >= 5:
            break

    print(json.dumps({"question": question, "links": links}))

if __name__ == "__main__":
    main()
