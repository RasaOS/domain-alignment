"""
frame_lib — helpers for theta23-harmonic-frame (T3b).

load_t3(): T3's functions (pdg, angles, fold, chi_of, implied, rstar) and its NUFIT
table, loaded from calculations/theta23-harmonic-label/t3_question.py by AST (only
those definitions are executed; T3's script is not run).  Same route as the gate
script harmonic_frame_gate.py, which keeps its own copy so its capture stays valid.
"""
import ast
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load_t3():
    src = (HERE.parent / "theta23-harmonic-label" / "t3_question.py").read_text()
    tree = ast.parse(src)
    keep = [nd for nd in tree.body if isinstance(nd, ast.FunctionDef) and nd.name in
            ("pdg", "angles", "fold", "chi_of", "implied", "rstar")]
    keep += [nd for nd in tree.body if isinstance(nd, ast.Assign) and
             any(isinstance(tg, ast.Name) and tg.id in ("D2R", "TOL", "NUFIT") for tg in nd.targets)]
    ns = {"np": np, "math": math}
    exec(compile(ast.Module(body=keep, type_ignores=[]), "t3_question.py", "exec"), ns)
    return ns


def rodrigues(w):
    """axis-angle vectors (..., 3) -> rotation matrices (..., 3, 3)."""
    w = np.asarray(w, float)
    t = np.linalg.norm(w, axis=-1, keepdims=True)
    k = np.where(t > 1e-300, w / np.where(t > 1e-300, t, 1.0), 0.0)
    K = np.zeros(w.shape[:-1] + (3, 3))
    K[..., 0, 1], K[..., 0, 2] = -k[..., 2], k[..., 1]
    K[..., 1, 0], K[..., 1, 2] = k[..., 2], -k[..., 0]
    K[..., 2, 0], K[..., 2, 1] = -k[..., 1], k[..., 0]
    s, c = np.sin(t)[..., None], np.cos(t)[..., None]
    return np.eye(3) + s * K + (1 - c) * (K @ K)


def rot_angle(R):
    return np.arccos(np.clip((np.trace(R, axis1=-2, axis2=-1) - 1) / 2, -1, 1))


def F_haar(t):
    """Haar SO(3) probability that a random frame lies within angle t of a given one."""
    return (t - np.sin(t)) / np.pi
