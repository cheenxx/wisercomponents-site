import assert from 'node:assert/strict';
import {onRequestPost} from '../../functions/api/enquiry.js';
const good={type:'request',id:'12345678-1234-1234-1234-123456789abc',mode:'Original manufacturer only',parts:'TEST',company:'Test',email:'test@example.com',destination:'UK',quantity:'20',needBy:'2027-01-01',targetPrice:'USD 1',approvedAlternate:'none'};
let sent;globalThis.fetch=async(url,init)=>{sent=JSON.parse(init.body);return Response.json({id:'mock-only'})};
const request=data=>new Request('https://example.com/api/enquiry',{method:'POST',headers:{Origin:'https://example.com','Content-Type':'application/json'},body:JSON.stringify(data)});
let result=await onRequestPost({request:request(good),env:{RESEND_API_KEY:'mock'}});assert.equal(result.status,200);assert.match((await result.json()).reference,/RFQ-/);assert.match(sent.text,/quantity: 20/);assert.deepEqual(sent.to,['sales@wisercomponents.com']);
result=await onRequestPost({request:request({...good,quantity:123}),env:{RESEND_API_KEY:'mock'}});assert.equal(result.status,400);
console.log('Mock-only RFQ validation, reference and fixed recipient tests passed; no emails sent.');
