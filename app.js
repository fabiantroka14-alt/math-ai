const gradeButtons = [...document.querySelectorAll(".grade")];
let selectedGrade = "10";
gradeButtons.forEach(btn => btn.addEventListener("click", () => {
  selectedGrade = btn.dataset.grade;
  gradeButtons.forEach(b => b.classList.toggle("active", b === btn));
}));
const $ = id => document.getElementById(id);
function loadSample(grade, exercise, topic) {
  selectedGrade = grade;
  gradeButtons.forEach(b => b.classList.toggle("active", b.dataset.grade === grade));
  $("exercise").value = exercise;
  $("topic").value = topic;
  $("solution").focus();
  $("result").hidden = true;
  window.scrollTo({top: $("exercise").getBoundingClientRect().top + window.scrollY - 100, behavior:"smooth"});
}
$("useSample").addEventListener("click", () => loadSample("10","Zgjidh ekuacionin: 3x − 7 = 11.","Ekuacione dhe inekuacione"));
document.querySelectorAll(".sample-use").forEach(btn => btn.addEventListener("click", () =>
  loadSample(btn.dataset.grade, btn.dataset.exercise, btn.dataset.topic)
));
$("checkBtn").addEventListener("click", async () => {
  const exercise = $("exercise").value.trim();
  const solution = $("solution").value.trim();
  const result = $("result");
  if (!exercise || !solution) {
    result.hidden = false; result.className = "result error";
    result.textContent = "Plotëso fushën e ushtrimit dhe zgjidhjen tënde përpara kontrollit.";
    return;
  }
  $("checkBtn").disabled = true; $("loading").hidden = false; result.hidden = true;
  try {
    const res = await fetch("/api/check", {
      method:"POST", headers:{"Content-Type":"application/json"},
      body:JSON.stringify({grade:selectedGrade, topic:$("topic").value, exercise, solution})
    });
    const data = await res.json();
    result.hidden = false;
    result.className = data.ok ? "result" : "result error";
    result.textContent = data.ok ? data.feedback : (data.error || "Ndodhi një gabim.");
  } catch (e) {
    result.hidden = false; result.className = "result error";
    result.textContent = "Nuk u lidhëm me serverin. Kontrollo internetin dhe provo përsëri.";
  } finally {
    $("checkBtn").disabled = false; $("loading").hidden = true;
  }
});
