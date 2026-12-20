'use strict';
const path=require('path');const {fixture,owner,noRate}=require(path.join(process.argv[2],'tests/rc3d-helpers.cjs'));
const f=fixture(),o=f.create(),w=f.pub('support.create',{orderId:o.id,accessKey:o.data.accessKey,kind:'CONSULT',issue:'LOCAL fixture'}).data;let count=0,last;
for(let i=0;i<30;i++){noRate(f);last=f.pub('support.message',{id:w.id,accessKey:o.data.accessKey,revision:i+1,message:'LOCAL message '+i});if(last.status==='SAVED')count++;else break;}
const before=f.a.call('get_','Bảo_Hành',w.id);const reply=owner(f,'support.reply',{id:w.id,revision:before.revision,status:'CLOSED',publicNote:'LOCAL owner closes resolved issue'});const after=f.a.call('get_','Bảo_Hành',w.id);console.log(JSON.stringify({count,lastStatus:last.status,before:{status:before.status,revision:before.revision,historyLength:before.history.length},reply,after:{status:after.status,revision:after.revision,historyLength:after.history.length}},null,2));
