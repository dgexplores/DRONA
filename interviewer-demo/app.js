const el = id => document.getElementById(id);
function show(title, why, next) {
  el('result').textContent = title;
  el('why').textContent = why;
  el('next').textContent = next;
  if (innerWidth < 740) document.querySelector('aside').scrollIntoView({block:'nearest'});
}
let hindi = false;
const lesson = el('lesson').textContent;
el('lang').onclick = () => {
  hindi = !hindi;
  el('lang').textContent = hindi ? 'English' : 'हिन्दी';
  el('lesson').textContent = hindi ? 'विज़िटर बैज देने से पहले मेज़बान से मुलाकात की पुष्टि करें। आने का समय दर्ज करें और जाते समय बैज वापस लें।' : lesson;
  el('prompt').textContent = hindi ? 'बैज देने से पहले क्या करना चाहिए?' : 'What comes before issuing the badge?';
  el('answer').options[0].textContent = hindi ? 'जाने का समय दर्ज करें' : 'Record checkout';
  el('answer').options[1].textContent = hindi ? 'मेज़बान से पुष्टि करें' : 'Confirm with the host';
};
el('go').onclick = () => {
  if (el('answer').selectedIndex === 1) {
    show('Passed · 1 / 1','Visitor check-in · Practice complete','In the staff portal, a certificate requires completed lessons and a passing assessment.');
  } else {
    show('Retry · 0 / 1','The badge was issued too early.','Confirm the appointment with the host first. Select the other answer and submit again.');
  }
};
