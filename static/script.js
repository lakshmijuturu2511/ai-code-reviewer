async function analyzeCode() {
    const code = document.getElementById("code").value;

    const response = await fetch("/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ code })
    });

    const data = await response.json();

    document.getElementById("result").innerText =
        "Static Analysis:\n" + data.static_analysis.join("\n") +
        "\n\nAI Suggestions:\n" + data.ai_suggestions;
}