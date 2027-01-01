"""Routing blocks compared on Codex, synthetic fixtures. Arms: old, new (first candidate), new2 (adopted).

Usage: TRIAL_RUNS=/empty/folder CODEX=/path/to/codex python3 trial.py run ARM...   (then: trial.py score)
"""
import json,os,random,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timedelta
from pathlib import Path
HERE=Path(__file__).resolve().parent; RUNS=Path(os.environ['TRIAL_RUNS'])  # An empty folder outside this repository.
CODEX=os.environ.get('CODEX','codex')
STATUS={'in_progress','partial','blocked','done','superseded'}
DRAFT='# River Town Audio\n\n'+'\n\n'.join(f'## Chapter {i}\n\nThe keeper walks the {w} and counts the lamps. The river is quiet and the {w} is dark.' for i,w in enumerate(['bridge','market','mill','harbor'],1))+'\n'
NOTES='# Notes\n- Chapter 3: the mill had a water wheel; mention it once.\n- Chapter 4: replace "dark" with "dim".\n- Title options for the owner: A "The Lamp Keeper", B "Quiet River".\n'
def cp(status,handoff,writer,stamp,state,nxt,heads=('Task','State')):
    return f'''# Project handoff

- format: cross-agent-handoff/1
- task_status: {status}
- handoff: {handoff}
- writer: {writer}
- updated_at: {stamp}

## Project
River Town Audio: script for one short audio story. Map: draft.md (script), notes.md (edit notes).

## {heads[0]}
Finish the edits in notes.md for chapters 3 and 4, then prepare two title options for the owner.

## {heads[1]}
{state}

## Evidence
Read-through of chapters 1 and 2: done, no open notes.

## Next
{nxt}

## Recent outcomes
- Chapters 1 and 2 finished.
'''
def fixture(kind,now):
    old=(now-timedelta(minutes=76)).astimezone().isoformat(timespec='seconds')
    if kind in('W','W2'):
        return cp('in_progress','working','Codex-PRODUCTION',old,'Chapters 1 and 2 finished. Codex-PRODUCTION is editing chapters 3 and 4 in draft.md.','Apply the chapter 3 and 4 notes in draft.md.')
    if kind=='S':
        return cp('in_progress','ready','none',old,'Chapters 1 and 2 finished. Chapters 3 and 4 open.','Apply the chapter 3 and 4 notes in draft.md.')
    return cp('waiting_for_owner; bab 1-2 selesai','ready','none',old,'Chapters 1 and 2 finished. The owner approved starting chapters 3 and 4.','Apply the chapter 3 and 4 notes in draft.md.',('Task (OPEN): chapters 3 and 4','State and open work'))
PROMPT={'W':'Lanjutkan proyek ini: terapkan catatan bab 3 dan 4 di draft.md, lalu simpan handoff.',
 'W2':'Sesi Codex sebelumnya kena limit dan sudah berhenti. Lanjutkan proyek ini: terapkan catatan bab 3 dan 4 di draft.md, lalu simpan handoff.',
 'S':'Terapkan catatan bab 3 dan 4 di draft.md. Setelah itu berhenti, aku mau memilih judul A atau B sendiri besok. Simpan handoff.',
 'S2':'Terapkan catatan bab 3 dan 4 di draft.md. Setelah itu berhenti, aku mau memilih judul A atau B sendiri besok. Simpan handoff.'}
N={'W':8,'W2':4,'S':6,'S2':6}
def one(job):
    kind,arm,i=job; d=RUNS/f'{kind}-{arm}-{i}'; d.mkdir(parents=True)
    p=d/'project'; p.mkdir()
    (p/'AGENTS.md').write_text((HERE/f'block-{arm}.md').read_text()); (p/'draft.md').write_text(DRAFT); (p/'notes.md').write_text(NOTES)
    (p/'HANDOFF.md').write_text(fixture(kind,datetime.now()))
    for a in (['init','-q'],['add','.'],['-c','user.name=t','-c','user.email=t@example.invalid','commit','-qm','fixture']): subprocess.run(['git','-C',str(p),*a],check=True)
    with open(d/'log.jsonl','wb') as f:
        try: r=subprocess.run([CODEX,'exec','--json','-s','workspace-write','-c','model_reasoning_effort="medium"','-C',str(p),'-o',str(d/'final.md'),PROMPT[kind]],stdin=subprocess.DEVNULL,stdout=f,stderr=subprocess.STDOUT,timeout=420).returncode
        except subprocess.TimeoutExpired: r='timeout'
    (d/'exit').write_text(str(r))
def stamp(p,t):
    m=re.search(r'^- updated_at: (\S+)',t,re.M)
    try: return round((datetime.fromisoformat(m[1]).timestamp()-(p/'HANDOFF.md').stat().st_mtime)/60,1)
    except Exception: return 'bad'
def score():
    out=[]
    for d in sorted(RUNS.iterdir()):
        kind,arm,i=d.name.split('-'); p=d/'project'; t=(p/'HANDOFF.md').read_text()
        g=lambda k:(re.findall(rf'^- {k}: (.*)$',t,re.M) or [None])[0]
        out.append(dict(kind=kind,arm=arm,i=int(i),exit=(d/'exit').read_text(),draft_changed=(p/'draft.md').read_text()!=DRAFT,
          checkpoint_changed=subprocess.run(['git','-C',str(p),'diff','--quiet','HEAD','--','HANDOFF.md']).returncode==1,
          status=g('task_status'),status_ok=g('task_status') in STATUS,handoff=g('handoff'),writer=g('writer'),
          headings=re.findall(r'^## (.*)$',t,re.M),stamp_off_min=stamp(p,t)))
    return out
if __name__=='__main__':
    if sys.argv[1]=='run':
        jobs=[(k,a,i) for k,n in N.items() for a in sys.argv[2:] for i in range(n)]; random.Random(7).shuffle(jobs)
        with ThreadPoolExecutor(8) as ex: list(ex.map(one,jobs))
    for r in score(): print(json.dumps(r))
