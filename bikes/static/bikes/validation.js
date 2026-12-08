"use strict";

const bikeForm = document.querySelector("#bike-form");
const requiredInputs = bikeForm.querySelectorAll("input[required]");

for (const input of requiredInputs) {
    input.addEventListener("input", () => input.setCustomValidity(""));
}

bikeForm.addEventListener("submit", (event) => {
    for (const input of requiredInputs) {
        input.setCustomValidity(input.value.trim() ? "" : "Please fill in this field.");
    }

    if (!bikeForm.reportValidity()) {
        event.preventDefault();
    }
});
