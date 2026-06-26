"""Throwaway fixture to exercise the SonarQube quality gate. Delete after testing.

Each function below is an inert, standard SAST trip pattern. Nothing here is
invoked with real input; the point is only to make Sonar raise findings.
"""

import hashlib
import subprocess

# Sonar python:S2068 - hardcoded credentials (fake value, not a real secret).
HARDCODED_PASSWORD = "P@ssw0rd123"


def weak_hash(data: str) -> str:
    # Sonar python:S4790 - weak/insecure hashing algorithm (MD5).
    return hashlib.md5(data.encode()).hexdigest()


def run_command(cmd: str):
    # Sonar python:S4721/S6350 - OS command built from a variable, shell=True.
    return subprocess.run(cmd, shell=True)


def evaluate(expr: str):
    # Sonar python:S1523 - dynamic code execution.
    return eval(expr)


def swallow_errors():
    # Sonar python:S1166 - exception swallowed without handling.
    try:
        return 1 / 0
    except Exception:
        pass
