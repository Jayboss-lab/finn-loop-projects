"""FastAPI entry point for the local Halo role-view prototype."""

from enum import StrEnum
from html import escape

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Halo prototype")


class Role(StrEnum):
    """The three display-only views available in the prototype."""

    CENTRE = "centre"
    AREA = "area"
    PROVIDER = "provider"


ROLE_LABELS = {
    Role.CENTRE: "Centre Manager",
    Role.AREA: "Area Manager",
    Role.PROVIDER: "Approved Provider",
}

TODAYS_ACTIONS = (
    ("Critical", "Confirm Banksia room ratio cover", "8:30 am", "Mia Chen", "Call relief educator; escalate at 8:15 if unfilled."),
    ("High", "Review incomplete medication record", "10:00 am", "Sam Patel", "Check the entry with the room lead and attach evidence."),
    ("High", "Close playground incident follow-up", "12:00 pm", "Alex Morgan", "Record the family conversation and final action."),
    ("Medium", "Approve fire drill attendance notes", "3:00 pm", "Jordan Lee", "Review the draft and confirm the missing signature."),
)

CENTRES = (
    ("Harbour Early Learning", "Critical", "3", "Ratio cover unconfirmed", "Mia Chen"),
    ("Banksia House", "High", "2", "Medication record overdue", "Sam Patel"),
    ("Wattle Grove", "Watch", "1", "First aid renewal due", "Jordan Lee"),
    ("Rivergum Centre", "On track", "0", "No current exceptions", "Avery Smith"),
)

PROVIDER_THEMES = (
    ("Risk", "2 material exceptions", "Staffing cover and incomplete medication evidence need intervention today."),
    ("Accountability", "3 actions awaiting owners", "Two actions sit with centre managers; one area follow-up is unassigned."),
    ("Follow-up", "Medication records recurring", "Three centres have needed follow-up this month; review the shared process."),
)


def _status_class(status: str) -> str:
    """Map fixed display statuses to a shared visual treatment."""
    return {
        "Critical": "critical",
        "High": "high",
        "Medium": "medium",
        "Watch": "medium",
        "On track": "good",
    }.get(status, "neutral")


def _pill(status: str) -> str:
    return f'<span class="pill {_status_class(status)}">{escape(status)}</span>'


def _metric(label: str, value: str, context: str) -> str:
    return (
        '<article class="metric">'
        f'<span>{escape(label)}</span><strong>{escape(value)}</strong>'
        f'<small>{escape(context)}</small></article>'
    )


def _centre_view() -> str:
    actions = "".join(
        f"""
        <li class="action">
          <div>{_pill(status)}<strong>{escape(title)}</strong><span>Due {escape(due)}</span></div>
          <div><span>Owner</span><strong>{escape(owner)}</strong></div>
          <p>{escape(next_step)}</p>
        </li>
        """
        for status, title, due, owner, next_step in TODAYS_ACTIONS
    )
    return f"""
      <header class="view-heading">
        <div><p class="eyebrow">Harbour Early Learning · Wednesday 15 July</p>
        <h2>Today’s action list</h2>
        <p>Safety and time-critical work first. Each item shows the owner and next step.</p></div>
        <span class="updated">Mock data · updated 8:05 am</span>
      </header>
      <section class="metrics" aria-label="Today at a glance">
        {_metric("Needs action", "4", "2 due before noon")}
        {_metric("Unresolved incidents", "1", "Follow-up due today")}
        {_metric("Staffing pressure", "1 room", "Cover not yet confirmed")}
      </section>
      <section class="panel"><div class="panel-title"><h3>Priorities</h3><span>Ordered by urgency</span></div>
        <ol class="action-list">{actions}</ol>
      </section>
    """


