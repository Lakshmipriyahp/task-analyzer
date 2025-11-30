import datetime
def find_cycles(graph):
    visited = set()
    stack = []
    cycles = []

    def dfs(node):
        if node in stack:
            cycle_start = stack.index(node)
            cycles.append(stack[cycle_start:] + [node])
            return

        if node in visited:
            return

        visited.add(node)
        stack.append(node)

        for nxt in graph.get(node, []):
            dfs(nxt)

        stack.pop()

    for n in graph:
        dfs(n)

    return cycles

# ----------------------------------------------
# Cycle Detection Function
# ----------------------------------------------
def find_cycles(graph):
    visited = set()
    stack = []
    cycles = []

    def dfs(node):
        if node in stack:
            cycle_start = stack.index(node)
            cycles.append(stack[cycle_start:] + [node])
            return

        if node in visited:
            return

        visited.add(node)
        stack.append(node)

        for nxt in graph.get(node, []):
            dfs(nxt)

        stack.pop()

    for n in graph:
        dfs(n)

    return cycles


# ----------------------------------------------
# Utility: convert date string to days until due
# ----------------------------------------------
def days_until(due_date_str):
    if not due_date_str:
        return 999
    due_date = datetime.datetime.strptime(due_date_str, "%Y-%m-%d").date()
    now = datetime.date.today()
    delta = (due_date - now).days
    return max(delta, 0)


# ----------------------------------------------
# Main scoring function
# ----------------------------------------------
def score_tasks(task_list, weights=None):
    if weights is None:
        weights = {
            "urgency": 0.4,
            "importance": 0.3,
            "effort": 0.2,
            "dependency": 0.1,
        }

    dependency_count = {}
    for t in task_list:
        for dep in t.get("dependencies", []):
            dependency_count[dep] = dependency_count.get(dep, 0) + 1

    result = []

    for t in task_list:
        days = days_until(t.get("due_date"))
        urgency_score = max(0, 100 - days * 5)

        importance = t.get("importance", 5)
        effort_hours = t.get("estimated_hours", 1)
        effort_score = max(0, 100 - effort_hours * 8)

        blocks = dependency_count.get(t.get("id"), 0)

        score = (
            urgency_score * weights["urgency"]
            + importance * 10 * weights["importance"]
            + effort_score * weights["effort"]
            + blocks * 15 * weights["dependency"]
        )

        result.append({
            "id": t.get("id"),
            "title": t.get("title"),
            "score": round(score, 2),
            "days_until_due": days,
            "importance": importance,
            "estimated_hours": effort_hours,
            "blocks": blocks,
            "explanation": f"Urgency: {days} day(s), Importance: {importance}, Effort: {effort_hours}h, Blocks: {blocks}"
        })

    result.sort(key=lambda x: x["score"], reverse=True)
    return result


def suggest_top_tasks(task_list, weights=None):
    scored = score_tasks(task_list, weights)
    top = scored[:3]
    suggestions = []
    for t in top:
        suggestions.append({
            "id": t["id"],
            "title": t["title"],
            "score": t["score"],
            "explanation": t["explanation"]
        })
    return suggestions
