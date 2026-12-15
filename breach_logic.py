"""Breach response engine: turns a scenario into a dated checklist.

Each step cites a row of data/requirements.csv (req_ids), so every deadline in the
app is traceable to an official source. This is a simplified reading of the rules
for a research prototype, not legal advice.
"""
from dataclasses import dataclass, field
from datetime import datetime, timedelta, date

import pandas as pd

# Data categories a user can tick. `harm` = treated as likely to cause significant harm
# (SG: Notification of Data Breaches Regulations reg 3 and Schedule; MY: DBN Guideline para 5.2).
DATA_TYPES = {
    "contact": ("Names, emails or phone numbers only", False),
    "id": ("National ID or passport numbers (NRIC, MyKad, Aadhaar)", True),
    "financial": ("Bank, card or other financial account details", True),
    "credentials": ("Usernames with passwords or security answers", True),
    "health": ("Health or medical information", True),
    "children": ("Data about children", True),
}

SG_SCALE = 500    # SG reg 4: 500 or more affected individuals
MY_SCALE = 1000   # MY DBN Guideline para 5.3: more than 1,000 data subjects


@dataclass
class Step:
    country: str
    audience: str            # regulator / individuals / controller / internal
    title: str
    detail: str
    due: datetime | None     # None = no fixed clock
    due_text: str            # human description of the clock
    req_ids: list
    applies: bool = True     # False = shown greyed out with the reason
    reason: str = ""
    in_force: bool = True


@dataclass
class Scenario:
    countries: list
    data_types: list
    affected: int
    found_at: datetime
    role: str = "controller"           # controller | processor
    protected: bool = False            # encrypted / harm made unlikely before notifying
    assessed_at: datetime | None = None


@dataclass
class Assessment:
    country: str
    notifiable: bool
    why: list = field(default_factory=list)
    steps: list = field(default_factory=list)
    in_force: bool = True
    note: str = ""


def harm_likely(s: Scenario) -> bool:
    return any(DATA_TYPES[d][1] for d in s.data_types)


def assess_sg(s: Scenario) -> Assessment:
    harm = harm_likely(s)
    scale = s.affected >= SG_SCALE
    a = Assessment("SG", harm or scale)
    if harm:
        a.why.append("the data includes categories treated as likely to cause significant harm")
    if scale:
        a.why.append(f"{s.affected:,} people are affected (threshold: {SG_SCALE})")
    if s.role == "processor":
        a.steps.append(Step("SG", "controller", "Tell the organisation you process data for",
                            "As a data intermediary, notify the organisation whose data it is. It then decides on reporting.",
                            None, "Without undue delay", ["SG-CTL-01"]))
        a.notifiable = False
        a.note = "As a processor, your duty is to tell your client. They decide whether to report to the regulator and to individuals."
        return a
    assessed = s.assessed_at or s.found_at
    a.steps.append(Step("SG", "internal", "Assess whether the breach is notifiable",
                        "Work out whether significant harm is likely or 500+ people are affected. Document every step.",
                        s.found_at + timedelta(days=30), "Quickly, and within 30 calendar days",
                        ["SG-NOT-01", "SG-NOT-02", "SG-REC-01"]))
    a.steps.append(Step("SG", "regulator", "Notify the PDPC",
                        "Report the facts, number of people, data involved, likely harm, actions taken and a contact.",
                        datetime.combine((assessed + timedelta(days=3)).date(), datetime.max.time().replace(microsecond=0)),
                        "No later than 3 calendar days after you assess it as notifiable",
                        ["SG-NOT-03", "SG-NOT-04"], applies=a.notifiable,
                        reason="" if a.notifiable else "Not notifiable: no significant harm likely and fewer than 500 people."))
    ind = harm and not s.protected
    a.steps.append(Step("SG", "individuals", "Notify affected individuals",
                        "Explain what happened, what data, the likely harm, what you did, how they can protect themselves, and a contact.",
                        None, "At the same time as or after notifying the PDPC",
                        ["SG-IND-01", "SG-IND-02", "SG-IND-03"], applies=ind,
                        reason="" if ind else ("Exception: measures make significant harm unlikely (s 26D(5))." if harm and s.protected
                                               else "Only required where significant harm is likely, not for scale alone.")))
    return a


