from artifact_tool import Workbook,SpreadsheetFile
import json,pathlib
R=pathlib.Path(__file__).resolve().parents[1]; D=R/'public/data'; q=json.loads((D/'questions-2025.json').read_text()); e=json.loads((D/'question-enrichment.json').read_text()); d=json.loads((D/'dynamic-answers.json').read_text()); w=Workbook.create()
def sheet(name,headers,rows,widths):
 s=w.worksheets.add(name); r=s.get_range_by_indexes(0,0,len(rows)+1,len(headers)); r.values=[headers]+rows; r.format.wrap_text=True; r.format.vertical_alignment='top'; s.get_range_by_indexes(0,0,1,len(headers)).format={'fill':'#17365D','font':{'bold':True,'color':'#FFFFFF'},'row_height':32,'wrap_text':True}; s.get_range_by_indexes(1,0,len(rows),len(headers)).format.row_height=76
 for i,v in enumerate(widths):s.get_range_by_indexes(0,i,len(rows)+1,1).format.column_width=v
 s.freeze_panes.freeze_rows(1); s.tables.add(r,True,name.replace(' ','')+'Table'); return s
sheet('Questions',['ID','Category','Subcategory','Question','Official answers','Official notes','65/20','Required count','Answer type','Answer key','PDF page','Source'],[[a['id'],a['category'],a['subcategory'],a['question'],'\n'.join(a['officialAnswers']),'\n'.join(a['officialNotes']),a['specialConsideration'],a['requiredAnswerCount'],a['answerType'],a['answerKey'],a['sourcePage'],'USCIS M-1778 (09/25)'] for a in q],[7,24,34,55,60,45,10,12,24,26,10,25]);
# Increase height for long answer lists
s=w.worksheets.get_item('Questions')
for a in q:
 if len(a['officialAnswers'])>5:s.get_range_by_indexes(a['id'],0,1,12).format.row_height=min(400,20*len(a['officialAnswers']))
sheet('Enrichment',['ID','Distractor 1','Distractor 2','Distractor 3','Explanation','Difficulty','Choice mode','Correct options'],[[a['id'],*(a['distractors'] or ['','','']),a['explanation'],a['difficulty'],a['choiceMode'],a['correctOptionCount']] for a in e],[7,35,35,35,60,16,16,14]);sheet('Regions',['Code','Name','Capital','Senators','Governor','Representative','Verification'],[[k,v['name'],'; '.join(v['capital']),'; '.join(v['senators'] or []) or 'Unresolved','; '.join(v['governor'] or []) or 'Unresolved','Unresolved','Not independently verified'] for k,v in d['regions'].items()],[9,28,42,42,35,22,30]);sheet('Federal',['Office','Accepted answers','Verified date','Source'],[[k,'; '.join(v['answers']),v['verifiedOn'],v['source']] for k,v in d['federal'].items()],[24,55,18,55]);
print(w.inspect({'kind':'table','range':'Questions!A1:D3','table_max_rows':3,'table_max_cols':4}).ndjson); w.render({'sheet_name':'Enrichment','range':'A1:E4','scale':1}).save('/mnt/data/workbook-preview.png'); SpreadsheetFile.export_xlsx(w).save(str(R/'Master-Question-Bank.xlsx'))
