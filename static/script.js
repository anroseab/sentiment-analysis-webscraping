async function analyze() {
  const url = document.getElementById("url").value;
  document.getElementById("results").innerHTML = "Analyzing product reviews...";

  const res = await fetch("/analyze", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({url})
  });

  const data = await res.json();
  let html = "";

  data.forEach(r => {
    html += `
      <div class="card ${r.sentiment}">
        <b>${r.sentiment}</b> | ${r.aspect}
        <p>${r.review}</p>
      </div>
    `;
  });

  document.getElementById("results").innerHTML = html;
}
