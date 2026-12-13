import {describe,it,expect} from 'vitest';
import {outcome} from '../src/services/exam';
const standard={id:'standard',pool:'all',maxQuestions:20,passCorrect:12,failIncorrect:9,earlyStop:true};
const full={...standard,id:'full',earlyStop:false};const special={...standard,id:'65_20',maxQuestions:10,passCorrect:6,failIncorrect:5};
const a=(yes:number,no:number)=>[...Array.from({length:yes},()=>({correct:true})),...Array.from({length:no},()=>({correct:false}))];
describe('exam thresholds',()=>{it('standard boundaries',()=>{expect(outcome(standard,a(11,8))).toBe('active');expect(outcome(standard,a(12,0))).toBe('pass');expect(outcome(standard,a(0,9))).toBe('fail');expect(outcome(standard,a(12,8))).toBe('pass');expect(outcome(standard,a(11,9))).toBe('fail')});it('full exam waits',()=>{expect(outcome(full,a(12,0))).toBe('active');expect(outcome(full,a(0,9))).toBe('active');expect(outcome(full,a(12,8))).toBe('pass');expect(outcome(full,a(11,9))).toBe('fail')});it('special boundaries',()=>{expect(outcome(special,a(5,4))).toBe('active');expect(outcome(special,a(6,0))).toBe('pass');expect(outcome(special,a(0,5))).toBe('fail');expect(outcome(special,a(6,4))).toBe('pass')})});
