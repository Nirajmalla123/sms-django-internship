
document.addEventListener("DOMContentLoaded", function () {
    const button = document.getElementById("sidebar-toggle");
    const sidebar = document.getElementById("sidebar");

    if (button && sidebar) {
        button.addEventListener("click", function () {
            sidebar.classList.toggle("hidden");

            const isExpanded = !sidebar.classList.contains("hidden");
            button.setAttribute("aria-expanded", isExpanded);
        });
    }
});
