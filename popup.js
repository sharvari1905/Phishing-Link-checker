document.getElementById("checkButton").addEventListener("click", async () => {
    const resultDiv = document.getElementById("result");

    resultDiv.textContent = "Checking website...";

    try {
        const tabs = await chrome.tabs.query({
            active: true,
            currentWindow: true
        });

        if (!tabs.length || !tabs[0].url) {
            throw new Error("Could not read current website URL");
        }

        const currentUrl = tabs[0].url;

        const response = await fetch("http://127.0.0.1:8000/check", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                url: currentUrl
            })
        });

        if (!response.ok) {
            throw new Error("API request failed: " + response.status);
        }

        const data = await response.json();

        const verdict = data.verdict || "Unknown";
        const score = data.score ?? data.risk_score ?? "Not available";
        const prediction = data.ml_prediction || "Unavailable";

        resultDiv.textContent =
            "Verdict: " + verdict +
            " | Risk Score: " + score +
            " | ML Prediction: " + prediction;

    } catch (error) {
        console.error(error);
        resultDiv.textContent =
            "Error: Could not connect to the Phishing Checker API.";
    }
});