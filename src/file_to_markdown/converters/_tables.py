import pandas as pd


def dataframe_to_markdown(frame: pd.DataFrame) -> str:
    """Renderiza un DataFrame como tabla Markdown estándar (con pipes).

    Se implementa a mano para no depender de `tabulate` (que es lo que
    `DataFrame.to_markdown` requiere por debajo).
    """

    def cell(value: object) -> str:
        if pd.isna(value):
            return ""
        return str(value).replace("|", "\\|").replace("\n", " ").strip()

    headers = [cell(col) for col in frame.columns]
    rows = [[cell(v) for v in row] for row in frame.itertuples(index=False, name=None)]

    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return "\n".join(lines) + "\n"
