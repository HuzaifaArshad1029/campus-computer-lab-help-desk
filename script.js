const testButton = document.getElementById("test-404");
const result = document.getElementById("request-result");

testButton.addEventListener("click", async function () {
    result.textContent = "Sending the test request...";

    try {
        const response = await fetch("missing-resource-demo.txt");
        result.textContent = "The missing-resource request returned HTTP " + response.status + ".";
    } catch (error) {
        result.textContent = "The request could not reach the server. Check that the local server is running.";
    }
});
