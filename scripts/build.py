import json, pathlib
from jsonschema import validate
R=pathlib.Path(__file__).resolve().parents[1]; D=R/'public/data'; S=R/'schemas'
def write(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
q=json.loads((D/'questions-2025.json').read_text()); en=[]
for line in (R/'scripts/enrichment.txt').read_text().splitlines():
 i,d,e=line.split('|'); i=int(i); a=q[i-1]; en.append(dict(id=i,distractors=d.split(';') if d else [],explanation=e,difficulty='challenging' if a['requiredAnswerCount']>1 or i in [14,28,37,49,60,63,83,97] else 'easy' if i in [2,7,21,27,36,52,74,78,92,119,121,122,123,125] else 'medium',choiceMode='dynamic' if a['answerKey'] else 'multiple' if a['answerType']=='multiple' else 'single',correctOptionCount=a['requiredAnswerCount'] if a['answerType']=='multiple' else 1))
write(D/'question-enrichment.json',en)
source='https://www.uscis.gov/citizenship/testupdates'
fed={k:dict(answers=v,verifiedOn='2026-12-13',source=source) for k,v in {'speaker':['Mike Johnson','Johnson','James Michael Johnson'],'president':['Donald J. Trump','Donald Trump','Trump'],'vicePresident':['JD Vance','Vance'],'chiefJustice':['John Roberts','John G. Roberts, Jr.','Roberts']}.items()}
regions='''AL|Alabama|Montgomery
AK|Alaska|Juneau
AZ|Arizona|Phoenix
AR|Arkansas|Little Rock
CA|California|Sacramento
CO|Colorado|Denver
CT|Connecticut|Hartford
DE|Delaware|Dover
FL|Florida|Tallahassee
GA|Georgia|Atlanta
HI|Hawaii|Honolulu
ID|Idaho|Boise
IL|Illinois|Springfield
IN|Indiana|Indianapolis
IA|Iowa|Des Moines
KS|Kansas|Topeka
KY|Kentucky|Frankfort
LA|Louisiana|Baton Rouge
ME|Maine|Augusta
MD|Maryland|Annapolis
MA|Massachusetts|Boston
MI|Michigan|Lansing
MN|Minnesota|Saint Paul
MS|Mississippi|Jackson
MO|Missouri|Jefferson City
MT|Montana|Helena
NE|Nebraska|Lincoln
NV|Nevada|Carson City
NH|New Hampshire|Concord
NJ|New Jersey|Trenton
NM|New Mexico|Santa Fe
NY|New York|Albany
NC|North Carolina|Raleigh
ND|North Dakota|Bismarck
OH|Ohio|Columbus
OK|Oklahoma|Oklahoma City
OR|Oregon|Salem
PA|Pennsylvania|Harrisburg
RI|Rhode Island|Providence
SC|South Carolina|Columbia
SD|South Dakota|Pierre
TN|Tennessee|Nashville
TX|Texas|Austin
UT|Utah|Salt Lake City
VT|Vermont|Montpelier
VA|Virginia|Richmond
WA|Washington|Olympia
WV|West Virginia|Charleston
WI|Wisconsin|Madison
WY|Wyoming|Cheyenne
DC|District of Columbia|D.C. is not a state and does not have a capital.
AS|American Samoa|Pago Pago
GU|Guam|Hagåtña
MP|Northern Mariana Islands|Saipan
PR|Puerto Rico|San Juan
VI|U.S. Virgin Islands|Charlotte Amalie'''
reg={}
for l in regions.splitlines():
 c,n,a=l.split('|'); special=c in ['DC','AS','GU','MP','PR','VI']; reg[c]=dict(name=n,capital=[a],senators=[f'{n} has no U.S. senators.'] if special else None,governor=['D.C. does not have a governor.'] if c=='DC' else None,representatives={},verifiedOn=None)
dyn=dict(federal=fed,regions=reg,sources={'senators':'https://www.senate.gov/senators/','governor':'https://www.usa.gov/states-and-territories','representative':'https://www.house.gov/representatives/find-your-representative','testUpdates':source},unresolvedPolicy='require verified local configuration; never grade unresolved answers; dynamic multiple choice requires reviewed distractors or self-grading',territoryRepresentativeAlternative='Territory has no voting representatives in Congress.',capitalVerification='Static reference values; not independently source-verified in this build.')
write(D/'dynamic-answers.json',dyn)
config=dict(version='2025',filingDateFrom='2025-10-20',gradingModes=['multiple_choice','self_grade'],hints=False,voice=False,modes=[dict(id='standard',pool='all',maxQuestions=20,passCorrect=12,failIncorrect=9,earlyStop=True),dict(id='full',pool='all',maxQuestions=20,passCorrect=12,failIncorrect=9,earlyStop=False),dict(id='65_20',pool='specialConsideration',maxQuestions=10,passCorrect=6,failIncorrect=5,earlyStop=True)],source= 'https://www.uscis.gov/policymanual/HTML/PolicyManual-Volume12-PartE-Chapter2.html')
write(D/'exam-config.json',config)
# Explicit schema types, constraints, required fields
st={'type':'string','minLength':1}; arr={'type':'array','items':st,'uniqueItems':True}; integer={'type':'integer','minimum':1}; boolean={'type':'boolean'}
def obj(p):return {'type':'object','properties':p,'required':list(p),'additionalProperties':False}
def schema(name,p):write(S/(name+'.schema.json'),{'$schema':'https://json-schema.org/draft/2020-12/schema',**p})
schema('question',{'type':'array','minItems':128,'maxItems':128,'items':obj(dict(id=integer,examVersion={'const':'2025'},category=st,subcategory=st,question=st,specialConsideration=boolean,officialAnswers=arr,officialNotes=arr,sourcePage={'type':'integer','minimum':2,'maximum':19},requiredAnswerCount=integer,answerKey={'type':['string','null']},answerType={'enum':['dynamic','multiple','complete_set','single_or_alternative']}))})
schema('enrichment',{'type':'array','minItems':128,'maxItems':128,'items':obj(dict(id=integer,distractors=arr,explanation=st,difficulty={'enum':['easy','medium','challenging']},choiceMode={'enum':['single','multiple','dynamic']},correctOptionCount=integer))})
nullable={'anyOf':[arr,{'type':'null'}]}; region=obj(dict(name=st,capital=arr,senators=nullable,governor=nullable,representatives={'type':'object','additionalProperties':arr},verifiedOn={'type':['string','null']})); office=obj(dict(answers=arr,verifiedOn={'type':'string','format':'date'},source=st))
schema('dynamic-answers',obj(dict(federal=obj({k:office for k in fed}),regions=obj({k:region for k in reg}),sources=obj({k:st for k in dyn['sources']}),unresolvedPolicy=st,territoryRepresentativeAlternative=st,capitalVerification=st)))
schema('exam-config',obj(dict(version={'const':'2025'},filingDateFrom=st,gradingModes={'const':['multiple_choice','self_grade']},hints={'const':False},voice={'const':False},modes={'type':'array','minItems':3,'maxItems':3,'items':obj(dict(id=st,pool={'enum':['all','specialConsideration']},maxQuestions=integer,passCorrect=integer,failIncorrect=integer,earlyStop=boolean))},source=st)))
