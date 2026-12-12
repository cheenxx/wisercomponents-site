const form = document.querySelector('#request');
if (form) {
  const params = new URLSearchParams(location.search);
  form.elements.parts.value = params.get('part') || '';
  const mode = params.get('mode');
  if ([...form.elements.mode.options].some(option => option.value === mode)) {
    form.elements.mode.value = mode;
  }
  form.addEventListener('submit', event => {
    event.preventDefault();
    const values = new FormData(form);
    const result = document.querySelector('#result');
    result.querySelector('textarea').value = [
      values.get('mode'), values.get('parts'), '',
      values.get('company'), values.get('email'), values.get('destination')
    ].join('\n');
    result.hidden = false;
    result.querySelector('textarea').focus();
  });
}

const emailDraft = document.getElementById('email-draft');
if (emailDraft) {
  emailDraft.addEventListener('click', () => {
    const draft = document.querySelector('#draft textarea, #result textarea');
    emailDraft.href = 'mailto:sales@wisercomponents.com?subject=WiserComponents%20sourcing%20enquiry&body=' + encodeURIComponent(draft.value);
  });
}
