import re,json,subprocess,sys
from pathlib import Path

def extract(pdf):
    text=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],text=True)
    rows=[]; category=subcategory=None; q=None; mode=None
    counts={10:2,16:3,19:2,48:2,65:3,67:2,69:2,81:5,126:3}
    keys={23:'state.senators',29:'district.representative',30:'federal.speaker',38:'federal.president',39:'federal.vicePresident',57:'federal.chiefJustice',61:'state.governor',62:'state.capital'}
    for page,body in enumerate(text.split('\f'),1):
        if page==1: continue
        for raw in body.splitlines():
            line=raw.strip()
            if not line or re.match(r'^\d+ of 19\b',line): continue
            if line in ['AMERICAN GOVERNMENT','AMERICAN HISTORY','SYMBOLS AND HOLIDAYS']:
                category=line.title(); continue
            if re.match(r'^[ABC]: ',line): subcategory=line[3:]; continue
            m=re.match(r'^(\d+)\. (.*)',line)
            if m:
                i=int(m[1]); q={'id':i,'examVersion':'2025','category':category,'subcategory':subcategory,'question':m[2].rstrip(' *'),'specialConsideration':'*' in m[2],'officialAnswers':[],'officialNotes':[],'sourcePage':page,'requiredAnswerCount':counts.get(i,1),'answerKey':keys.get(i),'answerType':'dynamic' if i in keys else 'multiple' if counts.get(i,1)>1 else 'single_or_alternative'}; rows.append(q); mode='question'; continue
            if line.startswith('•'):
                q['officialAnswers'].append(line[1:].strip()); mode='answer'
            elif line.startswith('For a complete list'):
                q['officialNotes'].append(line); mode='note'
            elif mode=='question': q['question']+=' '+line.rstrip(' *'); q['specialConsideration'] |= '*' in line
            elif mode=='answer': q['officialAnswers'][-1]+=' '+line
            elif mode=='note': q['officialNotes'][-1]+=' '+line
    for q in rows:
        # The published alternatives for these questions each contain a complete answer set.
        if q['id'] in (16,19): q['answerType']='complete_set'
        if q['id'] in keys:
            q['officialNotes']+=q['officialAnswers']; q['officialAnswers']=[]
        if q['id']==120:
            a=q['officialAnswers'][-1]; q['officialAnswers'][-1]=a.split(' [')[0]; q['officialNotes'].append('['+a.split(' [',1)[1]); q['officialAnswers']+=['New Jersey','near New York City','on the Hudson (River)']
    assert [q['id'] for q in rows]==list(range(1,129))
    assert sum(q['specialConsideration'] for q in rows)==20
    assert all(q['officialAnswers'] or q['answerKey'] for q in rows)
    return rows
if __name__=='__main__':
    rows=extract(sys.argv[1]); Path(sys.argv[2] if len(sys.argv)>2 else 'questions-2025.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
