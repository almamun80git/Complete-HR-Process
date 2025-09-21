# HR Process Diagram

This repository provides a **Python-based tool** to visualize the complete HR process lifecycle as a simple flowchart. The goal is to give HR teams, managers, and developers an easy way to generate clear diagrams programmatically.

---

## 🚀 Features
- **Self-contained** – no external data files or modules required.
- **Horizontal or Vertical flowchart** generation.
- **Matplotlib-based** visualization, easy to customize.
- **Automatic saving** to PNG (or any Matplotlib-supported format).
- **Graphviz DOT exporter** for more advanced diagram rendering.
- **Unit tests included** for reliability.

---

## 📦 Installation
Clone this repository and install requirements:

```bash
git clone https://github.com/your-username/hr-process-diagram.git
cd hr-process-diagram
pip install -r requirements.txt  # Only matplotlib is required
```

---

## 🖼 Usage
Generate and save the HR process flowchart:

```bash
python hr_process_diagram.py
```
This will create `hr_process_flow.png` in the current directory.

You can also switch orientation:

```python
from hr_process_diagram import plot_hr_process
plot_hr_process(save_path="hr_vertical.png", orientation="vertical")
```

---

## 🧪 Running Tests
Run the included unit tests:

```bash
python hr_process_diagram.py test
```

---

## 📊 Example Output
Example of the generated flowchart (horizontal):

![HR Process Flowchart](hr_process_flow.png)

---

## 📄 File Overview
| File | Description |
|------|-------------|
| `hr_process_diagram.py` | Core script that contains HR step definitions, diagram generator, and test cases |
| `requirements.txt` | Lists dependencies (only `matplotlib`) |
| `README.md` | This file |

---

## 🛠 Customization
You can modify:
- **Colors & sizes:** Adjust `node_size`, scatter colors, and font sizes inside `create_hr_figure`.
- **Layout:** Switch `orientation` between `horizontal` and `vertical`.
- **Export format:** Pass `.svg` or `.pdf` as the `save_path` extension.

---

## 📜 License
MIT License – feel free to use, modify, and share.

---

## 🙌 Contributing
Pull requests are welcome! If you want to add features (e.g., swimlane diagrams, clickable web export), fork the repo and submit a PR.
