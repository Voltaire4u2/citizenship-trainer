import {describe,it,expect} from 'vitest';
import {metrics,reviewQueue} from '../src/services/analytics';
import type {Question,Progress} from '../src/types';
const q=(id:number)=>({id,category:'History'} as Question);
const p=(id:number,dueAt:number)=>({key:`${id}:recall`,questionId:id,mode:'recall',dueAt,mastered:false,attempts:1,correct:0} as Progress);
describe('analytics',()=>{it('prioritizes due questions and limits new questions',()=>{expect(reviewQueue([q(1),q(2),q(3),q(4)],[p(1,200),p(3,50)],[],100,1).map(x=>x.id)).toEqual([3,2])});it('does not invent readiness without exams',()=>{expect(metrics([q(1)],[],[],[],false,100).readiness).toBeNull()});it('counts only recall mastery in selected pool',()=>{expect(metrics([q(1)],[{...p(1,0),mastered:true},{...p(2,0),mastered:true}],[],[],false,100).coverage).toBe(1)})});
