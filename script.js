function checkSMS() {
    const message = document.getElementById("smsInput").value;
    fetch("http://127.0.0.1:5000/predict", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ sms: message })
    })
      .then(res => res.json())
      .then(data => {
        document.getElementById("result").innerText =
          "Prediction: " + data.prediction;
      })
      .catch(err => {
        document.getElementById("result").innerText = "Error: " + err;
      });
  }
  