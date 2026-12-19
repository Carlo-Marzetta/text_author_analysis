

def getDismantledInputFiles(
    inputs: list[str],
    replacements: list[list[str]],
    separators: list[str],
) -> list[list[str]]:
    result = []

    for input_text in inputs:
        for source, replacement in replacements:
            if source:
                input_text = input_text.replace(source, replacement)

        separated = [input_text]
        for separator in separators:
            if separator:
                separated = [
                    segment
                    for text in separated
                    for segment in text.split(separator)
                ]

        result.append(separated)

    return result