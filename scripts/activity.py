"""Render the public GitHub contribution calendar and TrackIt commit graph."""
from datetime import date, timedelta
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
import json, re, os, math, itertools

user = "FelipeSrutkoske"
def api(path):
    headers = {"Accept": "application/vnd.github+json"}
    if os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urlopen(Request("https://api.github.com/" + path, headers=headers), timeout=30) as response:
        return json.load(response)

with urlopen(f"https://github.com/users/{user}/contributions", timeout=30) as response:
    html = response.read().decode()
counts = dict(re.findall(r'for="(contribution-day-component-[^"]+)"[^>]*>(No|[\d,]+) contributions? on', html))
days = {}
for day, key in re.findall(r'data-date="([\d-]+)"[^>]*id="(contribution-day-component-[^"]+)"', html):
    days[date.fromisoformat(day)] = int(counts[key].replace(",", "").replace("No", "0"))
start, end = min(days), max(days)
assert len(days) == (end-start).days+1 >= 365
values = [days[d] for d in sorted(days)]
runs = [len(list(group)) for active, group in itertools.groupby(values, bool) if active]
current = next((i for i,n in enumerate(reversed(values)) if not n),len(days))
query = urlencode({"q": f"author:{user} is:public author-date:{start}..{end}", "per_page":1})
result = api("search/commits?" + query)
assert not result["incomplete_results"]
commits = result["total_count"]
history = api(f"repos/{user}/TCC_TrackIt/commits?per_page=100")[:42]
mint, purple, pink, white, gray = "#79f6d9","#bf9cff","#fa91ca","#f9f7ff","#c2bbdf"
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="620" viewBox="0 0 1100 620">
<defs>
<linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0e1024"/><stop offset=".55" stop-color="#201740"/><stop offset="1" stop-color="#0d1023"/></linearGradient>
<linearGradient id="rim"><stop stop-color="#8e68e9"/><stop offset="1" stop-color="#70f4db"/></linearGradient>
<style>text{font-family:Arial,sans-serif} .mono{font-family:monospace}
@media(prefers-reduced-motion:no-preference){.latest{animation:beat 1.8s infinite alternate}@keyframes beat{to{opacity:.25}}}</style></defs>
<rect width="1100" height="620" rx="26" fill="url(#bg)"/>''']
add = svg.append
def text(x,y,value,size,color=white,anchor="middle",style=""):
    add(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" font-size="{size}" {style}>{value}</text>')
text(40,48,"❯ git activity",26,mint,"start",'class="mono"')
text(1060,48,f"{start:%b %d, %Y} – {end:%b %d, %Y}",21,gray,"end",'class="mono"')
for i,(n,label,color) in enumerate([(sum(values),"Contributions",purple),(commits,"Public commits",mint),(current,"Current streak",pink),(max(runs,default=0),"Best streak",purple)]):
    x=145+270*i
    if i:
        add(f'<path d="M{x-135} 85v87" stroke="#494068"/>')
    text(x,132,n,57,color,style='font-weight="bold"')
    text(x,171,label+(" · days" if i>1 else ""),22)
# Each column represents a week. Draw back rows before front rows.
palette=["#352e58","#6741ad","#9565ef","#c89bff","#79f6d9"]
for d in sorted(days,key=lambda d: ((d.weekday()+1)%7,d)):
    n=days[d]
    row=(d.weekday()+1)%7
    col=((d-start).days+(start.weekday()+1)%7)//7
    x=115+17.5*col-11*row
    y=318+17*row-0.83*col
    h=3+round(math.sqrt(n/max(max(values),1))*73)
    color=palette[min(4,(n>0)+(n>=2)+(n>=4)+(n>=7))]
    add(f'<g transform="translate({x:.1f} {y:.1f})" fill="{color}"><path d="M0 0l16 -1 -10 15 -16 1z" transform="translate(0 -{h})"/><path d="M-10 15v-{h}l16 -1v{h}zM6 14v-{h}l10 -15v{h}z"/><path d="M-10 15v-{h}l16 -1v{h}z" fill="#0b0823" opacity=".28"/><path d="M6 14v-{h}l10 -15v{h}z" fill="#0b0823" opacity=".57"/></g>')
    if d.day<=7 and row==6 and 1<col<52:
        text(x,y+46,d.strftime("%b"),18,gray)
add('<path d="M40 489H1060" stroke="#494068"/>')
text(40,528,"❯ git log --graph",24,mint,"start",'class="mono"')
text(1060,528,f"TrackIt  /  {len(history)} commits",21,gray,"end",'class="mono"')
indices={c["sha"]:i for i,c in enumerate(history)}
lanes={0:0}
for i,c in enumerate(history):
    for j,parent in enumerate(c["parents"]):
        k=indices.get(parent["sha"])
        if k is not None:
            lanes[k]=min(lanes.get(k,99),lanes.get(i,0)+j)
main=0
while main is not None:
    lanes[main]=0
    parents=history[main]["parents"]
    main=indices.get(parents[0]["sha"]) if parents else None
order=[]
for idx in range(len(history)):
    if lanes.get(idx,0)==0:
        order.append(idx)
        if len(history[idx]["parents"])>1:
            side=indices.get(history[idx]["parents"][1]["sha"])
            while side is not None and lanes.get(side,0)>0 and side not in order:
                order.append(side)
                parents=history[side]["parents"]
                side=indices.get(parents[0]["sha"]) if parents else None
order.extend(i for i in range(len(history)) if i not in order)
def pos(i):
    return round(1044-990*order.index(i)/max(1,len(history)-1),1),562+lanes.get(i,0)*28
for i,c in enumerate(history):
    x,y=pos(i)
    for p in c["parents"]:
        k=indices.get(p["sha"])
        if k is None: continue
        u,v=pos(k)
        color=mint if y==v==562 else purple
        add(f'<path d="M{x} {y} C{x-20} {y} {u+20} {v} {u} {v}" fill="none" stroke="{color}" stroke-width="4"/>')
for i,c in enumerate(history):
    x,y=pos(i)
    color=pink if len(c["parents"])>1 else mint if y==562 else purple
    add(f'<circle cx="{x}" cy="{y}" r="7" fill="{color}" stroke="#15132c" stroke-width="2"/>')
add('<circle class="latest" cx="1044" cy="562" r="13" fill="none" stroke="#79f6d9" stroke-width="2"/></svg>')
Path("assets/activity.svg").write_text("\n".join(svg))
