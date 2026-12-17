
// ==============================
// FAKE NEWS DETECTION SYSTEM
// Frontend Functionality
// ==============================

const newsInput = document.getElementById("newsInput");
const checkBtn = document.getElementById("checkBtn");
const clearBtn = document.getElementById("clearBtn");

const charCount = document.getElementById("charCount");
const loading = document.getElementById("loading");
const result = document.getElementById("result");
const prediction = document.getElementById("prediction");
const confidenceFill = document.getElementById("confidenceFill");
const confidenceText = document.getElementById("confidenceText");
const errorMessage = document.getElementById("errorMessage");

// Update character count
newsInput.addEventListener("input", function () {
    charCount.textContent = `${newsInput.value.length} characters`;
});

// Clear article
clearBtn.addEventListener("click", function () {
    newsInput.value = "";
    charCount.textContent = "0 characters";

    result.classList.add("hidden");
    errorMessage.classList.add("hidden");

    newsInput.focus();
});

// Analyze news article
checkBtn.addEventListener("click", async function () {

    const newsText = newsInput.value.trim();

    // Validate input
    if (!newsText) {
        errorMessage.textContent = "Please enter a news article first.";
        errorMessage.classList.remove("hidden");
        result.classList.add("hidden");
        return;
    }

    // Reset previous results
    result.classList.add("hidden");
    errorMessage.classList.add("hidden");

    // Show loading
    loading.classList.remove("hidden");
    checkBtn.disabled = true;
    checkBtn.textContent = "Analyzing...";

    try {

        // Send article to Flask API
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                news: newsText
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to analyze the article.");
        }

        // Display prediction
        prediction.textContent = data.prediction;

        confidenceText.textContent =
            `${data.confidence}% confidence`;

        confidenceFill.style.width = `${data.confidence}%`;

        // Set result colors
        if (data.prediction === "FAKE NEWS") {
            prediction.style.color = "#D94343";
            confidenceFill.style.backgroundColor = "#D94343";
        } else {
            prediction.style.color = "#168653";
            confidenceFill.style.backgroundColor = "#168653";
        }

        result.classList.remove("hidden");

    } catch (error) {

        errorMessage.textContent = error.message;
        errorMessage.classList.remove("hidden");

    } finally {

        // Hide loading and restore button
        loading.classList.add("hidden");
        checkBtn.disabled = false;
        checkBtn.textContent = "Check News";

    }

});
