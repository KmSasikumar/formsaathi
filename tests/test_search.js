// Node tests for FormSaathi retrieval. Run: node tests/test_search.js
global.window = {};
require("../data.js");
global.window.FORMSAATHI_DATA = window.FORMSAATHI_DATA;
const { search } = require("../app.js");
let pass = 0, fail = 0;
function check(name, q, expectId) {
  const hits = search(q);
  const ok = hits.length && hits[0].id === expectId;
  console.log((ok ? "PASS" : "FAIL") + " " + name + " -> " + (hits[0] ? hits[0].id : "none"));
  ok ? pass++ : fail++;
}
check("income", "What is annual family income?", "annual-income");
check("address", "permanent address vs correspondence address", "permanent-address");
check("cgpa", "convert cgpa to percentage", "cgpa-percentage");
check("photo", "photo signature upload size kb failing", "photo-signature");
check("ctc", "expected ctc salary fresher", "expected-ctc");
check("domicile", "domicile certificate why needed", "domicile");
check("ifsc", "where is ifsc code bank", "bank-ifsc");
check("gap", "explain gap year drop", "gap-year");
console.log(pass + " passed, " + fail + " failed");
process.exit(fail ? 1 : 0);
