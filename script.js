async function search() {
    const text = document.getElementById("text").value;
    const pattern = document.getElementById("pattern").value;

    const res = await fetch("/api/search", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text, pattern })
    });

    const data = await res.json();

    document.getElementById("result").innerText =
        "Result index: " + data.result;
}