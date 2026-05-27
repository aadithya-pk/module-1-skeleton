async function loadData() {

    const response = await fetch("http://localhost:8000/api/data");

    const data = await response.json();

    document.getElementById("output").innerText =
        JSON.stringify(data, null, 2);
}