const grid = document.getElementById("coffeeGrid");
const statusText = document.getElementById("status");

async function loadCoffees() {
    try {
        const response = await fetch("/api/coffees");
        if (!response.ok) throw new Error("Could not load coffee items.");

        const coffees = await response.json();
        displayCoffees(coffees);
    } catch (error) {
        grid.textContent = error.message;
    }
}

function displayCoffees(coffees) {
    grid.replaceChildren();

    let totalVotes = 0;

    coffees.forEach(coffee => {
        totalVotes += coffee.votes;

        const card = document.createElement("article");
        card.className = "coffee-card";

        const emoji = document.createElement("div");
        emoji.className = "coffee-emoji";
        emoji.textContent = coffee.emoji;

        const details = document.createElement("div");
        details.className = "coffee-details";

        const name = document.createElement("h3");
        name.textContent = coffee.name;

        const description = document.createElement("p");
        description.textContent = coffee.description;

        const count = document.createElement("div");
        count.className = "vote-count";
        count.textContent = "Votes: " + coffee.votes;

        details.append(name, description, count);

        const button = document.createElement("button");
        button.className = "vote-btn";
        button.textContent = "+";
        button.title = "Vote for " + coffee.name;
        button.setAttribute("aria-label", "Vote for " + coffee.name);
        button.addEventListener("click", () => castVote(coffee.id, button));

        card.append(emoji, details, button);
        grid.appendChild(card);
    });

    document.getElementById("totalCoffees").textContent = coffees.length;
    document.getElementById("totalVotes").textContent = totalVotes;
}

async function castVote(id, button) {
    button.disabled = true;
    statusText.textContent = "Recording your vote...";

    try {
        const response = await fetch(`/api/coffees/${id}/vote`, {
            method: "POST",
            headers: { "Content-Type": "application/json" }
        });

        const result = await response.json();
        if (!response.ok) throw new Error(result.error || "Vote failed.");

        statusText.textContent = result.message;
        statusText.style.color = "green";

        await loadCoffees();
    } catch (error) {
        statusText.textContent = error.message;
        statusText.style.color = "red";
        button.disabled = false;
    }
}

loadCoffees();
