import re

SUPPORTED_LANGUAGES = {"python", "java", "javascript"}


def normalize_language(language):
    value = str(language or "").strip().lower()
    if value in ("py", "python3", "python"):
        return "python"
    if value in ("js", "node", "nodejs", "javascript", "typescript"):
        return "javascript"
    if value in ("java",):
        return "java"
    return value


def detect_project_language(project):
    languages = project.programming_languages or []
    if isinstance(languages, str):
        languages = [item.strip() for item in languages.split(",") if item.strip()]
    for language in languages:
        normalized = normalize_language(language)
        if normalized in SUPPORTED_LANGUAGES:
            return normalized

    source_languages = project.source_codes.values_list("language", flat=True)
    for language in source_languages:
        normalized = normalize_language(language)
        if normalized in SUPPORTED_LANGUAGES:
            return normalized
    return ""


def translate_python_to_javascript(code):
    lines = []
    indent_stack = []
    for raw in code.splitlines():
        indent = len(raw) - len(raw.lstrip(" "))
        text = raw.strip()
        if not text:
            lines.append("")
            continue
        while indent_stack and indent <= indent_stack[-1]:
            lines.append(" " * indent_stack[-1] + "}")
            indent_stack.pop()

        match = re.match(r"^(?:async\s+)?def\s+(\w+)\s*\((.*)\)\s*(?:->.*)?\s*:", text)
        if match:
            params = match.group(2).strip()
            params = re.sub(r"\s*:\s*[A-Za-z_][A-Za-z0-9_.\[\], ]*", "", params)
            params = re.sub(r"\s*=.*", "", params)
            lines.append(" " * indent + f"async function {match.group(1)}({params}) {{")
            indent_stack.append(indent)
            continue

        match = re.match(r"^(?:async\s+)?with\s+(.+)\s+as\s+(\w+)\s*:", text)
        if match:
            lines.append(" " * indent + f"{{ // equivalent resource context for {match.group(1)}")
            indent_stack.append(indent)
            continue

        match = re.match(r"^(?:async\s+)?for\s+(\w+)\s+in\s+(.+)\s*:", text)
        if match:
            lines.append(" " * indent + f"for (const {match.group(1)} of {match.group(2)}) {{")
            indent_stack.append(indent)
            continue

        match = re.match(r"^if\s+(.+)\s*:", text)
        if match:
            lines.append(" " * indent + f"if ({translate_expression(match.group(1))}) {{")
            indent_stack.append(indent)
            continue

        match = re.match(r"^elif\s+(.+)\s*:", text)
        if match:
            lines.append(" " * indent + f"else if ({translate_expression(match.group(1))}) {{")
            indent_stack.append(indent)
            continue

        if text == "else:":
            lines.append(" " * indent + "else {")
            indent_stack.append(indent)
            continue

        if text.startswith("return "):
            lines.append(" " * indent + "return " + translate_expression(text[7:].rstrip(";")) + ";")
            continue

        if text.startswith("raise "):
            lines.append(" " * indent + "throw new Error(" + repr(text.split(None, 1)[1]) + ");")
            continue

        lines.append(" " * indent + translate_expression(text).rstrip(";") + ";")

    while indent_stack:
        indent = indent_stack.pop()
        lines.append(" " * indent + "}")
    return "\n".join(lines)


def translate_python_to_java(code):
    js = translate_python_to_javascript(code)
    java_lines = ["public class TranslatedModule {"]
    for line in js.splitlines():
        stripped = line.strip()
        match = re.match(r"async function\s+(\w+)\((.*)\)\s*\{", stripped)
        if match:
            params = match.group(2)
            java_lines.append("    public static Object " + match.group(1) + "(" + params + ") {")
        elif stripped.startswith("console."):
            java_lines.append("    " + stripped)
        elif stripped.startswith("return "):
            java_lines.append("        " + stripped)
        else:
            java_lines.append("    " + stripped)
    java_lines.append("}")
    return "\n".join(java_lines)


