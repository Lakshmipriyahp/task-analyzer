function renderDependencyGraph(tasks) {
    const container = document.getElementById("graph-container");
    container.innerHTML = ""; // Clear the 'Loading graph...' text

    if (!tasks || tasks.length === 0) {
        container.innerHTML = "<p>No tasks available.</p>";
        return;
    }

    const width = container.clientWidth || 600;
    const height = 400;

    const svg = d3
        .select("#graph-container")
        .append("svg")
        .attr("width", width)
        .attr("height", height);

    const nodes = tasks.map(t => ({ id: t.id, title: t.title }));
    const edges = [];

    tasks.forEach(task => {
        (task.dependencies || []).forEach(dep => {
            edges.push({
                source: dep,
                target: task.id
            });
        });
    });

    // Detect cycles locally (same logic as backend)
    const graph = {};
    tasks.forEach(t => {
        graph[t.id] = t.dependencies || [];
    });

    const cycles = findCycles(graph);
    const cycleEdges = new Set();

    cycles.forEach(cycle => {
        for (let i = 0; i < cycle.length - 1; i++) {
            cycleEdges.add(`${cycle[i]}-${cycle[i + 1]}`);
        }
    });

    const simulation = d3.forceSimulation(nodes)
        .force("link", d3.forceLink(edges).id(d => d.id).distance(120))
        .force("charge", d3.forceManyBody().strength(-400))
        .force("center", d3.forceCenter(width / 2, height / 2));

    const link = svg.append("g")
        .selectAll("line")
        .data(edges)
        .enter()
        .append("line")
        .style("stroke", d => cycleEdges.has(`${d.source}-${d.target}`) ? "red" : "#999")
        .style("stroke-width", 3);

    const node = svg.append("g")
        .selectAll("circle")
        .data(nodes)
        .enter()
        .append("circle")
        .attr("r", 20)
        .style("fill", "#4f46e5")
        .style("cursor", "pointer");

    const labels = svg.append("g")
        .selectAll("text")
        .data(nodes)
        .enter()
        .append("text")
        .text(d => d.title)
        .attr("font-size", "12px")
        .attr("dx", -20)
        .attr("dy", -30);

    simulation.on("tick", () => {
        link
            .attr("x1", d => d.source.x)
            .attr("y1", d => d.source.y)
            .attr("x2", d => d.target.x)
            .attr("y2", d => d.target.y);

        node
            .attr("cx", d => d.x)
            .attr("cy", d => d.y);

        labels
            .attr("x", d => d.x)
            .attr("y", d => d.y);
    });
}

// LOCAL version of cycle detection for the graph UI
function findCycles(graph) {
    const visited = new Set();
    const stack = [];
    const cycles = [];

    function dfs(node) {
        if (stack.includes(node)) {
            const start = stack.indexOf(node);
            cycles.push(stack.slice(start).concat(node));
            return;
        }

        if (visited.has(node)) return;

        visited.add(node);
        stack.push(node);

        (graph[node] || []).forEach(n => dfs(n));

        stack.pop();
    }

    Object.keys(graph).forEach(node => dfs(node));
    return cycles;
}
