const L=[],k=A.k,l=A.l??0,X=[1,0,0],Y=[0,1,0],Z=[0,0,1],b=[.1715,-.1843,-.1001],n=[.62,.70,-.24];/* elbow: the axis square to the arm */
const co=[[.75,1.5,-1.0],[.40,1.22,-.02],26],ge=[[1.5,.6,-.5],[.11,.5,0],24],ta=[[0,1.3,-2.0],[0,1.1,0],26],ep=[[.9,1.7,-1.5],[.15,1.35,0],26],po=[[.95,1.15,-.75],[.56,1.08,-.08],20];
for(const d of[30,60,90,120])L.push(['coude '+d,k,l,{'R Forearm':[[-.72,-.30,.63].map(v=>v),d]},co]);
for(const d of[-80,-40,40,80])L.push(['main tournée '+d,k,l,{'R Hand':[b,d]},po]);
for(const d of[30,60,90,120])L.push(['genou '+d,k,l,{'R Calf':[X,-d]},ge]);
for(const d of[30,60,90,110])L.push(['hanche '+d,k,l,{'R Thigh':[X,d],'R Calf':[X,-d]},[[1.7,1.0,-1.2],[.05,.8,-.1],28]]);
for(const d of[-60,-30,30,60])L.push(['taille '+d,k,l,{Spine:[Y,d*.3],Spine1:[Y,d*.35],Spine2:[Y,d*.35]},ta]);
for(const d of[-40,30,60,90])L.push(['épaule '+d,k,l,{'R UpperArm':[Z,d]},ep]);
return{[A.f]:plis(L,4,A.w??300,A.h??300)}
