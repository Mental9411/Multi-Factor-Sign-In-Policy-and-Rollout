import unittest, tempfile, csv
from pathlib import Path
from datetime import datetime
from collections import defaultdict, deque
from mfa_policy import decide, hotp, totp, TOTPVerifier

class PolicyTests(unittest.TestCase):
    def event(self, **kw):
        d=dict(time=datetime.fromisoformat("2026-11-24 12:00:00"),account="GCL001",app="Mail",method="password",device="D1",managed_device="yes",address="198.51.100.1",country="India",protocol="modern",result="success")
        d.update(kw); return d
    def test_emergency_first_rule(self):
        d=self.event(account="emergency-admin",app="VPN",method="password",country="Other")
        self.assertEqual(decide(d,defaultdict(deque),[],{})[1],"R1")
    def test_service_wrong_address_blocked(self):
        d=self.event(account="svc-backup",address="203.0.113.200")
        self.assertEqual(decide(d,defaultdict(deque),[],{})[0],"block")
    def test_old_protocol_expired(self):
        d=self.event(protocol="old")
        self.assertEqual(decide(d,defaultdict(deque),[],{})[1],"R3")
    def test_travel_allow(self):
        d=self.event(country="Nepal")
        tr=[dict(account="GCL001",country="Nepal",**{"from":"2026-11-20","until":"2026-11-28"})]
        self.assertEqual(decide(d,defaultdict(deque),tr,{})[0],"ask")
    def test_high_app_blocks_password(self):
        d=self.event(app="Finance System",method="password")
        self.assertEqual(decide(d,defaultdict(deque),[],{})[1],"R6")
    def test_high_app_unmanaged_asks(self):
        d=self.event(app="VPN",method="password+app",managed_device="no")
        self.assertEqual(decide(d,defaultdict(deque),[],{})[0],"ask")
    def test_rule_order_country_before_bruteforce(self):
        d=self.event(country="Other",managed_device="no")
        hist=defaultdict(deque); hist["GCL001"]=deque([d["time"]])
        self.assertEqual(decide(d,hist,[],{})[1],"R4")
    def test_rfc_hotp_vectors(self):
        key=b"12345678901234567890"
        expected=["755224","287082","359152","969429","338314","254676","287922","162583","399871","520489"]
        self.assertEqual([hotp(key,i) for i in range(10)],expected)
    def test_rfc_totp_sha1_8_digit_vectors(self):
        key=b"12345678901234567890"
        vectors={59:"94287082",1111111109:"07081804",1111111111:"14050471",1234567890:"89005924",2000000000:"69279037",20000000000:"65353130"}
        for ts,expected in vectors.items(): self.assertEqual(totp(key,ts,digits=8),expected)
    def test_totp_clock_window(self):
        v=TOTPVerifier("12345678901234567890")
        self.assertEqual(v.verify(totp(v.secret,1000),1030)[0],True)
    def test_totp_replay_rejected(self):
        v=TOTPVerifier("12345678901234567890")
        c=totp(v.secret,1000)
        self.assertTrue(v.verify(c,1000)[0])
        self.assertEqual(v.verify(c,1000)[1],"replayed")
    def test_totp_rate_limit(self):
        v=TOTPVerifier("12345678901234567890",max_attempts=3)
        for _ in range(3): result=v.verify("000000",1000)
        self.assertEqual(result[1],"locked")
        self.assertEqual(v.verify("000000",1001)[1],"locked")

if __name__=="__main__": unittest.main()
