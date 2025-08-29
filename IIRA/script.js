function makeCall() {
  const service = document.getElementById("service").value;

  fetch("http://127.0.0.1:5000/start-call", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ service: service })
  })
  .then(res => res.json())
  .then(data => {
    document.getElementById("status").innerText = data.message;
  })
  .catch(err => {
    document.getElementById("status").innerText = "Error: " + err;
  });
}
