import unittest
from envdiff import audit_env

class TestEnvDiff(unittest.TestCase):
    def test_detects_weak_debug_and_missing(self):
        env_txt = "DEBUG=true\nJWT_SECRET=changeme\n"
        ex_txt = "DEBUG=false\nJWT_SECRET=\nDATABASE_URL=\n"
        issues = audit_env(env_txt, ex_txt)
        self.assertTrue(any("[CRIT] DEBUG" in i for i in issues))
        self.assertTrue(any("[CRIT] JWT_SECRET" in i for i in issues))
        self.assertTrue(any("[WARN] DATABASE_URL" in i for i in issues))

if __name__ == "__main__":
    unittest.main()
