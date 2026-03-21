async function checkUrl(url) {
    try {
        const response = await fetch("http://127.0.0.1:5000/check_url", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ url })
        });
        const data = await response.json();
        return data.is_phishing; // True or False
    } catch (err) {
        console.error("Backend connection error:", err);
        return false;
    }
}

function showWarningOverlay() {
    const overlay = document.createElement("div");
    overlay.id = "phishing-warning-overlay";
    overlay.style.position = "fixed";
    overlay.style.top = "0";
    overlay.style.left = "0";
    overlay.style.width = "100%";
    overlay.style.height = "100%";
    overlay.style.backgroundColor = "rgba(255, 0, 0, 0.8)";
    overlay.style.color = "#fff";
    overlay.style.fontSize = "24px";
    overlay.style.fontWeight = "bold";
    overlay.style.display = "flex";
    overlay.style.justifyContent = "center";
    overlay.style.alignItems = "center";
    overlay.style.zIndex = "999999";
    overlay.innerText = "⚠️ Warning: This site may be phishing!";
    document.body.appendChild(overlay);
}

(async () => {
    const url = window.location.href;
    const isPhishing = await checkUrl(url);
    if (isPhishing) showWarningOverlay();
})();