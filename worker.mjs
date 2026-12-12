import { onRequestPost } from './functions/api/enquiry.js';
import { sendReport } from './operations/send-report.mjs';

export default {
  async scheduled(event, env) {
    await sendReport(env, event.scheduledTime);
  },
  fetch(request, env) {
    if (new URL(request.url).pathname !== '/api/enquiry') {
      return env.ASSETS.fetch(request);
    }
    if (request.method !== 'POST') {
      return new Response(null, {status: 405, headers: {Allow: 'POST'}});
    }
    return onRequestPost({request, env});
  }
};
