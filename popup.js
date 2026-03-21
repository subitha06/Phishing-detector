document.getElementById("scan").onclick = async () => {

    let [tab] = await chrome.tabs.query({active: true, currentWindow: true});

    let res = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({url: tab.url})
    });

    let data = await res.json();

    let box = document.getElementById("resultBox");

    if(data.result === "Phishing"){
        box.innerHTML = `
        <div class="box phish">
            ⚠️ PHISHING DETECTED
            <div class="score">Risk: ${data.score}%</div>
        </div>`;
    } else {
        box.innerHTML = `
        <div class="box safe">
            ✅ SAFE WEBSITE
            <div class="score">Risk: ${data.score}%</div>
        </div>`;
    }
};