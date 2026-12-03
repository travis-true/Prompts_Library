"""Generate the Pages index from tracked resource files; standard library only."""
import json
import re
import shutil
import subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
TYPES = {"prompts": "Prompt", "skills": "Skill", "workflows": "Workflow", "resources": "Training resource", "planned": "Planned idea"}
PLATFORMS = {"Microsoft Copilot": r"\b(?:microsoft 365 copilot|microsoft copilot|m365 copilot|copilot)\b", "ChatGPT": r"\bchatgpt\b", "Claude": r"\bclaude\b", "Gemini": r"\bgemini\b", "DeepSeek": r"\bdeepseek\b", "Microsoft 365": r"\b(?:microsoft 365|m365|excel|powerpoint|outlook|onenote|sharepoint|teams)\b", "Canva": r"\bcanva\b", "GitHub": r"\bgithub\b"}
TOPICS = {"AI prompting": r"\b(?:prompt(?:ing|s)?|copilot|chatgpt|ai adoption)\b", "Training & enablement": r"\b(?:training|learning|enablement|instructional|learner|workshop)\b", "Writing & communication": r"\b(?:writ(?:e|ing)|email|communication|rewrite|humaniz|draft)\w*\b", "Planning & productivity": r"\b(?:planning|plan|priorit|productiv|dashboard|time management)\w*\b", "Analysis & research": r"\b(?:research|analy[sz]|analysis|evidence|decision|diagnos)\w*\b", "Content & design": r"\b(?:design|video|content|slide|presentation|visual|social media)\w*\b", "Automation & workflows": r"\b(?:automation|workflow|process|handoff|reusable)\w*\b", "Accessibility & quality": r"\b(?:accessib|quality|verif|review|validat|sanitiz)\w*\b", "Data & spreadsheets": r"\b(?:excel|spreadsheet|data analysis|workbook|formula)\w*\b", "Assessment & feedback": r"\b(?:assessment|evaluation|feedback|rubric|quiz)\w*\b"}
def git(root,*args):
    return subprocess.check_output(["git","-C",str(root),*args],text=True,encoding="utf-8")
def paths(root):
    for raw in git(root,"ls-files","-z").split("\0"):
        if not raw: continue
        p=Path(raw)
        if p.parts[0] not in TYPES: continue
        valid=(len(p.parts)==3 and p.name=="SKILL.md") if p.parts[0]=="skills" else (len(p.parts)==2 and p.suffix.lower()==".md" and p.name.lower()!="readme.md")
        if valid and (root/p).is_file() and not (root/p).is_symlink(): yield p
def history(root):
    dates={}
    stamp=""
    for line in git(root,"log","--format=@%cI","--name-only","--no-renames","--",*TYPES).splitlines():
        if line.startswith("@"): stamp=line[1:]
        elif line.strip() and stamp:
            d=dates.setdefault(line,[stamp,stamp])
            d[0]=min(d[0],stamp)
            d[1]=max(d[1],stamp)
    return dates
def heading(content):
    m=re.search(r"^#\s+(.+)$",content,re.M)
    return m.group(1).strip() if m else ""
def description(content,meta):
    explicit=meta.get("short_description") or meta.get("purpose")
    if explicit: return str(explicit)
    m=re.search(r"^##\s+Purpose\s*\n+(.*?)(?:\n\s*\n|\Z)",content,re.M|re.S)
    if not m: m=re.search(r"^description:\s*(.+)$",content,re.M)
    if not m: m=re.search(r"^# .+\n+\s*(.+)$",content,re.M)
    return re.sub(r"\s+"," ",m.group(1)).strip(' "\'')[:350] if m else "Read the resource for instructions and usage guidance."
def copy_text(content,kind):
    if kind=="Planned idea": return ""
    if kind!="Prompt": return content
    section=re.search(r"^#{2,4}\s+[^\n]*(?:copy.ready prompt|prompt to copy)[^\n]*\n(.*?)(?=^#{1,2}\s|\Z)",content,re.M|re.S|re.I)
    if section:
        block=re.search(r"^\s*[\x60~]{3,}[^\n]*\n(.*?)\n[\x60~]{3,}\s*$",section.group(1),re.M|re.S)
        return block.group(1).strip() if block else section.group(1).strip()
    return ""
def build(root=ROOT,out=None):
    out=out or root/"_site"
    meta={e["path"]:e for e in json.loads((root/"catalog.json").read_text(encoding="utf-8"))}
    dates=history(root)
    entries=[]
    for p in sorted(paths(root)):
        path=p.as_posix()
        content=(root/p).read_text(encoding="utf-8")
        m=meta.get(path,{})
        kind=TYPES[p.parts[0]]
        title=m.get("title") or heading(content) or p.stem.replace("-"," ").title()
        desc=description(content,m)
        signal=" ".join([title,desc,str(m.get("purpose",""))])
        platforms=[name for name,pattern in PLATFORMS.items() if re.search(pattern,signal,re.I)]
        if not platforms:
            platforms=["Platform-independent"] if kind!="Skill" else ["Skill-compatible AI"]
            if kind=="Prompt": platforms+=["ChatGPT","Microsoft Copilot","Claude","Gemini","DeepSeek"]
        topics=[name for name,pattern in TOPICS.items() if re.search(pattern,signal,re.I)]
        if m.get("function") and m["function"] not in topics: topics.append(m["function"])
        if not topics: topics=["General workplace"]
        added,updated=dates.get(path,["",""])
        entries.append(dict(title=title,description=desc,path=path,type=kind,platforms=platforms,topics=topics,content=content,copy=copy_text(content,kind),added=added,updated=updated,status=m.get("status","Planned" if kind=="Planned idea" else "Discovered")))
    assert entries,"No resource files discovered"
    assert len({i["path"] for i in entries})==len(entries),"Duplicate paths"
    missing=sorted(set(meta)-{i["path"] for i in entries})
    if missing: print("Catalog paths missing from discovery:",", ".join(missing))
    out.mkdir(parents=True,exist_ok=True)
    for asset in ("index.html","style.css","app.mjs","search.mjs"): shutil.copyfile(root/"site"/asset,out/asset)
    (out/"index.json").write_text(json.dumps(entries,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
    (out/".nojekyll").touch()
    print(f"Built {len(entries)} resources")
    return entries
if __name__=="__main__": build()