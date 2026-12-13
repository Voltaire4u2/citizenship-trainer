import Dexie, {type Table} from 'dexie';
import type {Settings,Progress,Attempt,ExamRecord} from '../types';
export const defaults:Settings={id:'preferences',region:'',district:'',dailyGoal:20,newPerDay:10,sessionSize:20,special:false,shuffleQuestions:true,shuffleAnswers:true,explanations:true,theme:'system',overrides:{}};
class TrainerDB extends Dexie {settings!:Table<Settings,string>;progress!:Table<Progress,string>;attempts!:Table<Attempt,number>;exams!:Table<ExamRecord,number>;constructor(){super('citizenship-trainer-2025');this.version(1).stores({settings:'id',progress:'key,questionId,mode,dueAt',attempts:'++id,questionId,mode,at'});this.version(2).stores({exams:'++id,finishedAt,mode'});}}
export const db=new TrainerDB();
export async function getSettings(){return {...defaults,...await db.settings.get('preferences')}}