def translate_javascript_to_python(code):
    lines = []
    indent = 0
    for raw in code.splitlines():
        text = raw.strip()
        if not text:
            lines.append("")
            continue
        if text == "}":
            indent = max(0, indent - 1)
            continue

        match = re.match(r"(?:export\s+(?:default\s+)?)?(?:async\s+)?function\s+(\w+)\s*\((.*)\)\s*\{", text)
        if match:
            lines.append(" " * (indent * 4) + f"def {match.group(1)}({match.group(2)}):")
            indent += 1
            continue

        match = re.match(r"(?:const|let|var)\s+(\w+)\s*=\s*(.+);", text)
        if match:
            lines.append(" " * (indent * 4) + f"{match.group(1)} = {translate_expression_js(match.group(2))}")
            continue

        match = re.match(r"if\s*\((.+)\)\s*\{", text)
        if match:
            lines.append(" " * (indent * 4) + f"if {translate_expression_js(match.group(1))}:")
            indent += 1
            continue

        match = re.match(r"else\s+if\s*\((.+)\)\s*\{", text)
        if match:
            lines.append(" " * (indent * 4) + f"elif {translate_expression_js(match.group(1))}:")
            indent += 1
            continue

        if text == "else {":
            lines.append(" " * (indent * 4) + "else:")
            indent += 1
            continue

        match = re.match(r"for\s*\(const\s+(\w+)\s+of\s+(.+)\)\s*\{", text)
        if match:
            lines.append(" " * (indent * 4) + f"for {match.group(1)} in {match.group(2)}:")
            indent += 1
            continue

        if text.startswith("return "):
            lines.append(" " * (indent * 4) + "return " + translate_expression_js(text[7:].rstrip(";")))
            continue

        if text.startswith("throw new Error"):
            lines.append(" " * (indent * 4) + "raise RuntimeError(" + text[len("throw new Error("):-2] + ")")
            continue

        lines.append(" " * (indent * 4) + translate_expression_js(text.rstrip(";")))
    return "\n".join(lines)


def translate_java_to_python(code):
    return "# Java-to-Python adapted module\n" + translate_javascript_to_python(
        re.sub(r"public\s+(?:static\s+)?(?:class|Object|void|String|int|boolean)?[^\n]*", "", code)
    )


def translate_java_to_javascript(code):
    lines = ["// Java-to-JavaScript adapted module"]
    for line in code.splitlines():
        text = line.strip()
        match = re.match(r"public\s+(?:static\s+)?(?:void|Object|String|int|boolean|double)\s+(\w+)\((.*)\)", text)
        if match:
            lines.append(f"function {match.group(1)}({match.group(2)}) {{")
        elif text == "}":
            lines.append("}")
        elif text.startswith("return "):
            lines.append(text + (";" if not text.endswith(";") else ""))
        elif text.startswith("System.out.println"):
            value = text[text.find("(") + 1:text.rfind(")")]
            lines.append(f"console.log({value});")
    return "\n".join(lines)


def translate_expression(expression):
    return (expression
            .replace("True", "true").replace("False", "false").replace("None", "null")
            .replace(" and ", " && ").replace(" or ", " || ").replace(" not ", " !")
            .replace("==", "===").replace("print(", "console.log("))


def translate_expression_js(expression):
    return (expression
            .replace("true", "True").replace("false", "False").replace("null", "None")
            .replace(" && ", " and ").replace(" || ", " or ").replace("===", "==")
            .replace("console.log(", "print("))


def translate_code(code, source_language, target_language):
    source_language = normalize_language(source_language)
    target_language = normalize_language(target_language)
    if source_language == target_language:
        return code
    if source_language == "python" and target_language == "javascript":
        return translate_python_to_javascript(code)
    if source_language == "python" and target_language == "java":
        return translate_python_to_java(code)
    if source_language == "javascript" and target_language == "python":
        return translate_javascript_to_python(code)
    if source_language == "javascript" and target_language == "java":
        return "public class TranslatedModule {\n" + "\n".join("    " + line for line in code.splitlines()) + "\n}"
    if source_language == "java" and target_language == "python":
        return translate_java_to_python(code)
    if source_language == "java" and target_language == "javascript":
        return translate_java_to_javascript(code)
    return code
