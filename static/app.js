const $ = (sel) => document.querySelector(sel);
let students = [];

const AVATAR_COLORS = ["#4f46e5", "#0891b2", "#059669", "#d97706", "#db2777", "#7c3aed", "#dc2626"];

/* ---------- API layer ---------- */
async function request(url, options = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) throw new Error(`Request failed (${res.status})`);
  return res.status === 204 ? null : res.json();
}
const api = {
  list: () => request("/students"),
  create: (data) => request("/students", { method: "POST", body: JSON.stringify(data) }),
  update: (id, data) => request(`/students/${id}`, { method: "PUT", body: JSON.stringify(data) }),
  remove: (id) => request(`/students/${id}`, { method: "DELETE" }),
};

/* ---------- Helpers ---------- */
function escapeHtml(value) {
  const el = document.createElement("div");
  el.textContent = value ?? "";
  return el.innerHTML;
}
function initials(name) {
  return name.trim().split(/\s+/).slice(0, 2).map((w) => w[0]).join("").toUpperCase();
}
function colorFor(id) {
  return AVATAR_COLORS[id % AVATAR_COLORS.length];
}
let toastTimer;
function toast(message, isError = false) {
  const el = $("#toast");
  el.textContent = message;
  el.className = "toast show" + (isError ? " error" : "");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => (el.className = "toast"), 2500);
}
function validate(form) {
  let ok = true;
  form.querySelectorAll("input[required]").forEach((input) => {
    const bad = !input.value.trim() || (input.type === "email" && !input.checkValidity());
    input.classList.toggle("invalid", bad);
    if (bad) ok = false;
  });
  return ok;
}

/* ---------- Rendering ---------- */
function renderStats() {
  $("#statTotal").textContent = students.length;
  const courses = new Set(students.map((s) => s.course).filter(Boolean));
  $("#statCourses").textContent = courses.size;
  $("#statLatest").textContent = students.length ? students[students.length - 1].name : "-";
}

function render() {
  const q = $("#search").value.trim().toLowerCase();
  const visible = students.filter((s) =>
    [s.name, s.email, s.course].some((f) => (f || "").toLowerCase().includes(q))
  );

  $("#rows").innerHTML = visible
    .map(
      (s) => `
      <tr>
        <td class="muted">${s.id}</td>
        <td>
          <div class="person">
            <span class="avatar" style="background:${colorFor(s.id)}">${escapeHtml(initials(s.name))}</span>
            <div>
              <div class="person__name">${escapeHtml(s.name)}</div>
              <div class="person__email">${escapeHtml(s.email)}</div>
            </div>
          </div>
        </td>
        <td>${s.course ? `<span class="pill">${escapeHtml(s.course)}</span>` : '<span class="muted">-</span>'}</td>
        <td>
          <div class="actions">
            <button class="btn btn--sm" data-action="edit" data-id="${s.id}">Edit</button>
            <button class="btn btn--sm btn--danger" data-action="delete" data-id="${s.id}">Delete</button>
          </div>
        </td>
      </tr>`
    )
    .join("");

  $("#empty").hidden = visible.length > 0;
  renderStats();
}

async function load() {
  try {
    students = await api.list();
    render();
  } catch (err) {
    toast("Could not load students", true);
  }
}

/* ---------- Events ---------- */
$("#addForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const form = e.target;
  if (!validate(form)) return toast("Please enter a valid name and email", true);
  try {
    await api.create({
      name: form.name.value.trim(),
      email: form.email.value.trim(),
      course: form.course.value.trim(),
    });
    form.reset();
    toast("Student added");
    load();
  } catch (err) {
    toast(err.message, true);
  }
});

$("#search").addEventListener("input", render);

$("#rows").addEventListener("click", async (e) => {
  const btn = e.target.closest("button[data-action]");
  if (!btn) return;
  const id = Number(btn.dataset.id);
  const student = students.find((s) => s.id === id);

  if (btn.dataset.action === "edit") {
    $("#editId").value = id;
    $("#editName").value = student.name;
    $("#editEmail").value = student.email;
    $("#editCourse").value = student.course || "";
    $("#editDialog").showModal();
  } else if (confirm(`Delete ${student.name}?`)) {
    try {
      await api.remove(id);
      toast("Student deleted");
      load();
    } catch (err) {
      toast(err.message, true);
    }
  }
});

$("#editCancel").addEventListener("click", () => $("#editDialog").close());

$("#editForm").addEventListener("submit", async (e) => {
  const form = e.target;
  if (!validate(form)) return e.preventDefault();
  try {
    await api.update($("#editId").value, {
      name: $("#editName").value.trim(),
      email: $("#editEmail").value.trim(),
      course: $("#editCourse").value.trim(),
    });
    toast("Student updated");
    load();
  } catch (err) {
    toast(err.message, true);
  }
});

load();
