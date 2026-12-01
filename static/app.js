/*
 * Author: Michael Chipman
 * Date: 2026-11-30
 */
async function sendAction(endpoint) {
    const response = await fetch(endpoint, {method: "POST"});
    const state = await response.json();
    renderState(state);
}

// 1. Event listeners stay separate
document.getElementById("btn-timber").addEventListener("click", () => sendAction("/api/forage"));
document.getElementById("btn-aether").addEventListener("click", () => sendAction("/api/harvest"));
document.getElementById("btn-summon").addEventListener("click", () => sendAction("/api/summon_wisp"));
document.getElementById("btn-upgrade").addEventListener("click", () => sendAction("/api/upgrade_brazier"));
document.getElementById("btn-stoke").addEventListener("click", () => sendAction("/api/stoke_brazier"));
document.getElementById("btn-resolve").addEventListener("click", () => sendAction("/api/resolve_night"));
document.getElementById("btn-reset").addEventListener("click", () => sendAction("/api/reset"));

// 2. Array of the 6 buttons to lock when the game ends (btn-reset is left out)
const actionButtons = [
    document.getElementById("btn-timber"),
    document.getElementById("btn-aether"),
    document.getElementById("btn-summon"),
    document.getElementById("btn-upgrade"),
    document.getElementById("btn-stoke"),
    document.getElementById("btn-resolve")
];

let endScreenTimer = null;

// 3. Toggle disabled state and dynamic visuals every time the UI updates
function renderState(state) {
    // Cancel any pending end screen if the player hits Reset during the 5-second window
    clearTimeout(endScreenTimer);

    actionButtons.forEach(btn => btn.disabled = state.game_ended);

    document.getElementById("day").textContent = `Day: ${state.day}`;
    document.getElementById("light").textContent = `Light: ${state.light}`;
    document.getElementById("timber").textContent = `Timber: ${state.timber}`;
    document.getElementById("aether").textContent = `Aether: ${state.aether}`;
    document.getElementById("wisps").textContent = `Wisps: ${state.wisps}`;
    document.getElementById("brazier_level").textContent = `Brazier Level: ${state.brazier_level}`;
    document.getElementById("actions_left").textContent = `Actions Left: ${state.actions_left}`;
    document.getElementById("message").textContent = state.message;

    // Update light bar and dynamic darkness vignette
    const lightPercent = Math.max(0, Math.min(100, state.light));
    document.getElementById("light-bar-fill").style.width = `${lightPercent}%`;

    const root = document.documentElement;
    root.style.setProperty("--light-percent", `${Math.max(15, lightPercent)}%`);
    root.style.setProperty("--darkness-alpha", ((1 - lightPercent / 100) * 0.75 + 0.15).toFixed(2));

    // Reset end-screen state immediately
    const endBanner = document.getElementById("end-banner");
    const endTitle = document.getElementById("end-title");
    document.body.classList.remove("victory", "game-over");
    endBanner.classList.add("hidden");

    // Wait 5 seconds before switching to the Victory or Game Over screen
    if (state.game_ended) {
        endScreenTimer = setTimeout(() => {
            endBanner.classList.remove("hidden");
            if (state.victory) {
                document.body.classList.add("victory");
                document.getElementById("light").textContent = "Light: 100";
                document.getElementById("light-bar-fill").style.width = "100%";
                root.style.setProperty("--darkness-alpha", "0");
                endTitle.textContent = "Dawn Breaks — You Survived!";
            } else if (state.game_over) {
                document.body.classList.add("game-over");
                endTitle.textContent = "The Brazier Has Fallen — Game Over";
            }
        }, 5000);
    }
}

async function loadState() {
    const response = await fetch("/api/state");
    const state = await response.json();
    renderState(state);
}

loadState();