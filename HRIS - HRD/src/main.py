"""
hr_process_detailed.py

Comprehensive, programmatic representation of a complete HR process with
very-detailed substeps and utilities to display/export the information.

Usage examples:
    from hr_process_detailed import HRProcess
    HRProcess.print_all()
    HRProcess.save_json('hr_process.json')
    HRProcess.save_markdown('hr_process.md')

This file intentionally contains verbose, actionable detail for each stage
of the employee lifecycle so HR teams, developers, or automation engineers
can consume and adapt these steps.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any
import json
import textwrap

@dataclass
class HRStep:
    name: str
    short_description: str
    details: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "short_description": self.short_description,
            "details": self.details,
        }


class HRProcess:
    """Container for the full HR process. Provides helpers to print
    and export the process details in multiple formats.
    """

    steps: List[HRStep] = []

    @classmethod
    def _init_steps(cls):
        # Create detailed steps matching the user's requested list
        cls.steps = [
            HRStep(
                name="Workforce Planning",
                short_description=("Analyze current workforce and forecast future needs; "
                                   "plan budgets and succession."),
                details=[
                    "Perform headcount analysis (by team, skill, location, cost center).",
                    "Map skills inventory: list current skills and proficiency levels.",
                    "Identify skill gaps compared to business roadmap and product/engineering needs.",
                    "Create hiring plans (roles, seniority, timing) tied to OKRs and budgets.",
                    "Model multiple scenarios (best-case, worst-case) to predict hiring velocity.",
                    "Design succession plans for critical roles (identify successors, training paths).",
                    "Estimate total cost of hire and ongoing salary/benefit costs for budgeting.",
                    "Coordinate with Finance to align headcount plan and cash flow assumptions.",
                    "Set measurable KPIs: time-to-hire budget variance, vacancy rate, skill coverage.",
                ],
            ),

            HRStep(
                name="Job Analysis & Design",
                short_description=("Define roles, responsibilities and success criteria; "
                                   "ensure role alignment with strategy."),
                details=[
                    "Interview managers and incumbents to gather role inputs and outputs.",
                    "Document duties, authority levels, decision rights and reporting lines.",
                    "Write clear job descriptions: purpose, responsibilities, required skills, "
                    "preferred qualifications, KPIs, and career ladder.",
                    "Perform job evaluation for leveling and compensation banding.",
                    "Design work conditions: remote/hybrid/on-site expectations, travel, shifts.",
                    "Create competency models that define behaviors across levels (IC to manager).",
                    "Ensure compliance with classification rules (exempt vs non-exempt, contractor).",
                    "Prototype alternative job designs to increase flexibility or reduce costs.",
                ],
            ),

            HRStep(
                name="Recruitment",
                short_description=("Attract talent using multiple channels and build a pipeline."),
                details=[
                    "Define candidate persona (skills, culture fit, experience, location).",
                    "Choose sourcing channels: job boards, LinkedIn, campus recruiting, agencies, referrals.",
                    "Write compelling job ads with clear expectations and inclusive language.",
                    "Run employer branding campaigns (content, employee testimonials, events).",
                    "Leverage employee referral programs and clearly communicate referral rewards.",
                    "Screen resumes for core competencies and red flags (gaps, frequent moves).",
                    "Maintain an ATS pipeline: tag candidates by stage, source, and score.",
                    "Track sourcing metrics: applicants per hire, cost-per-hire, channel effectiveness.",
                ],
            ),

            HRStep(
                name="Selection",
                short_description=("Assess and evaluate candidates thoroughly to choose best-fit."),
                details=[
                    "Pre-screen calls to confirm basic fit, interest, availability, and salary band.",
                    "Structured interviews with standardized rubrics to reduce bias.",
                    "Technical assessments: coding challenges, case studies, work samples.",
                    "Behavioral interviews using the STAR method to probe past performance.",
                    "Work simulations and trial assignments for realistic job preview.",
                    "Use scorecards to combine interviewer feedback into a single decision metric.",
                    "Conduct background checks: employment verification, education, criminal as legally permitted.",
                    "Perform reference checks focusing on role-related behaviors and outcomes.",
                    "Decision meeting with hiring manager and stakeholders to calibrate and select.",
                ],
            ),

            HRStep(
                name="Offer & Onboarding",
                short_description=("Negotiate offers, complete paperwork, and integrate new hire."),
                details=[
                    "Create an offer package with salary, equity (if any), benefits summary, and start date.",
                    "Negotiate terms where appropriate and update offer documentation.",
                    "Issue appointment/offer letter and collect signed acceptance.",
                    "Run pre-boarding communications: welcome emails, equipment, paperwork checklist.",
                    "Set up IT accounts, access, badges, and any workstation provisioning before day one.",
                    "Design a 30-60-90 day onboarding plan with learning objectives and deliverables.",
                    "Host orientation covering company mission, values, org structure, HR policies, and payroll.",
                    "Assign a buddy/mentor and schedule manager check-ins (day 3, day 7, week 4).",
                    "Collect early feedback and refine onboarding based on new-hire surveys.",
                ],
            ),

            HRStep(
                name="Training & Development",
                short_description=("Continual learning programs to grow skills and close gaps."),
                details=[
                    "Run a Training Needs Analysis (TNA) using performance data and manager input.",
                    "Maintain a catalog of learning modules: onboarding, compliance, technical, soft skills.",
                    "Develop Individual Development Plans (IDPs) for career growth and role readiness.",
                    "Use blended learning: e-learning, instructor-led, peer learning, on-the-job projects.",
                    "Track training completion, learning outcomes, and apply Kirkpatrick evaluation.",
                    "Budget for L&D and measure ROI: promotion rates, time-to-productivity improvements.",
                    "Encourage mentoring, coaching, and stretch assignments for experiential growth.",
                    "Keep learning paths updated as product/technology needs evolve.",
                ],
            ),

            HRStep(
                name="Performance Management",
                short_description=("Set goals, review performance, and support development."),
                details=[
                    "Align individual goals with company OKRs and departmental KPIs.",
                    "Hold regular 1:1s for progress updates, roadblocks, and coaching.",
                    "Use continuous feedback platforms and mid-cycle reviews to avoid surprises.",
                    "Design annual or semi-annual review cycles with calibration sessions.",
                    "Apply objective rating scales and provide narrative feedback tied to examples.",
                    "Identify development needs and create PIPs when performance is below expectations.",
                    "Recognize high performers with promotions, stretch roles, and pay adjustments.",
                    "Document performance conversations and maintain records for legal compliance.",
                ],
            ),

            HRStep(
                name="Compensation & Benefits",
                short_description=("Design competitive pay structures and manage benefits administration."),
                details=[
                    "Perform market benchmarking and salary surveys to set competitive ranges.",
                    "Define pay bands and clear leveling criteria to ensure internal equity.",
                    "Administer payroll accurately and on time; ensure statutory tax and contributions compliance.",
                    "Manage benefits programs: health insurance, retirement plans, paid time off, parental leave.",
                    "Implement variable pay: bonuses, commissions, spot awards, and long-term incentives.",
                    "Communicate total compensation statements clearly to employees.",
                    "Handle pay adjustments: promotions, market adjustments, cost-of-living updates.",
                    "Maintain confidentiality and audit trails for compensation decisions.",
                ],
            ),

            HRStep(
                name="Employee Engagement",
                short_description=("Keep employees motivated, heard, and committed to the company."),
                details=[
                    "Run regular engagement and pulse surveys and analyze drivers of satisfaction.",
                    "Organize recognition programs (peer-to-peer, manager-to-employee awards).",
                    "Host team-building, town halls, and cross-functional events to build culture.",
                    "Create transparent communication channels: newsletters, AMAs, and leadership updates.",
                    "Provide wellness programs (EAPs, mental health resources, fitness subsidies).",
                    "Design DEI initiatives and measure progress with diversity metrics.",
                    "Implement action plans based on survey feedback and track improvements.",
                ],
            ),

            HRStep(
                name="Compliance & Legal",
                short_description=("Ensure the company follows laws and protects the organization and employees."),
                details=[
                    "Keep up-to-date with local labor laws, statutory benefits, and tax rules.",
                    "Maintain accurate employee records, I-9s or local equivalents, and signed policies.",
                    "Implement health & safety programs and periodic workplace audits.",
                    "Define and enforce disciplinary policies, progressive discipline steps, and documentation.",
                    "Implement data protection practices for employee PII and secure HR systems.",
                    "Manage immigration and visa sponsorship where applicable, including compliance timelines.",
                    "Coordinate with legal counsel on contracts, disputes, and complex terminations.",
                ],
            ),

            HRStep(
                name="HR Technology & Analytics",
                short_description=("Use systems and data to automate HR and inform decisions."),
                details=[
                    "Implement and maintain HRIS/ATS/Payroll systems for single source of truth.",
                    "Automate routine tasks: onboarding checklists, leave approvals, payslips.",
                    "Create dashboards for turnover, hiring funnel, time-to-fill, diversity, and engagement.",
                    "Use people analytics to diagnose issues and predict attrition risk.",
                    "Ensure integration between systems (HRIS, finance, IT) and data quality checks.",
                    "Train HR users on tools and set governance for admin roles and audit logs.",
                ],
            ),

            HRStep(
                name="Employee Relations",
                short_description=("Maintain constructive relationships and resolve conflicts fairly."),
                details=[
                    "Promote open-door culture and clear escalation paths for grievances.",
                    "Train managers on conflict resolution and performance conversations.",
                    "Investigate complaints impartially and document findings and outcomes.",
                    "Offer mediation or facilitated conversations where appropriate.",
                    "Track patterns (teams or managers) that show repeated issues and intervene.",
                    "Keep records of disciplinary actions, warnings, and case closures.",
                ],
            ),

            HRStep(
                name="Career Development & Succession Planning",
                short_description=("Prepare employees for future roles and create promotional pathways."),
                details=[
                    "Identify high-potential employees (HiPos) and create fast-track development plans.",
                    "Map critical roles and potential internal successors with readiness scores.",
                    "Create rotational programs and stretch assignments to build capability.",
                    "Provide visibility to career paths and internal job marketplaces.",
                    "Measure success by promotion rate, bench strength, and time-to-fill from internal candidates.",
                ],
            ),

            HRStep(
                name="Offboarding & Exit Management",
                short_description=("Close out employment cleanly, capture feedback and preserve knowledge."),
                details=[
                    "Manage resignation process: acceptance, notice period, and communication plan.",
                    "Plan knowledge transfer: documentation, handover meetings, shadowing sessions.",
                    "Recover company property (laptops, phones, badges) and disable system access on agreed date.",
                    "Conduct exit interviews (structured) to learn about retention risks and improvement areas.",
                    "Calculate final settlements: unpaid salary, accrued leaves, severance where applicable.",
                    "Issue relieving letters, reference letters where policy allows, and update HR systems.",
                    "Maintain alumni networks and referral programs for boomerang hires.",
                ],
            ),
        ]

    @classmethod
    def get_steps(cls) -> List[HRStep]:
        if not cls.steps:
            cls._init_steps()
        return cls.steps

    @classmethod
    def get_step_details(cls, step_name: str) -> HRStep:
        for s in cls.get_steps():
            if s.name.lower() == step_name.lower():
                return s
        raise KeyError(f"Step '{step_name}' not found")

    @classmethod
    def print_all(cls):
        for idx, step in enumerate(cls.get_steps(), start=1):
            print(f"{idx}. {step.name}\n   {step.short_description}")
            for i, d in enumerate(step.details, start=1):
                wrapped = textwrap.fill(d, width=100)
                print(f"      {i}. {wrapped}")
            print()

    @classmethod
    def save_json(cls, filepath: str):
        obj = [s.to_dict() for s in cls.get_steps()]
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)
        print(f"Saved HR process JSON to {filepath}")

    @classmethod
    def save_markdown(cls, filepath: str):
        lines = ["# HR Process - Detailed Steps\n"]
        for idx, step in enumerate(cls.get_steps(), start=1):
            lines.append(f"## {idx}. {step.name}\n")
            lines.append(f"{step.short_description}\n")
            for i, d in enumerate(step.details, start=1):
                lines.append(f"{i}. {d}\n")
            lines.append('\n')
        content = "\n".join(lines)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Saved HR process Markdown to {filepath}")

    @classmethod
    def generate_dot(cls) -> str:
        """Generate a Graphviz DOT representation of the steps (linear flow).
        Users can save the returned string to a .dot file and render with Graphviz.
        """
        nodes = []
        edges = []
        for i, step in enumerate(cls.get_steps(), start=1):
            nodes.append(f'  step{i} [label="{step.name}"];')
            if i > 1:
                edges.append(f'  step{i-1} -> step{i};')
        dot = ['digraph HRProcess {', '  rankdir=LR;'] + nodes + edges + ['}']
        return "\n".join(dot)


# Initialize steps on import for convenience
HRProcess._init_steps()


if __name__ == "__main__":
    # Simple interactive demo when run as a script
    HRProcess.print_all()
    HRProcess.save_json("hr_process.json")
    HRProcess.save_markdown("hr_process.md")
    dot_text = HRProcess.generate_dot()
    with open("hr_process.dot", "w", encoding="utf-8") as f:
        f.write(dot_text)
    print("Wrote hr_process.dot (render with Graphviz e.g. 'dot -Tpng hr_process.dot -o hr_process.png')")