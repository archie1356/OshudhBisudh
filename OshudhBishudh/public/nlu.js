// Intent matching for code-mixed Bangla (romanized + script). Normalizes phonetic variants first.
const VARIANTS = [[/osud|oshud|ওষুধ/g, 'oshudh'], [/teblet|tablet|ট্যাবলেট/g, 'tablet'], [/\bkhechi\b|\bkheychi\b/g, 'kheyechi'],
  [/\bhaan\b|\bhan\b|হ্যাঁ/g, 'hyan'], [/\bnaa\b|না/g, 'na'], [/বুকে/g, 'buke'], [/শ্বাস/g, 'shash'], [/কষ্ট/g, 'koshto'], [/ব্যথা/g, 'betha']];
function normalize(t) {
  let s = (t || '').toLowerCase().replace(/[.,!?।]/g, ' ');
  VARIANTS.forEach(([re, to]) => (s = s.replace(re, to)));
  return s.replace(/\s+/g, ' ').trim();
}
const RX = {
  DISTRESS: /(buke.*(betha|koshto)|shash|shas nite|chest pain|can'?t breathe|bhishon koshto)/,
  SYMPTOM: /(matha ghur|matha betha|pet betha|dizzy|durbol|bomi|buk dhorfor|jor ashche)/,
  CHECK_DOSE: /(\bki\b|\?|kina).*(kheyechi|khawa hoyeche|oshudh|tablet)|(oshudh|tablet).*(\bki\b|kina)/,
  DENY: /(\bna\b|khaini|ekhono|ektu pore|pore khabo|pore)/,
  CONFIRM_DOSE: /(hyan|hoyeche|kheyechi|kheye niyechi|niyechi|done|yes|\bok\b)/,
};
// returns {intent, symptom}
function classify(text) {
  const s = normalize(text);
  if (!s) return { intent: 'NONE' };
  if (RX.DISTRESS.test(s)) return { intent: 'DISTRESS' };
  if (RX.SYMPTOM.test(s)) return { intent: 'REPORT_SYMPTOM', symptom: s.match(RX.SYMPTOM)[1] };
  if (RX.CHECK_DOSE.test(s) && !/khaini|ekhono/.test(s)) return { intent: 'CHECK_DOSE' };
  if (RX.DENY.test(s) && !/hyan/.test(s)) return { intent: 'DENY' };
  if (RX.CONFIRM_DOSE.test(s)) return { intent: 'CONFIRM_DOSE' };
  return { intent: 'UNKNOWN' };
}
if (typeof module !== 'undefined') module.exports = { classify, normalize };
