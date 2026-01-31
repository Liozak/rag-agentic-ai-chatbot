async function sendQuery() {
    const query = document.getElementById("query").value;
    const responseDiv = document.getElementById("response");

    if (!query.trim()) {
        responseDiv.innerText = "Please enter a question.";
        return;
    }

    responseDiv.innerText = "Thinking...";

    try {
        const res = await fetch("http://127.0.0.1:8000/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ query: query })
        });

        const data = await res.json();
        responseDiv.innerText = data.answer || "No response received.";
    } catch (error) {
        responseDiv.innerText = "Error connecting to backend.";
        console.error(error);
    }
}
