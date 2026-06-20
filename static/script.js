async function analyzeNews() {
    const title = document.getElementById("title").value.trim();
    const text = document.getElementById("text").value.trim();
    const btn = document.getElementById("analyzeBtn");

    if (!title && !text) {
        alert("Please enter a headline or article text.");
        return;
    }

    btn.disabled = true;
    btn.textContent = "Analyzing...";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({title, text})
        });

        const result = await response.json();
        showResult(result);
    } catch (error) {
        alert("Something went wrong: " + error);
    } finally {
        btn.disabled = false;
        btn.textContent = "🔍 Analyze News";
    }
}

function clearForm() {
    document.getElementById("title").value = "";
    document.getElementById("text").value = "";
    document.getElementById("resultBox").classList.add("hidden");
    document.getElementById("emptyState").classList.remove("hidden");
}

function showResult(result) {
    document.getElementById("emptyState").classList.add("hidden");
    document.getElementById("resultBox").classList.remove("hidden");

    const verdict = result.verdict || "UNCERTAIN";
    const confidence = Number(result.confidence || 0);

    const badge = document.getElementById("verdictBadge");
    badge.textContent = verdict === "REAL" ? "✅ REAL" : verdict === "FAKE" ? "🚫 FAKE" : "⚠️ UNCERTAIN";
    badge.className = "verdict-badge " + verdict.toLowerCase();

    document.getElementById("confidenceText").textContent = confidence.toFixed(1) + "%";
    document.getElementById("confidenceBar").style.width = Math.max(0, Math.min(confidence, 100)) + "%";

    document.getElementById("explanation").textContent = result.explanation || "";
    document.getElementById("advice").textContent = result.advice || "";

    document.getElementById("modelScore").textContent = result.model_score == null ? "N/A" : result.model_score + "%";
    document.getElementById("webScore").textContent = result.web_score == null ? "N/A" : result.web_score + "%";
    document.getElementById("sourcesChecked").textContent = result.sources_checked || 0;

    const sourcesSection = document.getElementById("sourcesSection");
    const sourcesList = document.getElementById("sourcesList");
    sourcesList.innerHTML = "";

    const sources = result.matched_sources || [];
    if (sources.length > 0) {
        sourcesSection.classList.remove("hidden");
        sources.forEach(source => {
            const div = document.createElement("div");
            div.className = "source-card";
            const url = source.url || "#";
            div.innerHTML = `
                <strong>${escapeHtml(source.title || "Untitled")}</strong>
                <span>${escapeHtml(source.source || "Unknown source")}</span><br>
                <a href="${url}" target="_blank" rel="noopener noreferrer">${escapeHtml(url)}</a>
            `;
            sourcesList.appendChild(div);
        });
    } else {
        sourcesSection.classList.add("hidden");
    }
}

function escapeHtml(value) {
    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}
