"""Test the reviewed Flask app in memory, using temporary lab subjects and a simulated sink.
No listening socket, institutional account, external printer, or switch is required.
Usage: python -B analysis/check_portal.py INTEGRATION_REPO
"""
from pathlib import Path
import sys, tempfile, time, sqlite3, re, json, secrets
from unittest.mock import patch
from importlib.metadata import version
import pyotp
from werkzeug.security import generate_password_hash

repo=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(repo/'experiments'))
from review import config
from lead_portal import create_app
import control

results=[]
def verify(name,r,expected):
    observed=r.status_code
    results.append([name,observed])
    if observed!=expected:
        raise AssertionError((name,expected,observed))

with tempfile.TemporaryDirectory() as tmp:
    cfg=config(Path(tmp),"lab")
    password=secrets.token_urlsafe(24)
    for role in cfg["roster"].values():
        role["hash"]=generate_password_hash(password)
    app=create_app(cfg)
    app.testing=True
    opts={"base_url":"https://print.lab.test"}
    def post(path,**form):
        page=client.get("/",**opts)
        token=re.search(rb'name="csrf" value="([^"]+)"',page.data)[1].decode()
        return client.post(path,data={"csrf":token,**form},**opts)
    def login(who):
        global client
        client=app.test_client()
        opts["environ_overrides"]={"REMOTE_ADDR":cfg["roster"][who]["lab_ip"]}
        if post("/local/login",subject=who,password=password).status_code!=302:
            raise AssertionError("login")
    def begin():
        if post("/print/request").status_code!=302:
            raise AssertionError("request")
    def finish(role):
        otp=pyotp.TOTP(cfg["roster"][role]["totp_secret"]).at(time.time())
        return post("/print/confirm",otp=otp)
    def jobs():
        with control.database(cfg['db']) as conn:
            return conn.execute("select subject,status from print_jobs").fetchall()

    now=int(time.time())//30*30+5
    with patch("lead_portal.time.time",return_value=now):
        client=app.test_client()
        verify("anonymous",post("/print/request"),401)
        login("student")
        begin()
        verify("verified_student",finish("student"),403)
        verify("non_operator",post("/git-policy",mode="preview"),403)
        login("operator")
        begin()
        verify("verified_operator",finish("operator"),403)
        if jobs():
            raise AssertionError("unexpected student/operator job")
        login("lecturer")
        verify("missing_form_token",client.post("/print/request",**opts),403)
        verify("no_pending",finish("lecturer"),409)
        begin()
        verify("verified_lecturer",finish("lecturer"),200)
        verify("duplicate_confirmation",finish("lecturer"),409)
        begin()
        verify("tick_reuse_new_job",finish("lecturer"),409)
        begin()
        with patch("lead_portal.time.time",return_value=now+121):
            verify("expired_job",finish("lecturer"),409)
        login("lecturer")
        begin()
        with patch("lead_portal.time.time",return_value=now+1801):
            verify("expired_session",finish("lecturer"),401)
        login("lecturer")
        begin()
        shifted=dict(opts,environ_overrides={"REMOTE_ADDR":cfg["roster"]["student"]["lab_ip"]})
        token=re.search(rb'name="csrf" value="([^"]+)"',client.get("/",**opts).data)[1].decode()
        verify("different_address",client.post("/print/request",data={"csrf":token},**shifted),403)
        verify("logout",post("/logout"),302)
        verify("after_logout",post("/print/request"),401)
    for delay,expected in [(1,403),(62,200)]:
        with patch("lead_portal.time.time",return_value=now+210+delay):
            login("lecturer")
            if delay==1:
                with control.database(cfg["db"]) as con:
                    con.execute("insert into response values(?,?,?,?,?)",
                                ("test-hold",cfg["roster"]["lecturer"]["lab_ip"],now+270,"failed_or_unknown","operator"))
            begin()
            verify("hold_active" if delay==1 else "hold_expired",finish("lecturer"),expected)
    if jobs()!=[("lecturer","accepted_simulated")]*2:
        raise AssertionError("unexpected sink records")
    print(json.dumps(dict(checks=results,simulated_jobs=len(jobs()),dependencies={
         n:version(n) for n in ['Flask','pyotp','Werkzeug','jsonschema']}),indent=2))

