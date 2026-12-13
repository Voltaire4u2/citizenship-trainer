import json, pathlib
from jsonschema import Draft202012Validator
from extract_questions import extract
R=pathlib.Path(__file__).resolve().parents[1]; D=R/'public/data'
def read(p):return json.loads(p.read_text())
for f,s in [('questions-2025','question'),('question-enrichment','enrichment'),('dynamic-answers','dynamic-answers'),('exam-config','exam-config')]:
 Draft202012Validator(read(R/'schemas'/f'{s}.schema.json')).validate(read(D/f'{f}.json'))
q=read(D/'questions-2025.json'); e=read(D/'question-enrichment.json'); d=read(D/'dynamic-answers.json'); c=read(D/'exam-config.json')
assert q==extract(next((R/'source').glob('*.pdf')))
assert [x['id'] for x in q]==[x['id'] for x in e]==list(range(1,129))
assert sum(x['specialConsideration'] for x in q)==20
assert sum(bool(x['answerKey']) for x in q)==8
assert len(d['regions'])==56
for a,b in zip(q,e):
 assert len(b['distractors'])==(0 if a['answerKey'] else 3)
 assert not set(map(str.casefold,a['officialAnswers'])) & set(map(str.casefold,b['distractors']))
 assert b['correctOptionCount']==(a['requiredAnswerCount'] if a['answerType']=='multiple' else 1)
 if a['answerType']=='multiple': assert len(a['officialAnswers'])>=a['requiredAnswerCount']
for m in c['modes']: assert m['failIncorrect']==m['maxQuestions']-m['passCorrect']+1
print('PASS: 4 schemas, PDF re-extraction equality, 128 IDs and enrichment records, 20 special questions, 8 dynamic keys, 56 regions, 360 static distractors, selection counts and exam thresholds.')
