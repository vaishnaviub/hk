async function startAudit() {
  const url = document.getElementById("website-url").value;
  if (!url) {
    alert("Please enter a website URL");
    return;
  }

  // Hide previous results and show loading
  document.getElementById("results-section").classList.add("hidden");
  document.getElementById("loading-section").classList.remove("hidden");

  let progress = 0;
  const progressBar = document.getElementById("progress");
  const progressText = document.getElementById("progress-text");

  // Simulated progress bar
  const interval = setInterval(() => {
    if (progress < 90) {
      progress += 10;
      progressBar.style.width = progress + "%";
      progressText.innerText = progress + "% complete";
    }
  }, 500);

  // Send request to backend
  const response = await fetch("/scan", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url: url })
  });

  const data = await response.json();

  clearInterval(interval);
  progressBar.style.width = "100%";
  progressText.innerText = "100% complete";

  setTimeout(() => {
    document.getElementById("loading-section").classList.add("hidden");
    document.getElementById("results-section").classList.remove("hidden");

    // Overall score
    document.getElementById("overall-score").innerText = data.overall_score;

    // Categories
    document.getElementById("security-score").innerText = data.categories.security.score;
    document.getElementById("security-issues").innerText = data.categories.security.issues;

    document.getElementById("performance-score").innerText = data.categories.performance.score;
    document.getElementById("performance-issues").innerText = data.categories.performance.issues;
    document.getElementById("load-time").innerText = "Load time: " + data.categories.performance.load_time;

    document.getElementById("seo-score").innerText = data.categories.seo.score;
    document.getElementById("seo-issues").innerText = data.categories.seo.issues;

    document.getElementById("accessibility-score").innerText = data.categories.accessibility.score;
    document.getElementById("accessibility-issues").innerText = data.categories.accessibility.issues;
  }, 1000);
}

function showTab(tab) {
  // Hide all tabs
  document.querySelectorAll(".tab-content").forEach(el => el.classList.add("hidden"));
  document.querySelectorAll(".tab-button").forEach(el => el.classList.remove("active"));

  // Show selected
  document.getElementById("tab-" + tab).classList.remove("hidden");
  event.target.classList.add("active");
}

function showTab(tab) {
  // Hide all tabs
  document.querySelectorAll(".tab-content").forEach(el => el.classList.add("hidden"));
  document.querySelectorAll(".tab-button").forEach(el => el.classList.remove("active"));

  // Show selected
  document.getElementById("tab-" + tab).classList.remove("hidden");
  event.target.classList.add("active");
}

