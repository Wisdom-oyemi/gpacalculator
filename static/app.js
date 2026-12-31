const schemeSelect = document.querySelector("#scheme");
const courses = document.querySelector("#courses");
const result = document.querySelector("#result");
let schemes = {};

function fillGrades(select) {
  const previous = select.value;
  const grades = Object.keys(schemes[schemeSelect.value].points);
  select.replaceChildren(...grades.map(g => new Option(g)));
  if (grades.includes(previous)) select.value = previous;
}

function addCourse() {
  const row = document.querySelector("#row").content.firstElementChild.cloneNode(true);
  fillGrades(row.querySelector(".grade"));
  row.querySelector(".remove").onclick = () => {
    row.remove();
    result.textContent = "";
  };
  courses.append(row);
}

async function calculate(event) {
  event.preventDefault();
  const body = {
    scheme: schemeSelect.value,
    courses: [...courses.children].map(row => ({
      name: row.querySelector(".name").value,
      credits: row.querySelector(".credits").value,
      grade: row.querySelector(".grade").value,
    })),
  };
  try {
    const response = await fetch("/api/gpa", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    const data = await response.json();
    result.textContent = response.ok ? `GPA: ${data.gpa.toFixed(2)}` : data.error;
  } catch {
    result.textContent = "Could not reach the server. Check that app.py is running.";
  }
}

async function start() {
  schemes = await (await fetch("/api/schemes")).json();
  for (const [id, scheme] of Object.entries(schemes)) {
    schemeSelect.add(new Option(scheme.name, id));
  }
  schemeSelect.onchange = () => {
    courses.querySelectorAll(".grade").forEach(fillGrades);
    result.textContent = "";
  };
  document.querySelector("#add").onclick = addCourse;
  document.querySelector("#form").onsubmit = calculate;
  addCourse();
}

start();
