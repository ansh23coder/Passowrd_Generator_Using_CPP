const $ = id => document.getElementById(id);

const password = $("password");
const generate = $("generate");
const lengthSlider = $("length");
const message = $("message");

lengthSlider.addEventListener("input", () => {
    $("lengthValue").textContent = lengthSlider.value;
});

generate.addEventListener("click", async () => {
    generate.disabled = true;
    message.textContent = "";

    const payload = {
        length: Number(lengthSlider.value),
        uppercase: $("uppercase").checked,
        lowercase: $("lowercase").checked,
        digits: $("digits").checked,
        symbols: $("symbols").checked,
        exclude_ambiguous: $("exclude_ambiguous").checked
    };

    try {
        const response = await fetch("/api/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload),
            cache: "no-store"
        });

        const data = await response.json();

        if (!response.ok) {
            const error = Array.isArray(data.detail)
                ? data.detail[0].msg
                : data.detail;

            throw new Error(error);
        }

        password.value = data.password;
        message.textContent = "Password generated successfully!";

    } catch (error) {
        password.value = "";
        message.textContent = error.message;

    } finally {
        generate.disabled = false;
    }
});

$("toggle").addEventListener("click", () => {
    const hidden = password.type === "password";

    password.type = hidden ? "text" : "password";
    $("toggle").textContent = hidden ? "Hide" : "Show";
});

$("copy").addEventListener("click", async () => {
    if (!password.value) {
        message.textContent = "Generate a password first.";
        return;
    }

    try {
        await navigator.clipboard.writeText(password.value);
        message.textContent = "Password copied!";
    } catch {
        message.textContent = "Clipboard access failed.";
    }
});
