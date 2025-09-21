"""
hr_process_diagram.py

Generates a horizontal flowchart of HR process steps (only titles) using matplotlib.
Now includes a self-contained HRProcess class so it doesn't depend on hr_process_detailed.py.
Includes a simple test case for verification.
"""

import matplotlib.pyplot as plt

class HRProcess:
    """Self-contained HRProcess class for diagram generation."""

    @staticmethod
    def get_steps():
        titles = [
            "Workforce Planning",
            "Job Analysis & Design",
            "Recruitment",
            "Selection",
            "Offer & Onboarding",
            "Training & Development",
            "Performance Management",
            "Compensation & Benefits",
            "Employee Engagement",
            "Compliance & Legal",
            "HR Technology & Analytics",
            "Employee Relations",
            "Career Development & Succession Planning",
            "Offboarding & Exit Management",
        ]
        return [type("Step", (), {"name": t}) for t in titles]

def plot_hr_process(save_path: str | None = None):
    steps = [step.name for step in HRProcess.get_steps()]
    fig, ax = plt.subplots(figsize=(max(10, len(steps) * 1.5), 3))

    x_positions = list(range(len(steps)))
    y = 0  # single horizontal row

    # Plot nodes horizontally
    ax.scatter(x_positions, [y] * len(steps), s=1500, c='skyblue', edgecolors='black', zorder=3)

    for i, (x, name) in enumerate(zip(x_positions, steps)):
        ax.text(x, y, f"{i+1}.\n{name}", ha='center', va='center', fontsize=9, fontweight='bold', wrap=True)

    # Connect with horizontal lines
    for i in range(len(x_positions) - 1):
        ax.plot([x_positions[i], x_positions[i+1]], [y, y], c='black', linewidth=1, zorder=1)

    ax.set_xlim(-0.5, len(steps) - 0.5)
    ax.set_ylim(-1, 1)
    ax.axis('off')
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")
        print(f"Flowchart saved to {save_path}")
    else:
        plt.show()

# --- Simple test ---
def _test_hr_steps():
    steps = HRProcess.get_steps()
    assert len(steps) == 14, f"Expected 14 steps, got {len(steps)}"
    assert steps[0].name == "Workforce Planning"
    assert steps[-1].name == "Offboarding & Exit Management"
    print("Test passed: HRProcess returns correct step titles.")

if __name__ == "__main__":
    _test_hr_steps()
    plot_hr_process("hr_process_flowchart.png")
    plot_hr_process locals