# datafun-04-eda

[![EPIC Workflows](https://img.shields.io/badge/EPIC--Workflows-epic-green)](https://professional-analytics.github.io/epic/)
[![Python 3.15](https://img.shields.io/badge/python-3.15%2B-blue?logo=python)](./pyproject.toml)
[![uv managed](https://img.shields.io/badge/uv-managed-DE5FE9)](https://docs.astral.sh/uv/)
[![ty type checked](https://img.shields.io/badge/ty-type_checked-2F80ED)](https://docs.astral.sh/ty/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://docs.astral.sh/ruff/)
[![Jupyter](https://img.shields.io/badge/Jupyter-notebook-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![marimo](https://img.shields.io/badge/marimo-reactive_notebook-FF6B6B)](https://docs.marimo.io/)
[![Zensical docs](https://img.shields.io/badge/Zensical-docs-purple)](https://zensical.org/)
[![MIT](https://img.shields.io/badge/license-see%20LICENSE-yellow.svg)](./LICENSE)

> Professional Python project: exploratory data analysis
> including marimo and Jupyter notebooks.

Notebooks combine narration and code.
This project conducts an EDA using Python and also demonstrates
two notebook options:

- **marimo** - a reactive Python notebook that can run as an interactive app
- **Jupyter** - a widely used notebook format for interactive data analysis

Note: With marimo, analysts can build interactive web apps!
It's a whole new skill set, and not easy, but it does create
engaging reports that showcase your analytic skills.

## First, Get Ready

Complete [Setup](https://professional-analytics.github.io/setup/).

## Motivation

When analysts receive a new dataset,
they need to get to know it before deciding what questions it can answer.
We look through the data, check its quality,
examine how values are distributed, compare groups, and
investigate patterns that might be interesting.

In this project, we'll develop a repeatable way to explore a new dataset.
We'll also use notebooks and interactive tools
that let us combine Python, visualizations, results,
and our own observations as we investigate the data.

## This Project

This project introduces **Exploratory Data Analysis (EDA)** using notebooks.

When we encounter a new dataset, we want to explore quickly:
run checks, view distributions, identify missing values or outliers.
Notebooks combine Markdown narrative with Python code cells
and are ideal for this kind of investigation.

You will run the example notebook, read the code and narrative,
and create your own project to explore a tabular dataset.

## Produced Artifacts

This project produces the same EDA work in several useful forms.

- [**Reactive EDA App (marimo)**](https://denisecase.github.io/datafun-04-eda/app/)
  - run the analysis interactively in a browser

- [**Reactive EDA Notebook (marimo)**](./src/datafun/app.py)
  - view the Python source used to create the reactive app

- [**Jupyter Notebook**](./notebooks/eda.ipynb)
  - view the analysis in the traditional notebook format

## Initial Results

![One analyst-selected relationship](docs/images/one-relationship.png)

![Bar chart of missing values by variable](docs/images/missing-values.png)

## Important Folders and Files

- **docs/** - the project narrative and documentation
- **src/datafun** - Python code and marimo notebook
- **notebooks/** - Jupyter notebook analysis
- **zensical.toml** - update authorship & links

## Explore This Project

Follow the
[E Workflow](https://professional-analytics.github.io/epic/)
carefully.

## Run the Project

In a VS Code terminal, in the root project folder:

```shell
uv run python -m datafun.main
```

Close any chart windows to continue.
The command finishes with:

```text
===================================
Executed successfully!
===================================
```

A new file `project.log` will appear in the root project folder.
Commit it with your work: it is evidence that your project ran successfully.

Run the marimo notebook as an app
(press `Ctrl+c` in the terminal to stop):

```shell
uv run marimo run src/datafun/app.py
```

Or open it as a notebook to edit:

```shell
uv run marimo edit src/datafun/app.py
```

For the Jupyter notebook, open [eda.ipynb](./notebooks/eda.ipynb) in VS Code.

For a short list of commands, see [CONTRIBUTING.md](./CONTRIBUTING.md).

## Make It Yours

To continue with the
[EPIC Workflows](https://professional-analytics.github.io/epic/),
see [Project Instructions](docs/project-instructions.md)
for a suggested technical modification and custom project ideas.

## Challenges

Challenges are expected.
Sometimes instructions may not quite match your operating system.
When issues occur, share screenshots, error messages,
and details about what you tried.
Working through issues is part of implementing professional projects.

## Helpful Tips

- Use the **UP ARROW** and **DOWN ARROW** in the terminal
  to scroll through past commands.
- Use `CTRL+f` to find (and replace) text within a file.

## Much Can Be Ignored

- You do not need to add to or modify `tests/`.
  Tests are recommended and provided for example only.
- Many files are silent helpers.
  [Explore](https://denisecase.github.io/professional-python-project-explainer/)
  as you like, but most files are never touched.
- You do NOT need to understand everything;
  let understanding build over time.

## As Needed

If VS Code does not automatically use the new `.venv` environment:

1. Open the Command Palette (`Ctrl+Shift+P`).
2. Run **Python: Select Interpreter**.
3. Select the interpreter from this project's `.venv` folder.

If VS Code still does not recognize the environment or newly installed tools:

1. Open the Command Palette (`Ctrl+Shift+P`).
2. Run **Developer: Reload Window**.

## Troubleshooting >>>

If you see something like this in your terminal: `>>>` or `...`
You accidentally started Python interactive mode.
It happens.
Press `Ctrl c` (both keys together) or `Ctrl+Z` then `Enter` on Windows.

## Documentation

- [Documentation](https://denisecase.github.io/datafun-04-eda/)

## Data Card

- [Palmer Penguins Data Card](./docs/data-card.md)

## Annotations

- [.annotations/annotations.md](./.annotations/annotations.md)

## Citation

- [CITATION.cff](./CITATION.cff)

## License

This project is licensed under the [MIT License](./LICENSE).
