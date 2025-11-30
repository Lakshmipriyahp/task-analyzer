// ------------------------------
// Task Storage
// ------------------------------
const tasks = [];

function renderTasks() {
    const ul = document.getElementById("task-list");
    ul.innerHTML = "";

    tasks.forEach(t => {
        const li = document.createElement("li");
        li.textContent = `${t.title} (Due: ${t.due_date || "N/A"})`;
        ul.appendChild(li);
    });
}

// ------------------------------
// Add Task Manually
// ------------------------------
document.getElementById("add").addEventListener("click", e => {
    e.preventDefault();

    const t = {
        id: document.getElementById("title").value || `t${tasks.length + 1}`,
        title: document.getElementById("title").value,
        due_date: document.getElementById("due_date").value || null,
        estimated_hours: parseFloat(document.getElementById("estimated_hours").value || 1),
        importance: parseInt(document.getElementById("importance").value || 5),
        dependencies: (document.getElementById("dependencies").value || "")
            .split(",")
            .map(s => s.trim())
            .filter(s => s)
    };

    tasks.push(t);
    renderTasks();
});

// ------------------------------
// Analyze Button
// ------------------------------
document.getElementById("analyze").addEventListener("click", async e => {
    e.preventDefault();

    const out = document.getElementById("results");
    out.innerHTML = "";

    const bulk = document.getElementById("bulk").value.trim();
    let payload = tasks.slice();

    // If bulk JSON provided → override tasks
    if (bulk) {
        try {
            const parsed = JSON.parse(bulk);
            if (Array.isArray(parsed)) payload = parsed;
            else throw new Error();
        } catch (err) {
            alert("Invalid JSON format in bulk input.");
            return;
        }
    }

    // Strategy Weights
    const strat = document.getElementById("strategy").value;
    let weights = null;

    if (strat === "fast") {
        weights = { urgency: 0.2, importance: 0.2, effort: 0.5, dependency: 0.1 };
    } else if (strat === "impact") {
        weights = { urgency: 0.1, importance: 0.7, effort: 0.1, dependency: 0.1 };
    } else if (strat === "deadline") {
        weights = { urgency: 0.7, importance: 0.1, effort: 0.1, dependency: 0.1 };
    }

    const body = { tasks: payload, weights: weights };

    try {
        const res = await fetch("http://127.0.0.1:8000/api/tasks/analyze/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(body)
        });

        const data = await res.json();

        // ------------------------------
        // Error Handling
        // ------------------------------
        if (data.error) {
            const div = document.createElement("div");
            div.className = "error-box";
            div.innerHTML = `
                <strong>Error:</strong> ${data.error}<br>
                <strong>Details:</strong> ${JSON.stringify(data.cycles)}
            `;
            out.appendChild(div);

            renderDependencyGraph(payload);
            return;
        }

        // ------------------------------
        // Render Dependency Graph
        // ------------------------------
        renderDependencyGraph(payload);

        // ------------------------------
        // Render Scored Output
        // ------------------------------
        const list = data.tasks;

        list.forEach(t => {
            const d = document.createElement("div");
            d.innerHTML = `<strong>${t.title}</strong> — score: ${t.score}<br/>${t.explanation || ""}`;
            d.className = t.score > 66 ? "high" : (t.score > 33 ? "medium" : "low");
            out.appendChild(d);
        });

    } catch (error) {
        console.error("Network or server error:", error);
        alert("Unable to reach backend server.");
    }
});

// ------------------------------
// Dependency Graph Rendering (Mermaid)
// ------------------------------
function renderDependencyGraph(tasks) {
    let graphDef = "graph TD;\n";

    tasks.forEach(t => {
        if (!t.dependencies || t.dependencies.length === 0) {
            graphDef += `${t.id}["${t.title}"];\n`;
        } else {
            t.dependencies.forEach(dep => {
                graphDef += `${dep} --> ${t.id};\n`;
            });
        }
    });

    const container = document.getElementById("graph");

    // ONLY ONE MERMAID BLOCK
    container.classList.add("mermaid");
    container.textContent = graphDef;

    mermaid.init(undefined, container);
}