def _area_view() -> str:
    rows = "".join(
        f"<tr><th scope=\"row\">{escape(name)}</th><td>{_pill(status)}</td>"
        f"<td class=\"number\">{escape(actions)}</td><td>{escape(reason)}</td>"
        f"<td>{escape(owner)}</td></tr>"
        for name, status, actions, reason, owner in CENTRES
    )
    return f"""
      <header class="view-heading">
        <div><p class="eyebrow">North Coast area · 4 mock services</p>
        <h2>Centres needing attention</h2>
        <p>Compare exceptions across services and see where area support is needed.</p></div>
        <span class="updated">Mock data · not a centre ranking</span>
      </header>
      <section class="metrics" aria-label="Area at a glance">
        {_metric("Intervene today", "1 centre", "Ratio recovery needs support")}
        {_metric("Overdue actions", "3", "Across 2 centres")}
        {_metric("On track", "1 of 4", "No current exceptions")}
      </section>
      <section class="panel"><div class="panel-title"><h3>Service comparison</h3><span>Exceptions only</span></div>
        <div class="table-wrap"><table><thead><tr><th>Service</th><th>Attention</th><th>Open</th><th>Why it matters</th><th>Local owner</th></tr></thead>
        <tbody>{rows}</tbody></table></div>
      </section>
    """


def _provider_view() -> str:
    themes = "".join(
        f"""<article class="theme"><span>{escape(theme)}</span><strong>{escape(summary)}</strong>
        <p>{escape(detail)}</p><a href="#follow-up">Review mock follow-up →</a></article>"""
        for theme, summary, detail in PROVIDER_THEMES
    )
    return f"""
      <header class="view-heading">
        <div><p class="eyebrow">Halo Learning Group · 4 mock services</p>
        <h2>Provider risk and follow-up</h2>
        <p>Material exposure, accountable owners, and repeated themes across the organisation.</p></div>
        <span class="updated">Mock summary · for validation only</span>
      </header>
      <section class="metrics" aria-label="Provider at a glance">
        {_metric("Material risks", "2", "1 requires intervention today")}
        {_metric("Accountability gaps", "3", "1 action unassigned")}
        {_metric("Repeated themes", "1", "Medication documentation")}
      </section>
      <section class="panel" id="follow-up"><div class="panel-title"><h3>Provider themes</h3><span>Across all mock services</span></div>
        <div class="themes">{themes}</div>
      </section>
    """


_VIEWS = {
    Role.CENTRE: _centre_view,
    Role.AREA: _area_view,
    Role.PROVIDER: _provider_view,
}

