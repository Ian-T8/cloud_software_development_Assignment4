const inputImg = document.getElementById("userImg");
const preview = document.getElementById("previewImg");

//For image preview
inputImg.addEventListener("change", function (e) {
    e.preventDefault();

    const file = e.target.files[0];

    if (file) {
        preview.src = URL.createObjectURL(file);
        preview.style.display = 'block';
    }
});

const submit_form = document.getElementById("userImageForm");
const message = document.getElementById("message");
const url = "http://127.0.0.1:5000/processImage";


submit_form.addEventListener("submit", async function (e) {
    e.preventDefault();

    const file = inputImg.files[0];

    if (!file) {
        message.hidden = false;
        message.textContent = "Please upload an image for classification.";
        return;
    }

    const formData = new FormData();
    formData.append("image", file);

    try {
        const response = await fetch(url, {
            method: "POST",
            body: formData
    });

        const data = await response.json();

        console.log(JSON.stringify(data, null, 2));

        if(!response.ok){
            message.textContent = "Server error"
        }

        const prediction = data.prediction;
        const classification = data.classification;

        message.hidden = false;
        if(classification === 0){
            message.textContent = `The animal is a cat. The prediction is value is ${prediction.toFixed(4)}.`;
        }
        else{
            message.textContent = `The animal is a dog. The prediction value is ${prediction.toFixed(4)}`;
        }
        
    }
    catch (error) {
        console.error("Error:", error);
        message.hidden = false;
        message.textContent = "Error:" + error.message;
    }
});