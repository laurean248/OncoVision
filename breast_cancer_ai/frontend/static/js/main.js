function validateUpload() {
    const fileInput = document.getElementById("fileInput");
    if (!fileInput.value) {
        alert("Please select an image first!");
        return false;
    }
    return true;
}