_STYLES = """
  :root { color-scheme: light; font-family: Inter, ui-sans-serif, system-ui, sans-serif; color: #17211d; background: #f4f6f3; }
  * { box-sizing: border-box; }
  body { margin: 0; }
  .topbar { padding: 18px clamp(20px, 5vw, 72px); background: #173d32; color: white; display: flex; justify-content: space-between; align-items: center; gap: 20px; }
  .brand { font-size: 21px; font-weight: 800; letter-spacing: -.02em; }
  .prototype { font-size: 12px; padding: 7px 10px; border: 1px solid #82aa9d; border-radius: 99px; }
  .role-bar { padding: 12px clamp(20px, 5vw, 72px); background: white; border-bottom: 1px solid #d9e0dc; display: flex; gap: 8px; overflow-x: auto; }
  .role-bar a { color: #52615b; text-decoration: none; white-space: nowrap; padding: 9px 13px; border-radius: 8px; font-size: 14px; font-weight: 650; }
  .role-bar a[aria-current="page"] { background: #ddefe8; color: #173d32; }
  main { max-width: 1180px; margin: 0 auto; padding: 38px 24px 64px; }
  .mode-note { background: #fff8dd; border: 1px solid #e8d999; border-radius: 9px; padding: 11px 14px; margin: 0 0 30px; color: #5a4d1f; font-size: 13px; }
  .view-heading { display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; margin-bottom: 24px; }
  .eyebrow { text-transform: uppercase; letter-spacing: .08em; font-size: 11px; font-weight: 800; color: #567068; }
  h1, h2, h3, p { margin-top: 0; } h2 { font-size: clamp(28px, 4vw, 40px); letter-spacing: -.04em; margin-bottom: 8px; }
  .view-heading p:last-child { color: #627069; margin-bottom: 0; }
  .updated { font-size: 12px; color: #627069; white-space: nowrap; }
  .metrics { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; margin-bottom: 18px; }
  .metric, .panel { background: white; border: 1px solid #dce3df; border-radius: 12px; box-shadow: 0 3px 12px rgb(23 61 50 / 5%); }
  .metric { padding: 19px; display: grid; gap: 5px; } .metric span, .metric small { color: #68766f; } .metric span { font-size: 13px; font-weight: 700; }
  .metric strong { font-size: 26px; letter-spacing: -.03em; } .metric small { font-size: 12px; }
  .panel { overflow: hidden; } .panel-title { padding: 18px 20px; display: flex; justify-content: space-between; border-bottom: 1px solid #e5e9e7; }
  .panel-title h3 { margin: 0; font-size: 17px; } .panel-title span { color: #77837e; font-size: 12px; }
  .action-list { list-style: none; margin: 0; padding: 0; }
  .action { display: grid; grid-template-columns: minmax(260px, 1.5fr) minmax(130px, .5fr); gap: 10px 24px; padding: 18px 20px; border-bottom: 1px solid #edf0ee; }
  .action:last-child { border: 0; } .action div { display: flex; align-items: center; gap: 10px; } .action div span:last-child { color: #68766f; font-size: 12px; }
  .action div:nth-child(2) { align-items: flex-start; flex-direction: column; gap: 2px; } .action p { grid-column: 1 / -1; color: #53615b; font-size: 13px; margin: 0 0 0 78px; }
  .pill { display: inline-block; border-radius: 99px; padding: 4px 8px; font-size: 11px; font-weight: 800; min-width: 64px; text-align: center; }
  .critical { background: #ffe4e0; color: #9f251c; } .high { background: #ffedd0; color: #8a4d00; } .medium { background: #fff7c7; color: #6f5b00; } .good { background: #dbf2e7; color: #17603e; } .neutral { background: #edf0ee; color: #4c5a54; }
  .table-wrap { overflow-x: auto; } table { width: 100%; border-collapse: collapse; font-size: 13px; } th, td { padding: 16px 20px; text-align: left; border-bottom: 1px solid #edf0ee; white-space: nowrap; }
  thead th { color: #67756f; font-size: 11px; text-transform: uppercase; letter-spacing: .04em; } tbody th { font-size: 13px; } tbody tr:last-child th, tbody tr:last-child td { border: 0; } .number { font-weight: 800; }
  .themes { display: grid; grid-template-columns: repeat(3, 1fr); } .theme { padding: 22px; border-right: 1px solid #edf0ee; } .theme:last-child { border: 0; }
  .theme > span { color: #627069; font-size: 12px; font-weight: 800; text-transform: uppercase; } .theme strong { display: block; margin: 10px 0; font-size: 20px; }
  .theme p { color: #596760; font-size: 13px; line-height: 1.5; min-height: 60px; } .theme a { color: #22664f; font-size: 13px; font-weight: 700; text-decoration: none; }
  @media (max-width: 720px) { .metrics, .themes { grid-template-columns: 1fr; } .theme { border-right: 0; border-bottom: 1px solid #edf0ee; } .view-heading { align-items: flex-start; flex-direction: column; } .action { grid-template-columns: 1fr; } .action p { margin-left: 0; } }
"""


@app.get("/hello")
def hello() -> dict[str, str]:
    """Keep the original scaffold endpoint available."""
    return {"message": "Hello World"}


@app.get("/", response_class=HTMLResponse)
def role_view(role: Role = Role.CENTRE) -> str:
    """Render a display-only role lens over local fictional data."""
    tabs = "".join(
        f'<a href="/?role={item.value}"'
        f'{" aria-current=\"page\"" if item == role else ""}>'
        f'{escape(label)}</a>'
        for item, label in ROLE_LABELS.items()
    )
    content = _VIEWS[role]()
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ROLE_LABELS[role]} · Halo prototype</title><style>{_STYLES}</style></head>
<body><header class="topbar"><div class="brand">Halo</div><span class="prototype">Local prototype</span></header>
<nav class="role-bar" aria-label="Prototype role views">{tabs}</nav>
<main><p class="mode-note"><strong>Viewing mode only:</strong> switching roles changes this prototype’s summary. It does not change permissions or sign anyone in.</p>
{content}</main></body></html>"""
