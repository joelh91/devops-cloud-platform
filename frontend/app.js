async function loadServices() {

    const response = await fetch("/api/services");

    const data = await response.json();

    const container = document.getElementById("services");

    container.innerHTML = "";

    data.services.forEach(service => {

        const div = document.createElement("div");

        div.className = "service";

        div.innerHTML = `
            <strong>${service.name}</strong>
            <p>URL: ${service.url}</p>
            <p>Status: ${service.status}</p>
        `;

        container.appendChild(div);
    });
}


document
    .getElementById("service-form")
    .addEventListener("submit", async function(event) {

        event.preventDefault();

        const name =
            document.getElementById("name").value;

        const url =
            document.getElementById("url").value;

        await fetch("/api/services", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                name: name,
                url: url
            })
        });

        document.getElementById("name").value = "";
        document.getElementById("url").value = "";

        loadServices();
    });


loadServices();
