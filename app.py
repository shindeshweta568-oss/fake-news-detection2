async function checkNews() {
    const news = document.getElementById("newsInput").value.trim();
    const resultDiv = document.getElementById("result");

    // Clear previous result
    resultDiv.innerHTML = "Checking...";

    if (news === "") {
        resultDiv.innerHTML = "Please enter some news text";
        return;
    }

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ text: news })
        });

        const data = await response.json();

        resultDiv.innerHTML = "Prediction: " + data.prediction;

        // Clear the textarea after prediction
        document.getElementById("newsInput").value = "";

    } catch (error) {
        resultDiv.innerHTML = "Error connecting to server";
    }
}
