import { onRequestPost } from './functions/api/enquiry.js';
import { sendReport } from './operations/send-report.mjs';

export default {
  async scheduled(event, env) {
    await sendReport(env, event.scheduledTime);
  },
  async fetch(request, env) {
    if(new URL(request.url).pathname === '/api/metrics') {
      if(request.method !== 'POST' || request.headers.get('Origin') !== new URL(request.url).origin) return new Response(null,{status:403});
      const raw=await request.text();if(raw.length>512)return new Response(null,{status:413});
      let data;try{data=JSON.parse(raw)}catch{return new Response(null,{status:400})}
      if(!data || !['page_view','rfq_click','rfq_submit'].includes(data.event)||typeof data.page!=='string'||!/^\/[a-z0-9-]*(?:\.html)?$/.test(data.page))return new Response(null,{status:400});
      console.log(JSON.stringify({metric:data.event,page:data.page}));
      return new Response(null,{status:204});
    }
    if (new URL(request.url).pathname !== '/api/enquiry') {
      return env.ASSETS.fetch(request);
    }
    if (request.method !== 'POST') {
      return new Response(null, {status: 405, headers: {Allow: 'POST'}});
    }
    return onRequestPost({request, env});
  }
};