def assess_my(s: Scenario) -> Assessment:
    harm = harm_likely(s)
    scale = s.affected > MY_SCALE
    a = Assessment("MY", harm or scale)
    if harm:
        a.why.append("the data includes categories treated as likely to cause significant harm")
    if scale:
        a.why.append(f"{s.affected:,} people are affected (threshold: more than {MY_SCALE:,})")
    if s.role == "processor":
        a.steps.append(Step("MY", "controller", "Tell the data controller",
                            "Your contract with the controller should require you to report promptly and help them respond.",
                            None, "Promptly", ["MY-CTL-01"]))
        a.notifiable = False
        a.note = "As a processor, your duty is to tell your client. They decide whether to report to the regulator and to individuals."
        return a
    due_comm = s.found_at + timedelta(hours=72)
    a.steps.append(Step("MY", "regulator", "Notify the Personal Data Protection Commissioner",
                        "Use the Commissioner's breach notification form. Missing details can follow in phases.",
                        due_comm, "As soon as practicable, and within 72 hours",
                        ["MY-NOT-01", "MY-NOT-02", "MY-NOT-03"], applies=a.notifiable,
                        reason="" if a.notifiable else "Not notifiable: no significant harm likely and 1,000 or fewer people."))
    a.steps.append(Step("MY", "regulator", "Send any remaining details to the Commissioner",
                        "Information not available at first can be sent in phases. Explain any late notice with evidence.",
                        due_comm + timedelta(days=30), "Within 30 days of the first notification",
                        ["MY-NOT-04"], applies=a.notifiable, reason="Only if you notified the Commissioner."))
    ind = harm
    a.steps.append(Step("MY", "individuals", "Notify affected data subjects",
                        "Individually, in plain language: what happened, likely effects, what you did, how to protect themselves, a contact.",
                        due_comm + timedelta(days=7), "Without unnecessary delay, and within 7 days of notifying the Commissioner",
                        ["MY-IND-01", "MY-IND-02", "MY-IND-03"], applies=ind,
                        reason="" if ind else "Only required where significant harm is likely, not for scale alone."))
    a.steps.append(Step("MY", "internal", "Record the breach in your breach register",
                        "Log every breach, including ones you did not report, and keep the record.",
                        None, "Keep for at least 2 years", ["MY-REC-01"]))
    return a


def assess_in(s: Scenario, in_force_date: date) -> Assessment:
    live = s.found_at.date() >= in_force_date
    a = Assessment("IN", True, ["every personal data breach must be reported, with no harm threshold"], in_force=live)
    a.note = ("" if live else
              f"Not yet in force. The DPDP Act duties and Rules 6 and 7 take effect around {in_force_date:%d %b %Y}. "
              "Shown so you can prepare.")
    if s.role == "processor":
        a.steps.append(Step("IN", "controller", "Tell the data fiduciary",
                            "Your contract with the fiduciary should require reasonable security safeguards; report the breach so they can meet their duties.",
                            None, "As your contract requires", ["IN-CTL-01"], in_force=live))
        a.note += " As a processor, your duty is to tell your client, who handles reporting."
        return a
    a.steps.append(Step("IN", "regulator", "Send a first report to the Data Protection Board",
                        "Describe the breach: nature, extent, timing, location and likely impact.",
                        None, "Without delay", ["IN-NOT-01", "IN-NOT-02"], in_force=live))
    a.steps.append(Step("IN", "regulator", "Send the detailed report to the Board",
                        "Updated facts, causes, mitigation, findings about who caused it, remedial measures, and the notices sent to people.",
                        s.found_at + timedelta(hours=72), "Within 72 hours of becoming aware", ["IN-NOT-03"], in_force=live))
    a.steps.append(Step("IN", "individuals", "Notify every affected person",
                        "Plain language, through their account or registered contact: what happened, consequences, what you did, what they can do, a contact.",
                        None, "Without delay", ["IN-IND-01", "IN-IND-02"], in_force=live))
    return a


def run(s: Scenario, reqs: pd.DataFrame) -> list:
    in_date = pd.to_datetime(reqs.loc[reqs.country == "IN", "in_force_date"].iloc[0]).date()
    out = []
    for c in s.countries:
        out.append({"SG": assess_sg, "MY": assess_my}[c](s) if c != "IN" else assess_in(s, in_date))
    return out
