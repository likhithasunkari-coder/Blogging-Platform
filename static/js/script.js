function validateForm() {
    alert("Form Submitted");
}
function togglePassword() {
    var passwordField = document.getElementById("password");

    if (passwordField.type === "password") {
        passwordField.type = "text";
    } else {
        passwordField.type = "password";
    }
}
function toggleComments(blogId) {
    var commentSection = document.getElementById("comments-" + blogId);

    if (commentSection.style.display === "none" || commentSection.style.display === "") {
        commentSection.style.display = "block";
    } else {
        commentSection.style.display = "none";
    }
}