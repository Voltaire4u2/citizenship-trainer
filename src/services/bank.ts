import type {Bank,Question,Settings} from '../types';
export function validateBank(b:Bank):Bank {
 if(b.questions.length!==128 || b.questions.some((q,i)=>q.id!==i+1)||b.questions.filter(q=>q.specialConsideration).length!==20) throw Error('Invalid official question bank');
 if(b.enrichment.length!==128 || new Set(b.enrichment.map(e=>e.id)).size!==128 || b.questions.some(q=>!b.enrichment.some(e=>e.id===q.id))) throw Error('Invalid enrichment records');
 if(Object.keys(b.dynamic.regions).length!==56 || b.config.version!=='2025'||b.config.voice||b.config.hints) throw Error('Invalid application configuration');
 return b;
}
export async function loadBank():Promise<Bank>{
 const get=async(name:string)=>{const r=await fetch(`${import.meta.env.BASE_URL}data/${name}.json`);if(!r.ok)throw Error(`Cannot load ${name}: ${r.status}`);return r.json()};
 const [questions,enrichment,dynamic,config]=await Promise.all(['questions-2025','question-enrichment','dynamic-answers','exam-config'].map(get));return validateBank({questions,enrichment,dynamic,config});
}
export function answerScope(q:Question,s:Settings){const key=q.answerKey??'';return key.startsWith('federal.')?key:`${s.region}:${key}${key.startsWith('district.')?':'+s.district:''}`}
export function resolve(q:Question,b:Bank,s:Settings):{answers:string[];verifiedOn:string|null}{
 const key=q.answerKey;if(!key)return {answers:q.officialAnswers,verifiedOn:null};
 const scope=answerScope(q,s);
 if(s.overrides[scope])return s.overrides[scope];
 if(key.startsWith('federal.'))return b.dynamic.federal[key.split('.')[1]]??{answers:[],verifiedOn:null};
 const r=b.dynamic.regions[s.region];if(!r)return {answers:[],verifiedOn:null};
 const answers=key==='state.capital'?r.capital:key==='state.senators'?r.senators:key==='state.governor'?r.governor:r.representatives[s.district];return {answers:answers??[],verifiedOn:r.verifiedOn};
}
