function goBack() {
    if (window.history.length > 1) {
        window.history.back();
    } else {
        window.location.href = "/";
    }
}

document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll(".role-card input").forEach((input) => {
        input.addEventListener("change", function () {
            document.querySelectorAll(".role-card").forEach((card) => {
                card.classList.remove("selected");
            });
            this.closest(".role-card").classList.add("selected");
        });
    });
});
