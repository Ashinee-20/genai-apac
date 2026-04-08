const form = document.getElementById("workflow-form");
const queryInput = document.getElementById("query");
const statusPill = document.getElementById("status-pill");
const resultsContainer = document.getElementById("results-container");
const executeButton = document.getElementById("execute-button");
const buttonSpinner = document.getElementById("button-spinner");
const buttonText = document.getElementById("button-text");
const runStatus = document.getElementById("run-status");
const sampleQuestions = document.querySelectorAll(".sample-question");

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function renderUpdates(updates) {
  if (!updates?.length) {
    return "<div class=\"empty-state\">No updates found.</div>";
  }

  const cards = updates
    .map(
      (item, index) => `
        <article class="card">
          <div class="card-topline">
            <span class="card-index">0${index + 1}</span>
            <span class="card-meta">${escapeHtml(item.source)}</span>
          </div>
          <h3>${escapeHtml(item.title)}</h3>
          <p>${escapeHtml(item.summary)}</p>
          <p><a href="${escapeHtml(item.url)}" target="_blank" rel="noreferrer">Read source</a></p>
        </article>
      `
    )
    .join("");

  return `
    <section class="result-section">
      <h3>Top Updates</h3>
      <div class="card-list">${cards}</div>
    </section>
  `;
}

function renderTasks(tasks) {
  const items = (tasks || [])
    .map((task) => `<li><strong>${escapeHtml(task.title)}</strong> ${task.due_hint ? `<span class="inline-meta">${escapeHtml(task.due_hint)}</span>` : ""}</li>`)
    .join("");

  return `
    <section class="result-section">
      <h3>Action Items</h3>
      <ul class="task-list">${items || "<li>No tasks created.</li>"}</ul>
    </section>
  `;
}

function renderNotes(notes) {
  const items = (notes || [])
    .map((note) => `<li><strong>${escapeHtml(note.title || "Note")}</strong>: ${escapeHtml(note.content || "")}</li>`)
    .join("");

  return `
    <section class="result-section">
      <h3>Saved Notes</h3>
      <ul class="note-list">${items || "<li>No notes saved.</li>"}</ul>
    </section>
  `;
}

function renderSchedule(schedules) {
  const schedule = schedules?.[0];
  if (!schedule) {
    return `
      <section class="result-section">
        <h3>Schedule</h3>
        <p>No schedule was requested in this prompt.</p>
      </section>
    `;
  }

  const badge = schedule.created
    ? '<span class="status-badge success">Calendar Event Created</span>'
    : schedule.provider === "google-calendar"
      ? '<span class="status-badge warning">Calendar Not Confirmed</span>'
      : '<span class="status-badge muted">Suggested Slot</span>';

  const status = schedule.created
    ? "Your Google Calendar event was created successfully."
    : schedule.provider === "google-calendar"
      ? "Google Calendar was selected, but event creation was not confirmed."
      : "A suggested reading slot was prepared in mock mode.";

  const link = schedule.event_link
    ? `<p><a class="event-link" href="${escapeHtml(schedule.event_link)}" target="_blank" rel="noreferrer">Open calendar event</a></p>`
    : "";

  return `
    <section class="result-section">
      <div class="schedule-head">
        <h3>Schedule</h3>
        ${badge}
      </div>
      <p><strong>${escapeHtml(schedule.title)}</strong></p>
      <p>${escapeHtml(schedule.starts_at)} to ${escapeHtml(schedule.ends_at)}</p>
      <p>${escapeHtml(status)}</p>
      ${link}
    </section>
  `;
}

function renderTrace(trace) {
  const items = (trace || []).map((step) => `<li>${escapeHtml(step)}</li>`).join("");
  return `
    <section class="result-section">
      <h3>Agent Trace</h3>
      <ol class="trace-list">${items}</ol>
    </section>
  `;
}

function renderSummary(data) {
  return `
    <section class="result-section summary-grid">
      <div>
        <h3>Summary</h3>
        <p><strong>Request:</strong> ${escapeHtml(data.query)}</p>
        <p><strong>Mode:</strong> ${escapeHtml((data.mode || "").toUpperCase())}</p>
      </div>
      <div class="summary-stats">
        <div class="stat"><span class="stat-value">${data.updates?.length || 0}</span><span class="stat-label">Updates</span></div>
        <div class="stat"><span class="stat-value">${data.tasks?.length || 0}</span><span class="stat-label">Tasks</span></div>
        <div class="stat"><span class="stat-value">${data.notes?.length || 0}</span><span class="stat-label">Notes</span></div>
      </div>
    </section>
  `;
}

function setLoading(isLoading) {
  executeButton.disabled = isLoading;
  buttonSpinner.classList.toggle("hidden", !isLoading);
  runStatus.classList.toggle("hidden", !isLoading);
  runStatus.setAttribute("aria-hidden", String(!isLoading));
  buttonText.textContent = isLoading ? "Running" : "Execute";
  statusPill.textContent = isLoading ? "running" : statusPill.textContent;
}

function resetIdleState() {
  statusPill.textContent = "idle";
  executeButton.disabled = false;
  buttonSpinner.classList.add("hidden");
  runStatus.classList.add("hidden");
  runStatus.setAttribute("aria-hidden", "true");
  buttonText.textContent = "Execute";
}

sampleQuestions.forEach((button) => {
  button.addEventListener("click", () => {
    queryInput.value = button.dataset.question || "";
    queryInput.focus();
    queryInput.scrollIntoView({ behavior: "smooth", block: "center" });
  });
});

resetIdleState();
window.addEventListener("pageshow", resetIdleState);

document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "visible" && statusPill.textContent.toLowerCase() === "idle") {
    resetIdleState();
  }
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const query = queryInput.value.trim();
  const createCalendarEvent = document.getElementById("calendar").checked;

  if (!query) {
    resultsContainer.innerHTML = '<div class="empty-state">Please enter a request first.</div>';
    return;
  }

  setLoading(true);
  resultsContainer.innerHTML = '<div class="empty-state">Working on your request. Fetching updates, saving notes, and checking your schedule.</div>';

  try {
    const response = await fetch("/api/workflow", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        user_id: "demo-user",
        query,
        create_calendar_event: createCalendarEvent,
      }),
    });

    if (!response.ok) {
      throw new Error(`Request failed with status ${response.status}`);
    }

    const data = await response.json();
    statusPill.textContent = data.mode || "done";
    resultsContainer.innerHTML = [
      renderSummary(data),
      renderUpdates(data.updates),
      renderTasks(data.tasks),
      renderNotes(data.notes),
      renderSchedule(data.schedules),
      renderTrace(data.trace),
    ].join("");
  } catch (error) {
    statusPill.textContent = "error";
    resultsContainer.innerHTML = `<div class="empty-state">${escapeHtml(error.message)}</div>`;
  } finally {
    setLoading(false);
  }
});

