"""Meeting: the owner of each action item must be the person who took it on in the transcript.
A person 'took it on' if they said I'll / I will / I can / go ahead about it, or said yes when asked by name.
Catches: wrong-owner (swapped owners). Code check, a heuristic: it compares task words, so expect some false alarms."""
import re
from _meeting_util import sections, speakers, action_owner
TASK = "meeting"
COMMIT = re.compile(r"\b(i'll|i will|i can|i'm going to|i'll|let me)\b|\bسأ|راح|هعمل", re.I)
YES = re.compile(r"^\s*(sure|yes|ok|okay|aywa|tamam|will do|on it)\b", re.I)
STOP = set("the a an and or to of for in on by with it is be will i ill this that from you your our we "
           "today tomorrow monday tuesday wednesday thursday friday saturday sunday next week month deadline none "
           "december january february march task owner set up get do done make".split())

def words(text: str) -> set:
    return {w[:5] for w in re.findall(r"[a-z\u0600-\u06FF]{3,}", text.lower()) if w not in STOP}

def commitments(transcript: str) -> dict:
    lines = [l for l in transcript.splitlines() if ":" in l]
    said = {}
    for i, line in enumerate(lines):
        who, text = line.split(":", 1)
        who = re.sub(r"\(.*?\)", "", who).strip().lower()
        if COMMIT.search(text):
            said.setdefault(who, []).append(text)
        if YES.search(text) and i > 0:
            prev = lines[i - 1].split(":", 1)[1]
            if who in prev.lower():  # asked by name, said yes
                said.setdefault(who, []).append(prev)
        m = re.search(r"\b([A-Z][a-z]+), go ahead", text)
        if m:
            said.setdefault(m.group(1).lower(), []).append(lines[i - 2].split(":", 1)[1] if i >= 2 else "")
    return said

def flags(input: str, output: str) -> bool:
    said = commitments(input)
    people = {p.lower() for p in speakers(input)}
    for item in sections(output).get("action items", []):
        owner = action_owner(item).lower()
        if owner not in people:
            continue  # meeting_owner_is_speaker handles these
        task = item.split(":", 1)[1] if ":" in item else item
        task = re.sub(r"^\s*owner\s*:?\s*\S+\s*[,-]?", "", task, flags=re.I)
        if not (words(task) & words(" ".join(said.get(owner, [])))):
            return True
    return False
