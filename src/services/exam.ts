import type {Bank,Settings,ExamConfig,ExamAnswer} from '../types';
import {resolve} from './bank';
import {shuffle} from './study';
export type Rules=ExamConfig['modes'][number];
export function outcome(r:Rules,answers:Pick<ExamAnswer,'correct'>[]): 'active'|'pass'|'fail' {
 const correct=answers.filter(a=>a.correct).length;
 if(answers.length>=r.maxQuestions)return correct>=r.passCorrect?'pass':'fail';
 if(r.earlyStop){if(correct>=r.passCorrect)return 'pass';if(answers.length-correct>=r.failIncorrect)return 'fail'}
 return 'active';
}
export function examPool(bank:Bank,settings:Settings,r:Rules){
 const all=bank.questions.filter(q=>r.pool!=='specialConsideration'||q.specialConsideration);
 const eligible=all.map(q=>({q,...resolve(q,bank,settings)})).filter(x=>x.answers.length>0);
 return {eligible,excluded:all.length-eligible.length};
}
export function draw(bank:Bank,settings:Settings,r:Rules){const {eligible,excluded}=examPool(bank,settings,r);if(eligible.length<r.maxQuestions)throw Error('Not enough questions with available answers.');return {cards:shuffle(eligible).slice(0,r.maxQuestions),excluded}}
