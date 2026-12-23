const rows = [...document.querySelectorAll(".entry")];
const search = document.querySelector(".search input");
const priority = document.querySelector(".board select");
const cards = document.querySelectorAll("[data-mode]");
const mine = row => row.dataset.own === "mine";
document.querySelector("#ownCount").textContent = rows.filter(mine).length;
document.querySelector("#highCount").textContent = rows.filter(row => row.dataset.priority === "High").length;

function filterTickets() {
    const personal = location.hash === "#mine";
    const query = search.value.trim().toLowerCase();
    document.querySelector("#heading").textContent = personal ? "My tickets" : "All tickets";
    document.querySelector("#mine").classList.toggle("active", personal);
    document.querySelector(".navlinks a").classList.toggle("active", !personal);
    rows.forEach(row => {
        row.hidden = (personal && !mine(row)) ||
            (priority.value && row.dataset.priority !== priority.value) ||
            !row.textContent.toLowerCase().includes(query);
    });
    document.querySelector("#empty").hidden = !rows.length || rows.some(row => !row.hidden);
}
function switchMode() {
    search.value = "";
    priority.value = location.hash === "#high" ? "High" : "";
    filterTickets();
}
cards.forEach(card => card.onclick = () => {
    location.hash = card.dataset.mode;
    switchMode();
});
window.addEventListener("hashchange", switchMode);
search.oninput = filterTickets;
priority.onchange = () => {
    if (location.hash === "#high") history.replaceState(null, "", location.pathname);
    filterTickets();
};
switchMode();

// The distribution covers all tickets, even while the list is filtered.
let angle = 0;
const slices = [];
document.querySelectorAll("[data-level]").forEach(button => {
    const count = rows.filter(row => row.dataset.priority === button.dataset.level).length;
    button.querySelector("b").textContent = count;
    if (count) {
        const start = angle;
        angle += 360 * count / rows.length;
        slices.push(getComputedStyle(button).getPropertyValue("--tone") + " " + start + "deg " + angle + "deg");
    }
    button.onclick = () => {
        history.replaceState(null, "", location.pathname);
        search.value = "";
        priority.value = button.dataset.level;
        filterTickets();
    };
});
if (slices.length) document.querySelector(".ring").style.background = "conic-gradient(" + slices.join(",") + ")";
