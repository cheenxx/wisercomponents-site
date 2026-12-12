import report from './current-report.json' with {type:'json'};

export async function sendReport(env, now, issue = report) {
  if (!issue.id) return;
  const age = now - Date.parse(issue.readyAt);
  if (!Number.isFinite(age) || !issue.text) throw new Error('Incomplete publication report');
  if (age < 0 || age >= 23 * 3600000) return;
  const response = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: {
      Authorization: 'Bearer ' + env.RESEND_API_KEY,
      'Content-Type': 'application/json',
      'Idempotency-Key': 'wisercomponents-report-' + issue.id
    },
    body: JSON.stringify({
      from: 'WiserComponents <enquiries@wisercomponents.com>',
      to: ['Kevin.chen@wisercomponents.com'],
      subject: 'WiserComponents 双周物料更新报告 · ' + issue.id,
      text: issue.text
    })
  });
  if (!response.ok) throw new Error('Report delivery request failed: HTTP ' + response.status);
  const {id} = await response.json();
  if (!id) throw new Error('Missing report email ID');
  console.info('Report accepted', issue.id, id);
}
