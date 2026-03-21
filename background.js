chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {

    if (changeInfo.status === "complete" && tab.url) {

        if (!tab.url.startsWith("http")) return;

        fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({url: tab.url})
        })
        .then(res => res.json())
        .then(data => {

            if (data.result === "Phishing") {

                chrome.scripting.executeScript({
                    target: {tabId: tabId},
                    func: (score) => {

                        // Prevent duplicate overlay
                        if (document.getElementById("phishing-warning")) return;

                        let overlay = document.createElement("div");
                        overlay.id = "phishing-warning";

                        overlay.innerHTML = `
                        <div style="
                            position:fixed;
                            top:0;
                            left:0;
                            width:100%;
                            height:100%;
                            background:rgba(2,6,23,0.95);
                            color:white;
                            display:flex;
                            justify-content:center;
                            align-items:center;
                            z-index:999999;
                            font-family:Arial;
                        ">
                            <div style="
                                background:#0f172a;
                                padding:40px;
                                border-radius:12px;
                                text-align:center;
                                width:500px;
                                box-shadow:0 0 20px rgba(0,0,0,0.5);
                            ">
                                <h1 style="color:#ef4444;font-size:32px;">
                                    Security Warning
                                </h1>

                                <p style="font-size:18px;margin-top:10px;">
                                    This website has been identified as a potential phishing threat.
                                </p>

                                <div style="
                                    margin-top:20px;
                                    font-size:22px;
                                    font-weight:bold;
                                    color:#facc15;
                                ">
                                    Risk Score: ${score}%
                                </div>

                                <p style="margin-top:15px;font-size:16px;">
                                    Avoid entering passwords, banking details, or personal information.
                                </p>

                                <button id="leaveBtn" style="
                                    margin-top:25px;
                                    padding:12px 20px;
                                    font-size:16px;
                                    background:#22c55e;
                                    border:none;
                                    border-radius:8px;
                                    cursor:pointer;
                                ">
                                    Go Back to Safety
                                </button>

                                <button id="stayBtn" style="
                                    margin-top:10px;
                                    padding:10px 18px;
                                    font-size:14px;
                                    background:#374151;
                                    border:none;
                                    border-radius:8px;
                                    color:white;
                                    cursor:pointer;
                                ">
                                    Continue Anyway
                                </button>
                            </div>
                        </div>
                        `;

                        document.body.appendChild(overlay);

                        document.getElementById("leaveBtn").onclick = () => {
                            history.back();
                        };

                        document.getElementById("stayBtn").onclick = () => {
                            overlay.remove();
                        };

                    },
                    args: [data.score]
                });

            }

        })
        .catch(err => console.log("Extension error:", err));
    }
});