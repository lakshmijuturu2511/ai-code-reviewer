import ast

def analyze_code(code):
    issues = []
    score = 100

    try:
        tree = ast.parse(code)
    except:
        return {
            "issues": ["Syntax Error in Code"],
            "score": 0,
            "category": "Invalid Code"
        }

    for node in ast.walk(tree):
        # Long function detection
        if isinstance(node, ast.FunctionDef):
            if len(node.body) > 5:
                issues.append(f"Function '{node.name}' is too long")
                score -= 10

        # Variable naming issue
        if isinstance(node, ast.Name):
            if len(node.id) == 1:
                issues.append(f"Variable '{node.id}' name too short")
                score -= 5

    # Category logic
    if score > 80:
        category = "Good"
    elif score > 50:
        category = "Average"
    else:
        category = "Poor"

    return {
        "issues": issues if issues else ["No major issues found"],
        "score": score,
        "category": category
    }