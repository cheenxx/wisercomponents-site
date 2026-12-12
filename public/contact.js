const enquiry = document.getElementById('enquiry');
const hints = ['Quantity, destination and required delivery date','Approved manufacturer, alternate part number and required date','Application, target cost and critical specifications'];
enquiry.elements.topic.addEventListener('change', () => {
  enquiry.elements.message.placeholder = hints[enquiry.elements.topic.selectedIndex];
});
enquiry.addEventListener('submit', event => {
  event.preventDefault();
  const fields = enquiry.elements;
  const draft = document.getElementById('draft');
  draft.querySelector('textarea').value = [fields.topic.value, fields.part.value, fields.message.value, '', fields.person.value, fields.company.value, fields.email.value].join('\n');
  draft.hidden = false;
  draft.querySelector('textarea').focus();
});
if (new URLSearchParams(location.search).get('topic') === 'second-source') {
  enquiry.elements.topic.selectedIndex = 2;
  enquiry.elements.topic.dispatchEvent(new Event('change'));
}
