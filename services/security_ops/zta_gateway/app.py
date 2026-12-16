import secrets
from datetime import datetime, timezone
from fastapi import FastAPI, Form, Cookie, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
import httpx
import pyrad.packet
from pyrad.client import Client
from pyrad.dictionary import Dictionary

app = FastAPI(title="Hospital ZTA Policy Gateway (VLAN 10 PEP)")

RADIUS_HOST = "freeradius"
RADIUS_SECRET = b"ZtaRadiusSecret2026"
CUPS_URL = "http://cups-printer:631/"

SESSIONS = {}      # session_id -> {email, role, vlan, status, login_time}
AUDIT_LOG = []     # live ZTA policy decision log


def log_decision(actor: str, role: str, resource: str, decision: str, reason: str):
    AUDIT_LOG.insert(0, {
        "time": datetime.now(timezone.utc).strftime("%H:%M:%S UTC"),
        "actor": actor,
        "role": role,
        "vlan": "VLAN 10 (Clinical)",
        "resource": resource,
        "decision": decision,
        "reason": reason,
    })
    del AUDIT_LOG[25:]


def radius_authenticate(email: str, password: str):
    srv = Client(server=RADIUS_HOST, secret=RADIUS_SECRET, dict=Dictionary("/app/dictionary"))
    srv.timeout = 3
    req = srv.CreateAuthPacket(code=pyrad.packet.AccessRequest, User_Name=email)
    req["User-Password"] = req.PwCrypt(password)
    reply = srv.SendPacket(req)
    if reply.code != pyrad.packet.AccessAccept:
        return None
    raw_role = reply.get("Filter-Id", ["unknown"])[0]
    return raw_role.decode() if isinstance(raw_role, bytes) else str(raw_role)


def get_session(zta_session: str | None):
    if not zta_session or zta_session not in SESSIONS:
        raise HTTPException(status_code=401, detail="Not authenticated on Clinical Wi-Fi (VLAN 10)")
    return SESSIONS[zta_session]


@app.post("/api/v1/login")
def login(email: str = Form(...), password: str = Form(...)):
    role = radius_authenticate(email.strip(), password)
    if not role:
        log_decision(email, "unknown", "Wi-Fi Login", "DENY", "FreeRADIUS Access-Reject")
        raise HTTPException(status_code=401, detail="Invalid credentials (FreeRADIUS Access-Reject)")
    sid = secrets.token_hex(16)
    SESSIONS[sid] = {
        "email": email.strip(),
        "role": role,
        "vlan": "VLAN 10 (BLD_A_FLOOR1_CLINICAL)",
        "status": "ACTIVE",
    }
    log_decision(email, role, "Wi-Fi Login", "ALLOW", f"FreeRADIUS Access-Accept (Filter-Id={role})")
    resp = JSONResponse({"status": "authenticated", "session": SESSIONS[sid]})
    resp.set_cookie("zta_session", sid, httponly=True)
    return resp


@app.post("/api/v1/logout")
def logout(zta_session: str | None = Cookie(default=None)):
    if zta_session in SESSIONS:
        s = SESSIONS.pop(zta_session)
        log_decision(s["email"], s["role"], "Wi-Fi Logout", "INFO", "Session ended")
    resp = JSONResponse({"status": "logged_out"})
    resp.delete_cookie("zta_session")
    return resp


@app.get("/api/v1/vitals")
def read_vitals(zta_session: str | None = Cookie(default=None)):
    s = get_session(zta_session)
    if s["status"] == "QUARANTINED":
        log_decision(s["email"], s["role"], "IoMT Vitals", "DENY", "Session QUARANTINED by ZTA PE")
        raise HTTPException(status_code=403, detail="DENIED: Your session is QUARANTINED by ZTA Policy Engine.")
    log_decision(s["email"], s["role"], "IoMT Vitals", "ALLOW", f"Role '{s['role']}' authorized for vitals")
    return {
        "access": "ALLOW",
        "actor": s["email"],
        "role": s["role"],
        "vlan": s["vlan"],
        "vitals": [
            {"patient": "BN-001", "heart_rate": 78, "spo2": 98},
            {"patient": "BN-002", "heart_rate": 92, "spo2": 96},
        ],
    }


@app.post("/api/v1/print")
async def print_prescription(zta_session: str | None = Cookie(default=None)):
    s = get_session(zta_session)
    if s["status"] == "QUARANTINED":
        log_decision(s["email"], s["role"], "CUPS Printer (:631)", "DENY", "Session QUARANTINED by ZTA PE")
        raise HTTPException(status_code=403, detail="DENIED: Session QUARANTINED — printer access revoked.")
    if s["role"] != "doctor":
        log_decision(s["email"], s["role"], "CUPS Printer (:631)", "DENY", f"Role '{s['role']}' forbidden from printing")
        raise HTTPException(status_code=403, detail=f"DENIED (403): Role '{s['role']}' on VLAN 10 is NOT allowed to use the prescription printer.")

    # Verify live reachability to internal CUPS container on TCP 631
    async with httpx.AsyncClient(timeout=3.0) as client:
        r = await client.get(CUPS_URL)
    log_decision(s["email"], s["role"], "CUPS Printer (:631)", "ALLOW", f"Doctor verified -> CUPS HTTP {r.status_code}")
    return {
        "access": "ALLOW",
        "actor": s["email"],
        "role": s["role"],
        "vlan": s["vlan"],
        "printer_backend": f"cups-printer:631 (HTTP {r.status_code})",
        "message": "Prescription job accepted by Hospital CUPS Printer.",
    }


