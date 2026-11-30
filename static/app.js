/*
 * Author: Michael Chipman
 * Date: 2026-11-29
 */
async function sendAction(endpoint) {
    const response = await fetch(endpoint, {method: "POST"});
    const state = await response.json();
    renderState(state);
}

document.getElementById("btn-timber").addEventListener("click", () => sendAction("/api/forage"));
document.getElementById("btn-aether").addEventListener("click", () => sendAction("/api/harvest"));
document.getElementById("btn-summon").addEventListener("click", () => sendAction("/api/summon_wisp"));
document.getElementById("btn-upgrade").addEventListener("click", () => sendAction("/api/upgrade_brazier"));
document.getElementById("btn-stoke").addEventListener("click", () => sendAction("/api/stoke_brazier"));
document.getElementById("btn-resolve").addEventListener("click", () => sendAction("/api/resolve_night"));
document.getElementById("btn-reset").addEventListener("click", () => sendAction("/api/reset"));


function renderState(state) {
    document.getElementById("day").textContent = `Day: ${state.day}`;
    document.getElementById("light").textContent = `Light: ${state.light}`;
    document.getElementById("timber").textContent = `Timber: ${state.timber}`;
    document.getElementById("aether").textContent = `Aether: ${state.aether}`;
    document.getElementById("wisps").textContent = `Wisps: ${state.wisps}`;
    document.getElementById("brazier_level").textContent = `Brazier Level: ${state.brazier_level}`;
    document.getElementById("actions_left").textContent = `Actions Left: ${state.actions_left}`;
    document.getElementById("message").textContent = state.message;
}

async function loadState() {
    const response = await fetch("/api/state");
    const state = await response.json();
    renderState(state);
}

loadState();