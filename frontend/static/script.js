let fileContent = "";

document.getElementById("fileInput").addEventListener("change", function(e) {
    const file = e.target.files[0];
    document.getElementById("fileName").innerText = file.name;

    const reader = new FileReader();

    reader.onload = function(event) {
        fileContent = event.target.result;
    };

    reader.readAsText(file); // works for txt (PDF needs backend)
});


async function uploadResume() {

    if (!fileContent) {
        alert("Please upload a resume first!");
        return;
    }

    const res = await fetch("/search", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: fileContent })
    });

    const data = await res.json();

    const container = document.getElementById("results");
    container.innerHTML = "";

    data.forEach(job => {
        const div = document.createElement("div");
        div.className = "job";

        div.innerHTML = `
            <h3>${job.title}</h3>
            <p>${job.description}</p>
        `;

        container.appendChild(div);
    });
}