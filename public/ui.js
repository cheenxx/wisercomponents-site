const form = document.querySelector('#request');
if (form) {
  const params = new URLSearchParams(location.search);
  form.elements.parts.value = params.get('part') || '';
  const mode = params.get('mode');
  if ([...form.elements.mode.options].some(option => option.value === mode)) {
    form.elements.mode.value = mode;
  }
}

const submission = document.querySelector('#request, #enquiry');
if (submission) {
  let lastPayload;
  let id;
  submission.addEventListener('submit', async event => {
    event.preventDefault();
    const button = submission.querySelector('button[type="submit"]');
    if (button.disabled) return;
    const status = submission.querySelector('[role="status"]');
    button.disabled = true;
    status.textContent = 'Sending…';
    try {
      const values = Object.fromEntries(new FormData(submission));
      const payload = JSON.stringify(values);
      if (payload !== lastPayload) {
        id = crypto.randomUUID();
        lastPayload = payload;
      }
      const response = await fetch(submission.action, {
        method: 'POST', headers: {'Content-Type':'application/json'},
        body: JSON.stringify({...values, type: submission.id, id})
      });
      const result=await response.json();
      if (!response.ok || result.ok !== true) throw new Error('Submission failed');
      status.textContent = 'Thank you. Reference: '+result.reference+'. We reply within one business day (GMT+8, Mon–Fri). Line down? WhatsApp +86 137 02312171. Please keep this reference.';
      if(submission.id==='request')window.dispatchEvent(new Event('rfq-success'));
      submission.reset();
      lastPayload = undefined;
    } catch {
      status.textContent = 'We could not confirm submission. Your details are still here. Please try again.';
    } finally {
      button.disabled = false;
    }
  });
}