@app.post("/api/v1/quarantine")
def toggle_quarantine(zta_session: str | None = Cookie(default=None)):
    s = get_session(zta_session)
    if s["status"] == "ACTIVE":
        s["status"] = "QUARANTINED"
        log_decision(s["email"], s["role"], "FL-IDS Alert", "QUARANTINE", "Continuous ZTA revoked trust mid-session")
    else:
        s["status"] = "ACTIVE"
        log_decision(s["email"], s["role"], "Admin Release", "RELEASE", "Trust restored after verification")
    return {"email": s["email"], "status": s["status"]}


@app.get("/api/v1/status")
def status(zta_session: str | None = Cookie(default=None)):
    return {
        "session": SESSIONS.get(zta_session) if zta_session else None,
        "audit_log": AUDIT_LOG,
    }


@app.get("/", response_class=HTMLResponse)
def ui():
    return """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Hospital ZTA Gateway (VLAN 10)</title>
<style>
  body { font-family: system-ui, sans-serif; background: #0f172a; color: #e2e8f0; max-width: 820px; margin: 28px auto; padding: 0 16px; }
  .card { background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 16px; margin-bottom: 16px; }
  h1 { margin: 0 0 6px; color: #38bdf8; font-size: 22px; }
  .sub { color: #94a3b8; font-size: 13px; margin-bottom: 16px; }
  input, button { padding: 8px 12px; border-radius: 6px; border: 1px solid #475569; font-size: 14px; }
  input { background: #0f172a; color: #f8fafc; margin-right: 8px; }
  button { background: #0284c7; color: #fff; border: none; cursor: pointer; font-weight: 600; margin-right: 6px; }
  button.warn { background: #dc2626; }
  button.sec { background: #475569; }
  pre { background: #020617; padding: 12px; border-radius: 8px; overflow-x: auto; font-size: 13px; }
  table { width: 100%; border-collapse: collapse; font-size: 13px; }
  th, td { text-align: left; padding: 6px 8px; border-bottom: 1px solid #334155; }
  .ALLOW { color: #4ade80; font-weight: 700; }
  .DENY, .QUARANTINE { color: #f87171; font-weight: 700; }
</style></head><body>
  <h1>Hospital Clinical Wi-Fi — ZTA Policy Gateway</h1>
  <div class="sub">Shared Network: <b>VLAN 10 (BLD_A_FLOOR1_CLINICAL)</b> | IdP: <b>FreeRADIUS</b> | Protected Resource: <b>CUPS Printer (:631)</b></div>

  <div class="card">
    <h3>1. Authenticate via FreeRADIUS (Same VLAN 10)</h3>
    <input id="email" placeholder="Email" value="nurse.binh@hospital.local" style="width:230px">
    <input id="pass" type="password" placeholder="Password" value="NursePass123" style="width:150px">
    <button onclick="doLogin()">Sign In</button>
    <button class="sec" onclick="fillDoc()">Fill Doctor</button>
    <button class="sec" onclick="fillNurse()">Fill Nurse</button>
    <button class="sec" onclick="doLogout()">Sign Out</button>
    <div id="sessionInfo" style="margin-top:10px;color:#cbd5e1;">Not signed in.</div>
  </div>

  <div class="card">
    <h3>2. Test Zero-Trust Resource Access & Continuous Verification</h3>
    <button onclick="callApi('/api/v1/vitals','GET')">Read IoMT Vitals (Doctor & Nurse)</button>
    <button onclick="callApi('/api/v1/print','POST')">Print Prescription via CUPS (Doctor Only)</button>
    <button class="warn" onclick="callApi('/api/v1/quarantine','POST')">Toggle FL-IDS Quarantine</button>
    <pre id="out">Click an action above to see the live ZTA PEP response...</pre>
  </div>

  <div class="card">
    <h3>3. Live ZTA Audit Log</h3>
    <table><thead><tr><th>Time</th><th>Actor</th><th>Role</th><th>Resource</th><th>Decision</th><th>Reason</th></tr></thead>
    <tbody id="logs"></tbody></table>
  </div>

<script>
function fillDoc(){ email.value='dr.an@hospital.local'; pass.value='DoctorPass123'; }
function fillNurse(){ email.value='nurse.binh@hospital.local'; pass.value='NursePass123'; }
async function refresh(){
  const r = await fetch('/api/v1/status'); const d = await r.json();
  sessionInfo.innerHTML = d.session
    ? `Active User: <b>${d.session.email}</b> | Role: <b>${d.session.role}</b> | VLAN: <b>${d.session.vlan}</b> | Trust: <b class="${d.session.status==='ACTIVE'?'ALLOW':'DENY'}">${d.session.status}</b>`
    : 'Not signed in.';
  logs.innerHTML = d.audit_log.map(x => `<tr><td>${x.time}</td><td>${x.actor}</td><td>${x.role}</td><td>${x.resource}</td><td class="${x.decision}">${x.decision}</td><td>${x.reason}</td></tr>`).join('');
}
async function doLogin(){
  const fd = new FormData(); fd.append('email', email.value); fd.append('password', pass.value);
  const r = await fetch('/api/v1/login', {method:'POST', body:fd});
  out.textContent = `HTTP ${r.status}\n` + JSON.stringify(await r.json(), null, 2);
  refresh();
}
async function doLogout(){
  const r = await fetch('/api/v1/logout', {method:'POST'});
  out.textContent = JSON.stringify(await r.json(), null, 2); refresh();
}
async function callApi(url, method){
  const r = await fetch(url, {method});
  out.textContent = `HTTP ${r.status}\n` + JSON.stringify(await r.json(), null, 2);
  refresh();
}
refresh();
</script></body></html>"""