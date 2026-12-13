export interface Question {id:number;examVersion:string;category:string;subcategory:string;question:string;specialConsideration:boolean;officialAnswers:string[];officialNotes:string[];sourcePage:number;requiredAnswerCount:number;answerKey:string|null;answerType:string}
export interface Enrichment {id:number;distractors:string[];explanation:string;difficulty:string;choiceMode:string;correctOptionCount:number}
export interface Region {name:string;capital:string[];senators:string[]|null;governor:string[]|null;representatives:Record<string,string[]>;verifiedOn:string|null}
export interface Dynamic {federal:Record<string,{answers:string[];verifiedOn:string;source:string}>;regions:Record<string,Region>}
export interface ExamConfig {version:string;voice:boolean;hints:boolean;modes:{id:string;pool:string;maxQuestions:number;passCorrect:number;failIncorrect:number;earlyStop:boolean}[]}
export interface Bank {questions:Question[];enrichment:Enrichment[];dynamic:Dynamic;config:ExamConfig}
export interface Settings {id:'preferences';region:string;district:string;dailyGoal:number;newPerDay:number;sessionSize:number;special:boolean;shuffleQuestions:boolean;shuffleAnswers:boolean;explanations:boolean;theme:'system'|'light'|'dark';overrides:Record<string,{answers:string[];verifiedOn:string}>}
export interface Progress {key:string;questionId:number;mode:'recall'|'choice';attempts:number;correct:number;streak?:number;dueAt:number;mastered:boolean}
export interface Attempt {id?:number;questionId:number;mode:'recall'|'choice';correct:boolean;at:number}

export interface ExamAnswer {questionId:number;question:string;answers:string[];notes:string[];correct:boolean;verifiedOn:string|null}
export interface ExamRecord {id?:number;mode:string;startedAt:number;finishedAt:number;maxQuestions:number;passCorrect:number;passed:boolean;answers:ExamAnswer[];excluded:number}
