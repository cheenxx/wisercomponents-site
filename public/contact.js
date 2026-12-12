const enquiry = document.getElementById('enquiry');
const hints = ['Quantity, destination and required delivery date','Approved manufacturer, alternate part number and required date','Application, target cost and critical specifications'];
enquiry.elements.topic.addEventListener('change', () => {
  enquiry.elements.message.placeholder = hints[enquiry.elements.topic.selectedIndex];
});

if (new URLSearchParams(location.search).get('topic') === 'second-source') {
  enquiry.elements.topic.selectedIndex = 2;
  enquiry.elements.topic.dispatchEvent(new Event('change'));
}
