"""Onboard a client exactly once, even when the services involved misbehave.

    python dependable_run.py

That command plays six scenarios and checks each outcome. Nothing to install.

One event leads to three records: a CRM contact, a project and an invoice
profile. The services here are stand-ins that break in realistic ways. To use
the pattern, swap in your own API calls, and forward the idempotency key to any
service that accepts one.
"""
import json
import random
import sqlite3
import time

HOLD_SECONDS = 300


class PassingFault(Exception):
    """A 5xx, a 429 or a timeout: worth another attempt."""


class LastingFault(Exception):
    """Permission refused or data rejected: another attempt changes nothing."""


def connect(path=":memory:"):
    conn = sqlite3.connect(path)
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS jobs (
            job_key TEXT PRIMARY KEY, state TEXT NOT NULL,
            held_until REAL NOT NULL, reason TEXT NOT NULL DEFAULT '');
        CREATE TABLE IF NOT EXISTS saved_steps (
            job_key TEXT, step TEXT, output TEXT NOT NULL,
            PRIMARY KEY (job_key, step));
    """)
    return conn


def reserve(conn, job_key, now):
    """Try to take the job. Returns True for the single worker that gets it.

    The database settles the matter in one statement, which leaves no gap for a
    second copy. Completed jobs stay closed. If a worker dies, its hold lapses
    and the job becomes available.
    """
    with conn:
        result = conn.execute(
            "INSERT INTO jobs (job_key, state, held_until) VALUES (?, 'working', ?) "
            "ON CONFLICT (job_key) DO UPDATE SET state = 'working', held_until = excluded.held_until "
            "WHERE jobs.state != 'complete' AND jobs.held_until <= ?",
            (job_key, now + HOLD_SECONDS, now),
        )
    return result.rowcount == 1


def release(conn, job_key, state, reason=""):
    with conn:
        conn.execute("UPDATE jobs SET state = ?, reason = ?, held_until = 0 WHERE job_key = ?",
                     (state, reason, job_key))


def persist(request, attempts=4, first_wait=0.5, longest_wait=8.0, sleep=time.sleep, rng=random):
    """Repeat a request after passing faults. The random wait has a doubling, capped ceiling."""
    for number in range(1, attempts + 1):
        try:
            return request()
        except PassingFault:
            if number == attempts:
                raise
            sleep(rng.uniform(0, min(longest_wait, first_wait * 2 ** (number - 1))))


def once(conn, job_key, step, work, **waiting):
    """Give back the stored output if this step is complete. Otherwise do it and store it."""
    stored = conn.execute("SELECT output FROM saved_steps WHERE job_key = ? AND step = ?",
                          (job_key, step)).fetchone()
    if stored:
        return json.loads(stored[0])
    output = persist(lambda: work(f"{job_key}:{step}"), **waiting)
    with conn:
        conn.execute("INSERT INTO saved_steps VALUES (?, ?, ?)", (job_key, step, json.dumps(output)))
    return output


def onboard_client(conn, event, crm, projects, billing, now=None, **waiting):
    """Outcome is 'complete', 'ignored' (a repeat), 'try_again_later' or 'for_review'."""
    job_key = f"onboard_client:{event['id']}"
    if not reserve(conn, job_key, time.time() if now is None else now):
        return "ignored"
    try:
        client = once(conn, job_key, "contact", lambda k: crm.add(k, name=event["name"]), **waiting)
        once(conn, job_key, "project", lambda k: projects.add(k, client=client), **waiting)
        once(conn, job_key, "billing", lambda k: billing.add(k, client=client), **waiting)
    except PassingFault as fault:
        release(conn, job_key, "try_again_later", str(fault))
        return "try_again_later"
    except LastingFault as fault:
        release(conn, job_key, "for_review", str(fault))
        return "for_review"
    release(conn, job_key, "complete")
    return "complete"


class PretendService:
    """Honours idempotency keys, and works through a list of planned faults."""

    def __init__(self, label, faults=()):
        self.label, self.faults, self.saved, self.requests = label, list(faults), {}, 0

    def add(self, key, **details):
        self.requests += 1
        plan = self.faults.pop(0) if self.faults else "fine"
        if plan == "unavailable":
            raise PassingFault(f"{self.label}: 503")
        if plan == "rejected":
            raise LastingFault(f"{self.label}: 400, data not accepted")
        if plan == "killed":
            raise KeyboardInterrupt  # imitates someone stopping the process
        record = self.saved.setdefault(key, f"{self.label}-{len(self.saved) + 1}")
        if plan == "silent":  # the record exists, yet no answer gets back to us
            raise PassingFault(f"{self.label}: no answer in time")
        return record


def scenarios():
    no_wait = {"sleep": lambda seconds: None}
    event = {"id": "evt_1", "name": "Example Ltd"}

    def trio(crm=(), projects=(), billing=()):
        return PretendService("contact", crm), PretendService("project", projects), PretendService("billing", billing)

    def totals(services):
        return [len(s.saved) for s in services]

    def report(title, services):
        print(f"{title:<38}{totals(services)}")

    conn, three = connect(), trio(crm=["unavailable", "unavailable"])
    assert onboard_client(conn, event, *three, **no_wait) == "complete" and three[0].requests == 3
    report("CRM answers 503 twice, then recovers", three)

    assert onboard_client(conn, event, *three, **no_wait) == "ignored" and totals(three) == [1, 1, 1]
    report("That event turns up once more", three)

    conn, three = connect(), trio(projects=["silent"])
    assert onboard_client(conn, event, *three, **no_wait) == "complete" and totals(three) == [1, 1, 1]
    report("Project created but answer lost", three)

    conn, three = connect(), trio(billing=["rejected"])
    assert onboard_client(conn, event, *three, **no_wait) == "for_review" and three[2].requests == 1
    assert onboard_client(conn, event, *three, **no_wait) == "complete" and totals(three) == [1, 1, 1]
    assert three[0].requests == 1, "a stored step should not run again"
    report("Data rejected, corrected, run again", three)

    conn, three = connect(), trio(projects=["unavailable"] * 4)
    assert onboard_client(conn, event, *three, **no_wait) == "try_again_later" and three[1].requests == 4
    report("Project service never recovers", three)

    conn, three = connect(), trio(projects=["killed"])
    try:
        onboard_client(conn, event, *three, now=1000, **no_wait)
    except KeyboardInterrupt:
        pass
    assert onboard_client(conn, event, *three, now=1010, **no_wait) == "ignored", "the hold is still active"
    assert onboard_client(conn, event, *three, now=1000 + HOLD_SECONDS, **no_wait) == "complete"
    assert totals(three) == [1, 1, 1]
    report("Process stopped midway, then taken up", three)
    print("Every scenario ended as expected. Figures: contacts, projects, billing profiles.")


if __name__ == "__main__":
    scenarios()
